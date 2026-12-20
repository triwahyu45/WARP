#!/usr/bin/env python3
"""Estimate streaming latency and optionally time one TCP connection."""

import argparse
import json
import math
import re
import socket
from time import perf_counter


def endpoint(value):
    if value.startswith("["):
        match = re.fullmatch(r"\[([^\[\]\s]+)\]:([0-9]+)", value)
    else:
        match = re.fullmatch(r"([^:\s/\[\]]+):([0-9]+)", value)
    if not match:
        raise argparse.ArgumentTypeError("use host:port or [IPv6]:port")
    host, port = match.groups()
    try:
        number = int(port)
    except ValueError:
        number = 0
    if not 1 <= number <= 65535:
        raise argparse.ArgumentTypeError("TCP port must be 1..65535")
    return host, number


def probe_tcp(address):
    host, port = address
    candidates = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    if not candidates:
        raise OSError("no TCP address resolved")
    family, _, _, _, target = candidates[0]
    numeric_host = target[0]
    if family == socket.AF_INET6 and target[3] and "%" not in numeric_host:
        numeric_host += f"%{target[3]}"
    # Measure the handshake after resolution and avoid retrying other addresses.
    start = perf_counter()
    with socket.create_connection((numeric_host, port), timeout=2):
        return (perf_counter() - start) * 1000


def estimate(fps, encode_ms, net_ms, decode_ms, mbps):
    frame = 1000 / fps
    pipeline = encode_ms + net_ms + decode_ms
    # Capture scheduling and presentation are approximated as one combined frame.
    total = frame + pipeline
    if not math.isfinite(total):
        raise ValueError("latency estimate is outside numeric range")
    verdict = "SMOOTH" if pipeline <= frame else "TIGHT" if pipeline <= 2 * frame else "LAGGY"
    bandwidth = None if mbps is None else "LOW" if mbps < 15 else "SUITABLE_FOR_TEST"
    recommendations = [
        "Use hardware encode/decode; compare low-latency HEVC or AV1 when both endpoints support it.",
        "Cap at 60 fps when the host or connection cannot sustain a higher frame rate.",
        "Tune bitrate below sustained throughput and check jitter and dropped frames.",
    ]
    if bandwidth == "LOW":
        recommendations.append("Start below 15 Mbps and lower resolution or bitrate if frames drop.")
    return {
        "frame_budget_ms": frame, "pipeline_ms": pipeline, "glass_to_glass_ms": total,
        "verdict": verdict, "available_mbps": mbps, "bandwidth_check": bandwidth,
        "recommendations": recommendations,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fps", type=int, default=60)
    for step in ("encode", "net", "decode"):
        parser.add_argument(f"--{step}-ms", type=float, required=True)
    parser.add_argument("--mbps", type=float)
    parser.add_argument("--probe", type=endpoint, metavar="HOST:PORT",
                        help="Resolve the host, then time one TCP connect with a 2s socket timeout.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    values = (args.encode_ms, args.net_ms, args.decode_ms)
    try:
        if args.fps <= 0 or not all(math.isfinite(n) and n >= 0 for n in values):
            raise ValueError("fps must be positive; timing inputs must be finite and nonnegative")
        if args.mbps is not None and (not math.isfinite(args.mbps) or args.mbps <= 0):
            raise ValueError("mbps must be finite and positive")
        report = estimate(args.fps, *values, args.mbps)
        if args.probe is not None:
            try:
                report["tcp_connect_ms"] = round(probe_tcp(args.probe), 3)
            except OSError as error:
                report["probe_error"] = f"TCP connect failed ({type(error).__name__})"
    except (ArithmeticError, ValueError) as error:
        report = {"error": str(error)}
    print(json.dumps(report) if args.json else "\n".join(f"{key}: {value}" for key, value in report.items()))
    return int("error" in report or "probe_error" in report)


if __name__ == "__main__":
    raise SystemExit(main())
