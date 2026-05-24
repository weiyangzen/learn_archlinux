# Research: sources/multimedia/gstreamer/data/machine-files/mingw_w64_x86-64-cross-file.ini

Source group: `group-023709-8613d2c8fa84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/data/machine-files/README.md`
- **Purpose:** Usage guide for cross-compiling GStreamer with `gst-build` + Meson machine/cross files.
- **Important config:** Recommends `meson --cross-file ...`; states Meson only builds deps already ported to Meson.
- **Dependencies:** External toolchains (Android NDK, MinGW), optional distro packages; suggests Cerbero when non-Meson external deps are needed.
- **Integration role:** Human-facing entrypoint tying the machine files in this directory to real build commands.
- **Risks:** Guidance can drift from actual file names/SDK versions; Android note says API `>= 28` while concrete cross files may target other API levels.
- **Study notes:** Treat this as policy + prerequisites, then validate against each `.ini` machine file before use.

### `sources/multimedia/gstreamer/data/machine-files/android_arm64-cross-file.ini`
- **Purpose:** Meson cross file template for Android ARM64 builds.
- **Important symbols/config:** `ndk_path`, `toolchain`, `host_machine` (`android`, `aarch64`), `sys_root`, `c_ld/cpp_ld='gold'`, target compilers `aarch64-linux-android31-clang(++)`.
- **Dependencies:** Android NDK LLVM toolchain layout; linker support for `gold`.
- **Integration role:** Passed via `meson --cross-file` to compile GStreamer for Android device ARM64.
- **Risks:** Placeholder `ndk_path` must be edited; API level pinned to `31` (can mismatch app/deployment target); forcing `gold` may fail on newer NDK setups preferring `lld`.
- **Study notes:** Verify toolchain path, API suffix in compiler names, and linker availability first.

### `sources/multimedia/gstreamer/data/machine-files/ios-cross-file.ini`
- **Purpose:** iOS device (arm64) cross-build profile with aggressive feature gating.
- **Important symbols/config:** iPhoneOS SDK path, `ios_minver=12.0`, shared `common_args`; `subsystem='ios'`; `auto_features='disabled'`; `default_library='static'`; `needs_exe_wrapper=true`; many project/plugin option toggles.
- **Dependencies:** Xcode SDK, clang toolchain, Meson option names across GStreamer subprojects.
- **Integration role:** Defines a reproducible iOS static build surface, explicitly enabling/disabling plugin families.
- **Risks:** Hardcoded SDK path/version floors; disabled `pkg-config/cmake/qmake` can block discovery unless wraps/subprojects exist; option names may change across upstream versions.
- **Study notes:** This file is both toolchain config and feature matrix; keep it version-aligned with GStreamer Meson options.

### `sources/multimedia/gstreamer/data/machine-files/ios-sim-cross-file.ini`
- **Purpose:** iOS Simulator (arm64) counterpart to iOS device config.
- **Important symbols/config:** Simulator SDK path, `-mios-simulator-version-min`, `subsystem='ios-simulator'`; same static/disabled-auto-feature strategy and plugin toggles as device file.
- **Dependencies:** Xcode iPhoneSimulator SDK + clang arm64 simulator support.
- **Integration role:** Produces simulator-targeted artifacts with near-identical feature set to device build for parity.
- **Risks:** Architecture and simulator runtime compatibility issues if host/Xcode expectations differ; same option drift risk as iOS device file.
- **Study notes:** Diff primarily in SDK/subsystem/min-version flag; behavior otherwise intentionally mirrored.

### `sources/multimedia/gstreamer/data/machine-files/macos-native-file.ini`
- **Purpose:** Meson native file for macOS builds (not cross), with curated dependency/tool resolution.
- **Important symbols/config:** SDK/min macOS version, Qt prefix, Homebrew prefix switch (`/opt/homebrew` active), `pkg_config_path` to OpenSSL 1.1, `force_fallback_for` key libs, broad plugin enablement (including WebRTC stack).
- **Dependencies:** Xcode macOS SDK, Homebrew packages, Qt 5.15.2, OpenSSL 1.1 pkg-config metadata.
- **Integration role:** Controls host macOS build reproducibility and avoids accidental system/framework contamination.
- **Risks:** OpenSSL 1.1 and Qt path pinning may be stale; wrong Homebrew prefix on Intel Macs; forced fallbacks can increase build time/complexity.
- **Study notes:** Commented rationale around disabling `cmake` is critical: prevents unintended framework/header pickup from `/Library/Frameworks`.

### `sources/multimedia/gstreamer/data/machine-files/mingw_w64_x86-64-cross-file.ini`
- **Purpose:** Minimal cross file for targeting Windows x86_64 via MinGW-w64.
- **Important symbols/config:** `host_machine` Windows/x86_64; prefixed GNU binutils and compiler binaries (`x86_64-w64-mingw32-*`).
- **Dependencies:** Installed MinGW-w64 toolchain and matching `pkg-config`/`windres`.
- **Integration role:** Baseline Windows cross-target definition used by Meson in Linux-hosted builds.
- **Risks:** Tool prefix/path must match distro packaging; no extra flags/options means platform-specific tuning is external.
- **Study notes:** Good canonical starter; extend for i686 or custom runtime/linker behavior as needed.

### `sources/multimedia/gstreamer/data/machine-files/tvos-cross-file.ini`
- **Purpose:** Apple tvOS device (arm64) cross-build profile.
- **Important symbols/config:** AppleTVOS SDK, `-mtvos-version-min`, `subsystem='tvos'`; same static + disabled-auto-features posture; similar plugin toggles to iOS profiles.
- **Dependencies:** Xcode tvOS SDK, clang, Meson/GStreamer option compatibility.
- **Integration role:** Standardized tvOS build matrix with controlled plugin set and no host tool autodiscovery.
- **Risks:** Hardcoded SDK paths/versions; `qmake/pkg-config/cmake=false` demands well-contained subproject/wrap setup; possible unsupported plugin combinations on tvOS.
- **Study notes:** Structurally parallel to iOS file, easing maintenance but also duplicating drift risk.

### `sources/multimedia/gstreamer/data/machine-files/tvos-sim-cross-file.ini`
- **Purpose:** tvOS Simulator (arm64) build profile matching tvOS device feature policy.
- **Important symbols/config:** AppleTVSimulator SDK, `-mtvos-simulator-version-min`, `subsystem='tvos-simulator'`; same feature gating and binary tool disabling as tvOS device file.
- **Dependencies:** Xcode tvOS Simulator SDK + clang simulator target support.
- **Integration role:** Enables simulator builds with near-device parity for testing/integration workflows.
- **Risks:** Simulator/device runtime divergence despite config parity; same Meson option drift and path pinning concerns.
- **Study notes:** Keep in lockstep with `tvos-cross-file.ini` except for SDK/subsystem/min-version arguments to reduce surprise differences.

