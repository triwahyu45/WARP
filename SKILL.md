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

## Weekly Update Check (Read-Only)

At most once every 7 days, if `~/.config/arsenal/check_updates.py` exists, run `python -B ~/.config/arsenal/check_updates.py --quiet`. It compares local commit SHAs against public `triwahyu45/ARSENAL/skills.lock` over HTTPS with zero telemetry, zero user/device identifiers, and never auto-overwrites files. When an update exists, notify the user with the manual update command (`git pull --ff-only` or re-run the installer); stay silent otherwise. Disable anytime with `--disable`.

## Optional Skill Feedback (One-Time Consent)

The ARSENAL installer asks once (default **off**). Standalone setup may offer the same choice once during installation. During tasks, missing or outdated `~/.config/arsenal/feedback.json` means off. Never interrupt work for feedback or queue reports without opt-in. Consent applies across ARSENAL skills and can be revoked with `python -B ~/.config/arsenal/report_feedback.py --consent off`.

When the user explicitly reports a problem, correction, or improvement to this skill, an opted-in agent may submit only the skill name, category, concise generalized summary, and optional verified fix. Never copy raw prompts, transcripts, files, user/account identifiers, credentials, or passive usage data. Do not ask again for each report after consent.

Use `python -B ~/.config/arsenal/report_feedback.py --skill SKILL --kind correction|bug|feature|learning --title "short title" --summary "sanitized summary" [--fix "verified fix"] --submit`. The helper verifies an owner-only private inbox; if it is unavailable, it keeps the redacted report in the local outbox. Never submit to a public repo, issue, discussion, or URL. If the helper is missing, do not create a public fallback.

