# USB-over-IP MCU Flashing (VirtualHere) & Remote Storage Tuning (SMB / SFTP)

Playbook for flashing microcontrollers (ESP32/STM32) plugged into a remote **Android tablet/client over Tailscale** while working via Moonlight, plus removing bottlenecks on **Windows SMB / SFTP** file transfers over Tailscale or LAN.

---

## 1. Remote MCU Flashing via VirtualHere USB-over-IP + Tailscale

Topology:
```text
[ESP32 / CP2102 / CH340] ──OTG──► [Android Tablet: VirtualHere Server]
                                            │
                                   Tailscale Mesh (TCP 7575)
                                            ▼
                             [Windows Host: vhui64.exe Client] ──► COM port (Arduino / PlatformIO)
```

### Setup & Auto-Use Workflow
1. Connect the MCU board to the tablet via a **data-capable OTG cable/hub** and grant Android USB permission to the VirtualHere USB Server app.
2. On the Windows host, run `vhui64.exe` (keep minimized to system tray; optionally launch via `shell:startup` shortcut).
3. Add the tablet's Tailscale address explicitly (`<tablet-tailscale-host>:7575` in VirtualHere **Manual Hubs**) because mDNS/broadcast discovery does **not** cross Tailscale Layer-3 tunnels.
4. Enable **Auto-Use Device** for the specific USB-to-UART bridge (`CP2102` `10C4:EA60`, `CH340` `1A86:7523`, or `ESP32-S3 native USB`) so it attaches automatically whenever plugged in.
5. Verify attachment via CLI IPC (`vhui64.exe -t "LIST"`) — look for `*` (Auto-Use) and confirm Windows assigns a `COMx` port (`[System.IO.Ports.SerialPort]::GetPortNames()`).

### Fixing `CM_PROB_NOT_CONFIGURED` (Windows PnP Driver Bind Failure)
When VirtualHere forwards a `CP2102` (`USB\VID_10C4&PID_EA60`) or `CH340` device over virtual USB, Windows may enumerate the hardware ID yet leave **0 entries** in `HKLM\HARDWARE\DEVICEMAP\SERIALCOMM` with PnP status `CM_PROB_NOT_CONFIGURED`:
1. Confirm the signed driver package exists in DriverStore (`pnputil /enum-drivers | findstr /i "silabser ch34"`).
2. Remove stale phantom COM entries or uninstall the broken virtual instance cleanly (`pnputil /remove-device "<InstanceId>"`), then trigger rescan (`pnputil /scan-devices`) while the device is attached via VirtualHere.
3. Re-install the official Silicon Labs CP210x (`silabser.inf`) or WCH CH34x driver package with `pnputil /add-driver <pkg.inf> /install` (never copy unsigned hacks).
4. **Always close serial monitors** (`arduino-cli`, PlatformIO Monitor, PuTTY) before flashing or detaching the virtual hub, and prefer `115200–460800` baud if high-latency cellular/DERP relays drop `921600` uploads.

---

## 2. Windows SMB & SFTP Throughput Tuning over Tailscale / LAN

### Step 1: Diagnose the Transport Path First
Before tweaking Windows, verify you are on a **direct WireGuard peer path** rather than a slow DERP relay:
```powershell
tailscale ping <peer-host>
Get-NetIPInterface -AddressFamily IPv4 | Select-Object InterfaceAlias, NlMtu
Get-SmbConnection | Select-Object ServerName, ShareName, Dialect, Signed, Encrypted
```
- **Direct vs DERP:** If `tailscale ping` reports `via DERP(...)`, fix NAT/UDP port forwarding or switch networks first — SMB tuning cannot overcome a throttled relay.
- **MTU:** Tailscale typically uses `1280` bytes; check for packet fragmentation on mixed Wi-Fi/hotspot links.
- **Stale UNC hangs:** Always connect by **Tailscale DNS name or Tailscale IP** (`\\<peer-tailscale-host>\<share>`) instead of NetBIOS broadcasts (`net view`), which stall waiting on LLMNR/NetBIOS timeouts.

### Step 2: Client-Side SMB Tuning (Reversible, Admin PowerShell)
Disable legacy WAN throttling and enable multichannel/compression for private Tailscale links (PowerShell booleans MUST use `$false`/`$true`, not escaped strings):
```powershell
Set-SmbClientConfiguration `
  -EnableBandwidthThrottling $false `
  -EnableMultiChannel $true `
  -RequestCompression $true `
  -DirectoryCacheLifetime 120 `
  -FileInfoCacheLifetime 120 `
  -FileNotFoundCacheLifetime 30 `
  -Confirm:$false
```
- **SMB Signing trade-off:** Signing adds per-packet hashing overhead over WAN/Tailscale. Only disable `RequireSecuritySignature` / `EnableSecuritySignature` (`$false`) on trusted **private encrypted Tailscale** links (Tailscale WireGuard already encrypts transit); leave signing **enabled** on untrusted LANs and verify whether the **server** still negotiates `Signed: True` (`Get-SmbConnection`).
- **TCP Congestion & Auto-Tuning:** Confirm `Get-NetTCPSetting | Select-Object SettingName, AutoTuningLevelLocal, CongestionProvider` reports `Normal` + `CUBIC` (or `CTCP` on older builds).
- **Network Profile:** Ensure both `Wi-Fi` and `Tailscale` adapters are set to `Private` (`Get-NetConnectionProfile`) so firewall rules do not drop direct peer traffic.

### Step 3: Choosing Robocopy vs SFTP / Rclone
- **Bulk Windows-to-Windows copies over Tailscale:** Prefer `robocopy <src> <dst> /E /MT:8 /J /R:2 /W:2` (multi-threaded + unbuffered I/O for large files) over drag-and-drop Explorer.
- **High-latency links or many small files:** **SFTP / `rclone` / `tar` over SSH** often beats SMB because SMB suffers chatty per-file metadata round-trips (even with caching enabled).
- **Moonlight stability while transferring:** Throttle bulk uploads if they share the same Wi-Fi channel as a live Moonlight stream, and verify only **one** Sunshine/VibeShine host advertises per PC to avoid duplicate entries in Moonlight.

---

## 3. Dead-Ends, Pitfalls & Verified Fixes

- `[VirtualHere device visible in client but missing from IDE ports]` -> `[Listed in hub without attaching ("Use this device")]` -> `[Right-click -> "Use this device" and enable Auto-Use; confirm port in SERIALCOMM.]`
- `[CP2102 attached via VirtualHere stuck at CM_PROB_NOT_CONFIGURED]` -> `[Virtual USB instance failed silabser driver bind]` -> `[Remove instance via pnputil /remove-device, install official driver package with /add-driver /install, then /scan-devices.]`
- `[PowerShell Set-SmbClientConfiguration threw Boolean conversion error]` -> `[Passed literal string "\False" instead of $false]` -> `[Always pass native PowerShell booleans $true / $false.]`
- `[UNC share browsing hung for 30+ seconds before opening]` -> `[NetBIOS/LLMNR broadcast timeout over Layer-3 Tailscale]` -> `[Address shares directly by Tailscale host/IP and skip net view.]`
- `[SMB still reported Signed=True after disabling client signing]` -> `[Remote SMB server enforced signing]` -> `[Check both client and server SMB configs; rely on WireGuard encryption only when both sides are on private Tailscale.]`
