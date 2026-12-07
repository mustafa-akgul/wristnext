<p align="center">
  <img src="docs/cover.png" alt="WristNext" width="100%">
</p>

<h1 align="center">WristNext</h1>

<p align="center">
  <b>Next slide. From your wrist.</b><br>
  Turn your Xiaomi or Redmi watch into a PowerPoint clicker.
</p>

<p align="center">
  <a href="https://github.com/mustafa-akgul/wristnext/releases/latest"><img src="https://img.shields.io/github/v/release/mustafa-akgul/wristnext?style=flat-square&label=download&color=2f6fed" alt="Download"></a>
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-2f6fed?style=flat-square" alt="Windows 10 | 11">
  <img src="https://img.shields.io/badge/Android-8%2B-2f6fed?style=flat-square" alt="Android 8+">
  <img src="https://img.shields.io/badge/price-free-22c55e?style=flat-square" alt="Free">
  <img src="https://img.shields.io/badge/license-MIT-8a919c?style=flat-square" alt="MIT">
</p>

<p align="center">
  <a href="#get-started">Get started</a> · <a href="#faq">FAQ</a> · <a href="TECH_STACK.md">How it works</a> · <a href="README.tr.md">Türkçe</a>
</p>

---

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>Press. It moves.</h3>
      Tap ⏭ on the watch and the next slide appears. ⏮ goes back, ⏯ blanks the screen.
    </td>
    <td width="33%" valign="top">
      <h3>No watch app</h3>
      Works with the watch's built-in Music controls. Nothing to install on the watch.
    </td>
    <td width="33%" valign="top">
      <h3>Stays on your Wi-Fi</h3>
      No account, no cloud. Your phone talks to your PC over the local network only.
    </td>
  </tr>
</table>

## Get started

**1. Start it on your PC**
Download this repo and double-click `WristNext.bat`. A small control panel opens.

**2. Pair your phone**
In the panel, open **Pair phone** and scan the QR code with your phone's camera. Tap **Install the app**, then **Connect**.

**3. Present**
Open **Music** on your watch. Start your slide show in PowerPoint and click the slide once.

That's it. Next time, steps 1 and 3 are enough.

## Controls

| On the watch | In PowerPoint |
|:---:|:---|
| ⏭ | Next slide |
| ⏮ | Previous slide |
| ⏯ | Black screen on / off |

## Control panel

<img src="docs/panel.png" alt="WristNext control panel" width="280" align="right">

One look tells you if you're ready:

- **Phone** turns green when your phone is connected.
- **PowerPoint** turns green when your slides are in front.
- The watch preview shows exactly what your watch shows.
- Recent presses, a counter reset, and a stop button.

Slides only move while PowerPoint is in front, so a stray tap never types into another app.

<br clear="right">

## Why WristNext

| | WristNext | Typical presenter apps |
|---|:---:|:---:|
| Xiaomi / Redmi watches | ✓ | Mostly Apple Watch or Wear OS |
| App on the watch | Not needed | Required |
| Account or subscription | None | Often |
| Works offline (local Wi-Fi) | ✓ | Varies |
| Open source | ✓ | Rarely |

## What you need

- A Windows 10 or 11 PC with [Python](https://www.python.org/downloads/) installed
- An Android phone with **Mi Fitness**, paired with your watch
- Phone and PC on the same Wi-Fi

Tested on **Redmi Watch 5 Active**. Other Xiaomi and Redmi watches with music controls should work the same way.

## FAQ

**Does it work with Google Slides or Keynote?**
Today it targets PowerPoint on Windows.

**The watch says `PC offline`.**
Check that the phone and PC are on the same Wi-Fi and that `WristNext.bat` is running. If Windows asks about the firewall, allow it on private networks.

**The watch shows a song from another app.**
Pause other music apps, then tap Disconnect and Connect in WristNext.

**The watch says `No PowerPoint`.**
Click your slide show once so PowerPoint is in front.

**The venue Wi-Fi doesn't let devices see each other.**
Connect your PC to your phone's hotspot and update the address in the phone app.

**Is my PC exposed to the network?**
No. WristNext listens only on your local network, every request needs a private key, and the control panel opens only on your PC. Details in [TECH_STACK.md](TECH_STACK.md).

---

<sub>Built on <a href="https://github.com/canpse/punho">punho</a> by Lucas Campestrini. Released under the <a href="LICENSE">MIT License</a>.</sub>
