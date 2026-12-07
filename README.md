<p align="center">
  <img src="docs/cover.png" alt="WristNext" width="100%">
</p>

# WristNext

Use a Xiaomi or Redmi watch as a PowerPoint clicker on Windows.

The watch already has music controls. A small Android app on your phone registers as a music player, so the
watch's ⏮ ⏯ ⏭ buttons reach it. The app forwards each press to your PC over Wi-Fi, and the PC turns it into an
arrow key for PowerPoint. No extra hardware, nothing to install on the watch.

[Türkçe](README.tr.md)

```mermaid
flowchart LR
  W["Watch<br/>Music screen"] -- Bluetooth --> P["Phone<br/>WristNext app"]
  P -- "Wi-Fi (local)" --> C["PC<br/>WristNext.bat"]
  C -- "→ / ← / B" --> S["PowerPoint<br/>slide show"]
```

| Watch | PowerPoint |
|:---:|---|
| ⏭ | Next slide (Right arrow) |
| ⏮ | Previous slide (Left arrow) |
| ⏯ | Black screen on / off (B) |

## Requirements

- Windows 10 or 11, Python 3.10+
- Android 8+ phone with Mi Fitness and a paired watch. Tested with **Redmi Watch 5 Active**.
- Phone and PC on the same Wi-Fi
- To build the phone app: JDK 17+ and the Android SDK (platform 34, build-tools 36.0.0).
  Android Studio installs both.

## Setup

1. Clone the repo and double-click **`WristNext.bat`**.
   The first run installs two Python packages (`pynput`, `qrcode`) and builds `wristnext.apk`.
2. In the panel that opens, expand **Install on phone** and scan the QR code with the phone.
   Install the app (Android asks to allow installs from the browser).
3. Open WristNext on the phone, allow notifications, tap **Connect**.
4. On the watch, open **Music**. It should read `Ready →`.
5. Start the slide show in PowerPoint (F5) and click the slide once so PowerPoint has focus.

After that, only steps 1 and 5 are needed before a talk.

## Panel

<img src="docs/panel.png" alt="WristNext panel" width="300" align="right">

- **Phone**: green while the phone app is connected.
- **PowerPoint**: green when PowerPoint is the active window. Key presses are sent only then,
  so a stray button press never types into another app. The watch shows `No PowerPoint` instead.
- The row of chips lists the last button presses.
- **Reset** sets the slide counter back to 0. **Stop** shuts the server down.

The panel opens only on this PC (`http://127.0.0.1:8787/yonetim`).

<br clear="right">

## Network and security

- The server listens on your Wi-Fi address and `127.0.0.1` only, not on every interface.
  Requests from outside private address ranges are refused.
- Every request from the phone carries a key. The key is generated on first run into `token.txt`,
  built into your copy of the app, and ignored by git.
- Nothing is sent outside your network.
- Windows Firewall: allow Python when asked, on **Private** networks. To open only this port, run in an
  admin PowerShell:

  ```powershell
  New-NetFirewallRule -DisplayName "WristNext" -Direction Inbound -Protocol TCP -LocalPort 8787 -RemoteAddress LocalSubnet -Profile Private -Action Allow
  ```

## Troubleshooting

| Symptom | Fix |
|---|---|
| Watch shows a song from another app | Pause other players, tap Disconnect / Connect in the app |
| Watch shows `PC offline` | Same Wi-Fi? Is `WristNext.bat` running? Firewall rule above |
| PC's IP changed (new network) | Edit the address in the phone app, or delete `wristnext.apk` and run `WristNext.bat` again |
| Watch shows `No PowerPoint` | Click the slide show once |
| Venue Wi-Fi blocks devices from seeing each other | Connect the PC to the phone's hotspot and update the address in the app |

## Files

| Path | Purpose |
|---|---|
| `WristNext.bat` | Starts everything |
| `windows/central_windows.py` | Server: local network only, slide control only, panel |
| `windows/slayt_windows.py` | Sends arrow keys to PowerPoint |
| `windows/panel.html` | Control panel |
| `windows/build_apk.ps1` | Builds the Android app on Windows without Gradle |
| `app/` | Android app source |
| `central.py`, `config.py`, `modos/` | Server core from punho, unchanged |

## Credits

Built on [punho](https://github.com/canpse/punho) by Lucas Campestrini (MIT). punho runs on Linux and has
more modes (quiz, metronome, Claude Code approvals, server control). This repository keeps its phone app and
server core and adds Windows key input, local-network-only binding, a control panel and a Windows build script.
The original documentation is in [`docs/punho`](docs/punho).

## License

[MIT](LICENSE)
