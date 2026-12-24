# WARP — Ultra-Low Latency Windows RDP & Moonlight Streaming

![WARP preview](social-preview.jpg)

AI Agent Skill for **Antigravity**, **Claude Code**, and **OpenAI Codex**. Tuning playbook for 60 FPS GPU-accelerated Windows RDP over Tailscale and Moonlight + Sunshine/VibeShine host/Wi-Fi/kernel tuning for Android tablets and remote clients.

---

## Quick Install (Claude Code / Codex / Antigravity)

Clone this skill into your agent's global or project skills directory:

| Agent | Global Install Path | Project-Local Path |
| :--- | :--- | :--- |
| **Antigravity** | Global Antigravity skills dir | `.agents/skills/WARP` |
| **Claude Code** | `~/.claude/skills/WARP` | `.claude/skills/WARP` |
| **OpenAI Codex** | `~/.codex/skills/WARP` | `.agents/skills/WARP` |

```bash
# Example (Antigravity / Claude Code / Codex — pick your path):
git clone https://github.com/triwahyu45/WARP.git ~/.claude/skills/WARP
```

---

## Requirements & Dependencies (For Agents)

- **Runtime / Tools**: **Windows 10/11 Host** (Admin PowerShell for registry/network tuning), **Tailscale**, and **Sunshine / VibeShine** + **Moonlight**
- **MCP Servers**: None required
- **Related Skills**: None required
- **API Keys / Secrets**: None

---

## Included Files

- `SKILL.md` — Quick router for RDP vs Moonlight tuning
- `references/windows-rdp-60fps.md` — GPU encoding, AVC 4:4:4, scroll stutter fix, & Tailscale RDP
- `references/moonlight-sunshine.md` — Host encoder, Wi-Fi/QoS, & kernel latency tuning

## When to Trigger / Search Keywords

`warp`, `rdp 60fps`, `windows rdp lag`, `tailscale rdp`, `moonlight`, `sunshine`, `vibeshine`, `remote desktop tuning`

## Optional Support (Global & Indonesia)

All ARSENAL skills are **100% free & open source (MIT License)**. If this skill saved you time or helped your project, any optional tip genuinely helps keep it maintained and free for everyone!

| Platform | Best For | Payment Methods |
| :--- | :--- | :--- |
| **Direct QRIS** | **Indonesia · 0% Fee (Scan below)** | All m-Banking & E-Wallets (GoPay · DANA · OVO · ShopeePay) |
| [**SociaBuzz TRIBE**](https://sociabuzz.com/triwahyu45/tribe) | **Global / International** | PayPal · Visa · Mastercard · Amex · UnionPay · Apple Pay · Google Pay |
| [**Trakteer**](https://trakteer.id/triwahyu45) | **Indonesia** | QRIS · GoPay · DANA · OVO · Bank Transfer |
| [**Saweria**](https://saweria.co/triwahyu45) | **Indonesia** | QRIS · GoPay · DANA · OVO · ShopeePay · Virtual Account |

<p align="center">
  <img src="https://raw.githubusercontent.com/triwahyu45/ARSENAL/main/docs/assets/qris-detronics.png" width="220" alt="Direct QRIS DETRONICS ID - ELECTRONICS NMID ID1026581652942" /><br />
  <sub><b>DETRONICS ID - ELECTRONICS</b> · NMID: <code>ID1026581652942</code> · <a href="https://raw.githubusercontent.com/triwahyu45/ARSENAL/main/docs/assets/qris-detronics.png">Download QRIS</a></sub>
</p>

More skills, live demos & audio: [**ARSENAL Launcher**](https://triwahyu45.github.io/ARSENAL/#support-hub) · [**GitHub Hub**](https://github.com/triwahyu45/ARSENAL)
