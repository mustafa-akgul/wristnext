# Tech stack

How WristNext works under the hood. For setup, see the [README](README.md).

## Architecture

```mermaid
flowchart LR
  W["Watch<br/>Music screen"] -- "Bluetooth<br/>(Mi Fitness)" --> P["Phone<br/>WristNext app"]
  P -- "HTTP over local Wi-Fi<br/>+ key" --> C["PC<br/>Python server"]
  C -- "Right / Left / B<br/>keystroke" --> S["PowerPoint"]
  C -. "text line" .-> P
  P -. "song title" .-> W
```

The watch's music screen controls whichever Android app is playing media. The phone app registers a
media session and plays half a second of silence, so the watch's ⏮ ⏯ ⏭ buttons are delivered to it. Each press
becomes an HTTP request to the PC. The PC answers with one line of text, which the phone publishes as the
"song title", so it appears on the watch.

## Components

| Part | Stack | Files |
|---|---|---|
| Phone app | Java, Android `MediaSession`, foreground service. No Gradle, no third-party libraries | `app/` |
| Server | Python 3 standard library `http.server`, long polling | `central.py`, `windows/central_windows.py` |
| Key input | [pynput](https://pypi.org/project/pynput/) `SendInput`; foreground window check via Win32 `ctypes` | `windows/slayt_windows.py` |
| Control panel | Single HTML file, vanilla JS, inline SVG icons | `windows/panel.html` |
| QR code | [qrcode](https://pypi.org/project/qrcode/) (SVG output) | `windows/central_windows.py` |
| Watch text rules | 16-character line, glyph whitelist for the watch font | `modos/tela.py` |
| Launcher | Windows batch | `WristNext.bat` |
| App build | `javac` → `d8` → `aapt2` → `zipalign` → `apksigner`, PowerShell | `windows/build_apk.ps1` |

## Protocol

| Request | From | Purpose |
|---|---|---|
| `POST /botao?b=proxima\|anterior\|play` | Phone | A button press. Returns the new watch line |
| `GET /espera?versao=N` | Phone | Long poll (up to 25 s) for watch line changes |
| `GET /pair?t=KEY` | Phone browser | Pairing page (the panel QR code points here) |
| `GET /app.apk?t=KEY` | Phone browser | Download the app from this PC (falls back to GitHub Releases) |
| `GET /yonetim`, `/yonetim/durum`, `/yonetim/qr.svg` | This PC only | Control panel and its status |
| `POST /yonetim/sifirla`, `/yonetim/kapat` | This PC only | Reset counter, stop server |

## Security

- **Bind address.** The server listens on the PC's Wi-Fi address and `127.0.0.1`, never `0.0.0.0`.
- **Private networks only.** Requests from addresses outside private ranges get `403`.
- **Key.** `token.txt` is generated on first run (`secrets.token_urlsafe`). The phone receives it during
  pairing and sends it as `X-Token` on every request. Without it: `403`. The app asks before saving a new PC.
- **Panel.** `/yonetim` routes answer only to loopback clients. From the network they return `404`.
- **Reduced surface.** The server core comes from punho, which has more modes. WristNext loads only the
  slide mode and returns `404` for the other routes (approval hooks, notifications, menu editing).
- **Focus guard.** Keystrokes are sent only when `POWERPNT.EXE` owns the foreground window.
- **No outbound traffic.** Nothing is sent outside the local network.
- **Not in git.** `token.txt`, `chave.jks`, `wristnext.apk`, `acoes.log` and `config.json` are ignored.

Traffic is plain HTTP on the local network. Anyone on the same Wi-Fi who captures traffic could read the key;
use a trusted network or your phone's hotspot.

Windows Firewall rule limited to this port and the local subnet (admin PowerShell):

```powershell
New-NetFirewallRule -DisplayName "WristNext" -Direction Inbound -Protocol TCP -LocalPort 8787 -RemoteAddress LocalSubnet -Profile Private -Action Allow
```

## Pairing

1. The panel QR code opens `http://PC:8787/pair?t=KEY` in the phone browser.
2. **Install the app** downloads `wristnext.apk` from the PC, or from the latest GitHub release.
3. **Connect** opens `wristnext://pair?u=ADDRESS&k=KEY` (as an Android `intent://` link). The app asks for
   confirmation, saves both values and connects.

The released APK is the same for everyone and contains no address or key.

## Building the phone app

`WristNext.bat` downloads the app from the latest GitHub release on first run. To build it yourself:

```powershell
powershell -ExecutionPolicy Bypass -File windows\build_apk.ps1
```

Needs JDK 17+ and the Android SDK with `platforms;android-34` and `build-tools;36.0.0` (Android Studio installs
both). The script finds them in `%LOCALAPPDATA%\Android\Sdk` or `ANDROID_HOME`.

Application id: `io.github.mustafaakgul.wristnext`, so it installs alongside punho.

## Server options

```powershell
python -X utf8 windows\central_windows.py               # find the Wi-Fi address automatically
python -X utf8 windows\central_windows.py --ip 192.168.1.20
python -X utf8 windows\central_windows.py --url         # print the address the phone should use
```

## Repository layout

| Path | Contents |
|---|---|
| `WristNext.bat` | Launcher |
| `windows/` | Windows server, key input, panel, app build script |
| `app/` | Android app source |
| `central.py`, `config.py`, `modos/` | Server core from punho, unchanged |
| `docs/` | Images; original punho documentation in `docs/punho/` |
| `hooks/`, `web/`, `dados/`, `*.sh` | punho files for Linux, not used on Windows |

## Credits

The phone app, server core and watch display rules come from [punho](https://github.com/canpse/punho) by
Lucas Campestrini (MIT). WristNext adds Windows key input, local-only binding, the control panel and the
Windows build.
