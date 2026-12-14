---
name: warp
description: Ultra-low latency Windows remote desktop and streaming optimization playbook for 60 FPS GPU-accelerated RDP over Tailscale and Moonlight + Sunshine/VibeShine host, Wi-Fi, and kernel tuning. Use when tuning Windows remote desktop or tablet streaming latency. Do NOT use for cloud GPU notebook orchestration (use nova).
license: MIT
compatibility: Windows 10/11 Host + Tailscale + Moonlight/Sunshine/VibeShine
---

# Warp Stream Tuning (RDP + Moonlight Low-Latency Suite)

End-to-end tuning playbook for stutter-free 60 FPS remote work and streaming from Windows hosts to Android tablets or remote clients over Tailscale/LAN.

---

## Modules

- **Windows RDP 60 FPS & Scroll Tuning**: [`references/windows-rdp-60fps.md`](references/windows-rdp-60fps.md)
- **Moonlight + Sunshine/VibeShine Kernel & Wi-Fi Tuning**: [`references/moonlight-sunshine.md`](references/moonlight-sunshine.md)

---

## Mandatory Self-Audit Gate

Before declaring any RDP or Moonlight/Sunshine tuning complete:
1. Verify actual streaming FPS, encode/decode/network latency stats (Moonlight overlay or RDP GPU counter), and zero frame drops under load.
2. Confirm Tailscale/LAN firewall and registry/service changes are reversible and leave remote access reachable.

## Feedback & Learning (Opt-In)
- **One-Time Consent (`~/.config/arsenal/feedback.json`):** Default is OFF. On the first bug/gap or verified learning when this file does not exist yet, ask the user **once** (`[y/N]`) and save `{"enabled": true|false, "repo": "triwahyu45/ARSENAL"}` so standalone installs never nag twice.
- **When `"enabled": true` & User Approves Preview:** Redact all secrets, tokens, emails, private IPs, and user paths first (zero silent telemetry). Run `python -B ~/.config/arsenal/report_feedback.py --skill WARP --kind bug|learning --title "..." --summary "..." [--fix "..."] [--submit]` if present; otherwise (standalone) run `gh issue create --repo triwahyu45/ARSENAL --label "feedback,bug|learning" --title "[WARP] ..." --body "..."` or output a 1-click pre-filled `https://github.com/triwahyu45/ARSENAL/issues/new?...` URL.
