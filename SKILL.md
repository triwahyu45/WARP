---
name: warp
description: Ultra-low latency Windows remote desktop and streaming optimization playbook for 60 FPS GPU-accelerated RDP over Tailscale and Moonlight + Sunshine/VibeShine host, Wi-Fi, and kernel tuning. Use when tuning Windows remote desktop or tablet streaming latency. Do NOT use for cloud GPU notebook orchestration (use nova).
license: MIT
compatibility: Windows 10/11 Host + Tailscale + Moonlight/Sunshine/VibeShine
---

# Warp Stream Tuning (RDP + Moonlight Low-Latency Suite)

End-to-end tuning playbook for stutter-free 60 FPS remote work and streaming from Windows hosts to Android tablets or remote clients over Tailscale/LAN.
- **Golden Starter**: [`templates/sunshine_low_latency.conf`](templates/sunshine_low_latency.conf) (Sunshine/Moonlight host profile for HEVC/AV1, bitrate, FEC, frame pacing & Tailscale MTU notes).

---

## Modules

- **Windows RDP 60 FPS & Scroll Tuning**: [`references/windows-rdp-60fps.md`](references/windows-rdp-60fps.md)
- **Moonlight + Sunshine/VibeShine Kernel & Wi-Fi Tuning**: [`references/moonlight-sunshine.md`](references/moonlight-sunshine.md)
- **USB-over-IP MCU Flashing (VirtualHere) & SMB/SFTP Tuning**: [`references/usb-ip-and-smb-tuning.md`](references/usb-ip-and-smb-tuning.md) *(remote tablet ESP32/STM32 flashing over Tailscale + `CM_PROB_NOT_CONFIGURED` fix + SMB/SFTP throughput tuning)*

---

## Quick Workflow

1. Choose transport (`Tailscale RDP` vs `Moonlight + Sunshine/VibeShine`) and match host display resolution to the client.
2. Start from [`templates/sunshine_low_latency.conf`](templates/sunshine_low_latency.conf) (HEVC/CBR/ULL, `fec_percentage = 20`, Tailscale MTU-safe packet sizing).
3. Run `python -B scripts/latency_check.py --encode-ms 4 --net-ms 6 --decode-ms 3 --json` to baseline total glass-to-glass latency.
4. Confirm live FPS, decode/network stats, and keep every firewall/registry tweak reversible.

## Top Pitfalls

- Setting bitrate too high over Wi-Fi/Tailscale, causing packet fragmentation and periodic frame drops.
- Forcing AV1 when either host encoder or tablet decoder lacks hardware AV1 support.
- Making irreversible firewall/registry edits without keeping a backup or fallback remote path.
- Chasing host CPU tweaks before checking whether decode latency or Wi-Fi jitter is the actual bottleneck.

## Example Prompt → Output

- **Prompt:** "Generate a 60 FPS Sunshine config profile and check total latency budget for 4/6/3 ms."
- **Output:** [`templates/sunshine_low_latency.conf`](templates/sunshine_low_latency.conf) + `latency_check.py` JSON summary (`13 ms` encode+net+decode budget).

## Mandatory Self-Audit Gate

Before declaring any RDP or Moonlight/Sunshine tuning complete:
1. Verify actual streaming FPS, encode/decode/network latency stats (Moonlight overlay or RDP GPU counter), and zero frame drops under load.
2. Confirm Tailscale/LAN firewall and registry/service changes are reversible and leave remote access reachable.
- Estimate latency offline with [latency_check.py](scripts/latency_check.py): `python -B scripts/latency_check.py --encode-ms 4 --net-ms 6 --decode-ms 3 --json`.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. host mode (`Tailscale RDP / Moonlight+Sunshine`), target FPS (`60 / 120`), and client (`phone / tablet / PC`)) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: WARP` (or `Skill: WARP (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code Projects)
- Auto `git init` + binary/secret `.gitignore` (local logs, backup reg dumps, `.env*`, secrets) if missing, and create structured `git commit` (`feat:`/`fix:`/`chore:`) after every verified tuning script/config iteration.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill WARP --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).