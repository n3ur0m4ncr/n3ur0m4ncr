<div align="center">

<img src="assets/banner.svg" alt="n3ur0m4ncr — Android Systems, Low-Latency Video & Performance Engineering" width="100%" />

<br />

**English** · [**Português (BR)**](https://github.com/n3ur0m4ncr/n3ur0m4ncr/blob/main/README.pt-BR.md)

<br />

[![Focus](https://img.shields.io/badge/Focus-Android%20%26%20Low--Latency%20Systems-0EA5E9?style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr?tab=repositories)
[![License](https://img.shields.io/badge/Open%20Source-MIT%20Licensed-7F52FF?style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr?tab=repositories)
[![Telemetry CI](https://img.shields.io/github/actions/workflow/status/n3ur0m4ncr/n3ur0m4ncr/update-telemetry.yml?label=Telemetry&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/n3ur0m4ncr/actions)

</div>

---

### Engineering Focus

Independent systems & software engineer building **resource-efficient Android/TV & automotive applications**, **ultra-low-latency video/audio pipelines**, **hardware-tuned performance toolkits**, and **privacy-first browser extensions**.

*Engenheiro de sistemas independente focado em apps Android/TV e automotivos ultraleves, streaming de baixíssima latência, otimização de hardware e ferramentas locais focadas em privacidade.*

- **Constrained-Hardware Android Engineering** — Native Kotlin applications crafted for Fire TV Stick 4K and Allwinner T3L automotive head units with minimal APK footprint (`~2.4 MB`), zero-allocation decode paths, and strict RAM budgets.
- **Low-Latency Media & Networking** — Custom binary full-duplex TCP/UDP protocols (`TCP_NODELAY`, `IPTOS_LOWDELAY`), zero-B-frame H.264 hardware encoding/decoding, PCM audio routing, and OS/GPU frame-pacing automation.
- **Runtime Instrumentation & Privacy** — Frida IL2CPP runtime hooking, multi-layer WebView ad/tracker engines (`~200k` domains in `~1.5 MB` RAM), and zero-telemetry Manifest V3 content blockers.

---

### Featured Projects

| Project | Stack | Status | Engineering Highlights |
| :--- | :--- | :--- | :--- |
| [**`brave-fire-tv`**](https://github.com/n3ur0m4ncr/brave-fire-tv) | `Kotlin` · `Android TV` | [![Release](https://img.shields.io/github/v/release/n3ur0m4ncr/brave-fire-tv?color=FB542B&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/brave-fire-tv/releases) [![CI](https://img.shields.io/github/actions/workflow/status/n3ur0m4ncr/brave-fire-tv/android-ci.yml?label=CI&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/brave-fire-tv/actions) | Lightweight (`~2.4 MB`) Brave-inspired Fire TV / Android TV browser with 7-layer Shields Ultra (`~200k` domains in `~1.5 MB` RAM), 60 FPS GPU cursor, and Wi-Fi smartphone Touchpad & Keyboard. |
| [**`carmirror-pro`**](https://github.com/n3ur0m4ncr/carmirror-pro) | `Kotlin` · `MediaCodec` | [![Release](https://img.shields.io/github/v/release/n3ur0m4ncr/carmirror-pro?color=00D4FF&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/carmirror-pro/releases) [![CI](https://img.shields.io/github/actions/workflow/status/n3ur0m4ncr/carmirror-pro/build-apks.yml?label=CI&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/carmirror-pro/actions) | Automotive wireless screen mirroring for Allwinner T3L head units: zero-B-frame H.264 HW pipeline, CedarX IDR sync gate, 44.1 kHz PCM audio, Accessibility Touchback, and Hybrid Cloud/LAN OTA. |
| [**`vice-os-firetv`**](https://github.com/n3ur0m4ncr/vice-os-firetv) | `Kotlin` · `Compose` | [![Release](https://img.shields.io/github/v/release/n3ur0m4ncr/vice-os-firetv?color=F472B6&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/vice-os-firetv/releases) [![CI](https://img.shields.io/github/actions/workflow/status/n3ur0m4ncr/vice-os-firetv/android-build.yml?label=CI&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/vice-os-firetv/actions) | Fire TV Stick 4K Wi-Fi & RAM optimizer featuring a Jetpack Compose synthwave dashboard, foreground `BoostService` (`WifiLock`/`WakeLock`), VIP app retention, and reversible ADB scripts. |
| [**`ps5-lossless-scaling-low-latency`**](https://github.com/n3ur0m4ncr/ps5-lossless-scaling-low-latency) | `PowerShell` · `Windows` | [![License](https://img.shields.io/badge/Toolkit-LSFG%203.1-38BDF8?style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/ps5-lossless-scaling-low-latency) | End-to-end latency audit & PowerShell automation eliminating DWM, USB selective suspend, and NVIDIA P-state downclock bottlenecks for `30 → 60 FPS` PS5 capture frame generation. |
| [**`PixeliaLivre`**](https://github.com/n3ur0m4ncr/PixeliaLivre) | `Python` · `Frida` · `JS` | [![Release](https://img.shields.io/github/v/release/n3ur0m4ncr/PixeliaLivre?color=34D399&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/PixeliaLivre/releases) | 13-language desktop panel with Unity IL2CPP runtime instrumentation via Frida (`To Pixelia`), backed by bilingual documentation, architecture diagrams, and validation hashes. |
| [**`gta6-spoiler-filter`**](https://github.com/n3ur0m4ncr/gta6-spoiler-filter) | `JavaScript` · `MV3` | [![Tests](https://img.shields.io/github/actions/workflow/status/n3ur0m4ncr/gta6-spoiler-filter/test.yml?label=Tests&style=flat-square&labelColor=0D1424)](https://github.com/n3ur0m4ncr/gta6-spoiler-filter/actions) | Strict zero-telemetry Manifest V3 anti-spoiler shield executing at `document_start` + subscribable Brave Shields filter list with full-page audio/video shielding and automated tests. |

---

### Core Stack & Tooling

<div align="center">

**Languages**

![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?style=flat-square&logo=kotlin&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=111827)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![C#](https://img.shields.io/badge/C%23-239120?style=flat-square&logo=dotnet&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-0284C7?style=flat-square&logo=gnubash&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-1E293B?style=flat-square&logo=gnubash&logoColor=white)

**Platforms, Media & Systems**

![Android](https://img.shields.io/badge/Android%20%2F%20Fire%20TV-3DDC84?style=flat-square&logo=android&logoColor=111827)
![Jetpack Compose](https://img.shields.io/badge/Jetpack%20Compose-4285F4?style=flat-square&logo=jetpackcompose&logoColor=white)
![Gradle](https://img.shields.io/badge/Gradle-02303A?style=flat-square&logo=gradle&logoColor=white)
![H.264 MediaCodec](https://img.shields.io/badge/H.264%20%2F%20MediaCodec-0EA5E9?style=flat-square&logo=ffmpeg&logoColor=white)
![Frida IL2CPP](https://img.shields.io/badge/Frida%20%2F%20IL2CPP-EF4444?style=flat-square&logo=unity&logoColor=white)
![Manifest V3](https://img.shields.io/badge/Chromium%20MV3-FB542B?style=flat-square&logo=brave&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

</div>

---

### Live Engineering Telemetry

<div align="center">
  <img src="assets/telemetry.svg" alt="Live public codebase distribution and engineering snapshot for n3ur0m4ncr" width="100%" />
</div>

<br />

<div align="center">
  <img src="assets/footer.svg" alt="Engineered for low latency, minimal footprint, and open-source clarity" width="100%" />
</div>
