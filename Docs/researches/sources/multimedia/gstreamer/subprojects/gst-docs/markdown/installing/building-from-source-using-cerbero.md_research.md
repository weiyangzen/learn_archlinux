# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/building-from-source-using-cerbero.md

Source group: `group-023941-c7fc5ff8e7b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/building-from-source-using-cerbero.md`

- **Purpose**: Build/deploy-focused guide for using Cerbero as GStreamer’s cross-platform build/package aggregator (native + cross builds), especially for Android/iOS/UWP and distro/package production.
- **Important symbols/config**:
  - Entry command: `./cerbero-uninstalled`
  - Core flows: `bootstrap`, `package gstreamer-1.0`, `list-packages`, `list`, `build`, `buildone`, `wipe`
  - Cross-target selection: `-c config/*.cbc`
  - Feature toggles: `-v <variant>` / `-v no<variant>`; persistent config via `~/.cerbero/cerbero.cbc`
  - Artifact selection: `--artifact tarball|msi|pkg|wheel` (noted as expanded in 1.28+)
  - Custom source pinning: `recipes_remotes`, `recipes_commits` in `localconf.cbc`
- **Dependencies/prereqs**:
  - Linux: Python 3.6+; distro package manager used during bootstrap
  - macOS: Xcode Command Line Tools
  - Windows: PowerShell bootstrap script + Chocolatey-installed toolchain (VS Build Tools, CMake, MSYS2, Git, Python 3.11+, WiX)
  - Optional env vars for specific features: `QMAKE`/`QMAKE6`, `QT5_PREFIX`, `INTELMEDIASDKROOT`, `PKG_CONFIG_PATH`
- **Integration role**: Complements Meson docs by covering cases where monorepo/gst-build is insufficient (mobile/UWP packaging, non-Meson external deps, reproducible SDK artifacts, CI staging/offline flows).
- **Risks / caveats**:
  - Long bootstrap/build times, especially on Windows
  - Windows AV interference can cause random build failures/perf degradation
  - Variant ordering matters (last enable/disable wins)
  - Qt/Intel feature variants hard-fail if requirements missing
  - Cross builds require passing consistent `-c` config to all steps
- **Study notes**:
  - Strong operational doc: platform matrix + command recipes + CI split phases
  - Version-awareness appears in artifact type and Rust/Qt feature notes; keep this doc in sync with Cerbero release behavior.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/building-from-source-using-meson.md`

- **Purpose**: Recommended developer workflow for modifying GStreamer source on Linux/macOS/Windows using Meson/Ninja (monorepo era), with historical guidance for older `gst-build` branches.
- **Important symbols/config**:
  - Configure/build: `meson setup <builddir>`, `ninja` or `ninja -C <builddir>`, `meson compile -C`
  - Dev shell: `meson devenv -C <builddir>`
  - Options: `meson configure [builddir]`, `-D<option>=<value>`
  - Tests: `meson test`, `meson test --list`, `--print-errorlogs`
  - Windows compiler control: `meson setup --vsenv builddir`
  - Cross env export trick: `meson devenv --dump | sed ... > meson.env`
- **Dependencies/prereqs**:
  - Meson + Ninja toolchain
  - Windows path emphasizes VS 2022+, Python 3.8+, Meson 0.59+
  - Optional `gst-devtools` for `gst-validate-launcher`
- **Integration role**: Primary “inner loop” developer path; explicitly contrasted with Cerbero for packaging/mobile/UWP needs.
- **Risks / caveats**:
  - Mixed-era wording: references “will become 1.20” and older branch strategy; likely partially stale
  - `devenv` intentionally blocks running meson/ninja inside that shell
  - Toolchain auto-detection on Windows can pick wrong compiler if PATH polluted
- **Study notes**:
  - Key conceptual split: monorepo (1.19/1.20+) vs legacy `gst-build` (1.16/1.18)
  - Environment variable section is important for debugging plugin discovery/registry issues.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/for-android-development.md`

- **Purpose**: Android integration guide for prebuilt GStreamer binaries, tutorial builds, and NDK-based project wiring (JNI + `Android.mk`).
- **Important symbols/config**:
  - Required env: `GSTREAMER_ROOT_ANDROID` (or `GSTREAMER_ROOT`)
  - Build systems shown: Eclipse/ndk-build, command line (`android`, `ant`, `adb`), Gradle/Android Studio
  - `Android.mk` integration keys: `LOCAL_SHARED_LIBRARIES := gstreamer_android`, `GSTREAMER_PLUGINS`, `G_IO_MODULES`, `GSTREAMER_EXTRA_DEPS`, include `gstreamer.mk`
  - Plugin grouping support via `plugins.mk` categories (`CORE`, `CODECS`, `NET`, etc.)
- **Dependencies/prereqs**:
  - Android SDK + NDK matching binary package expectations
  - JNI familiarity assumed
  - Tutorial project under `subprojects/gst-docs/examples/tutorials/android`
- **Integration role**: Platform-specific consumer guide for shipping apps with prebuilt SDK rather than building GStreamer itself.
- **Risks / caveats**:
  - Significant legacy content (Eclipse, `ant`, `android update project`, old NDK notes, Cygwin/Windows linker workaround)
  - Mixed modern/legacy build paths may confuse readers
  - Plugin selection directly impacts binary size and feature availability
- **Study notes**:
  - Most durable technical value is the `Android.mk` linkage model and plugin/category strategy.
  - Treat older tool instructions as historical unless validated against current Android toolchain.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/for-ios-development.md`

- **Purpose**: iOS/tvOS setup guide for consuming prebuilt GStreamer as `.xcframework` and running tutorials/new projects in Xcode.
- **Important symbols/config**:
  - Distribution format note: `.xcframework` (starting 1.28)
  - Placement convention for tutorials: `GStreamer.xcframework` next to `GStreamer iOS Tutorials.xcodeproj`
  - Supported targets called out (ARM64 device + ARM64/X86_64 simulator as of 1.28.1)
- **Dependencies/prereqs**:
  - Xcode + iOS SDK; minimum iOS 12.0
- **Integration role**: Minimal platform onboarding path for Apple mobile/TV environments, complementary to general install/build docs.
- **Risks / caveats**:
  - Thin operational detail; relies on external tutorial sources for deeper setup
  - Version-specific support statements may age quickly
- **Study notes**:
  - Compared to Android doc, this one is intentionally concise and modernized around xcframework consumption.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/index.md`

- **Purpose**: Entry hub for installation docs with platform navigation via linked images.
- **Important symbols/config**:
  - Routes to `on-mac-osx.md`, `on-windows.md`, `for-android-development.md`, `for-ios-development.md`, `on-linux.md`
- **Dependencies/prereqs**:
  - Depends on image assets and linked markdown files existing at expected paths
- **Integration role**: Top-level documentation router for installation section.
- **Risks / caveats**:
  - If downstream pages are stale, this index still funnels users there without warning
- **Study notes**:
  - Structurally simple; quality depends entirely on linked platform documents.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/on-linux.md`

- **Purpose**: Linux package-install and quick compile/run tutorial guidance using distro packages.
- **Important symbols/config**:
  - Fedora install line (`dnf ...`)
  - Debian/Ubuntu install line (`apt-get ...`)
  - Build flags pattern: ``pkg-config --cflags --libs gstreamer-1.0`` (+ extra libs as needed)
  - Tutorial path reference under `subprojects/gst-docs/examples/tutorials/`
- **Dependencies/prereqs**:
  - Root privileges for package installation
  - `gcc`, `pkg-config`, selected GStreamer dev/runtime packages
- **Integration role**: Fastest route for users who consume distro-provided GStreamer instead of building from source.
- **Risks / caveats**:
  - Package names/features can drift across distro releases
  - Mentions `gst-sdk-shell`/autotools context that may not match modern workflows
- **Study notes**:
  - Good baseline for local experimentation; advanced/bleeding-edge work should shift to Meson/Cerbero docs.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/on-mac-osx.md`

- **Purpose**: macOS binary SDK installation and integration guide (framework usage, Xcode/manual compile, pkg-config usage).
- **Important symbols/config**:
  - Framework paths under `/Library/Frameworks/GStreamer.framework/...`
  - Xcode setup knobs: framework link + header/library search paths + hardened runtime disable note
  - Manual compile examples with `clang`, `-F`, `-framework GStreamer`, and pkg-config-based alternative
  - Env setup for framework-provided `pkg-config`: `PKG_CONFIG_PATH`, `PATH`
- **Dependencies/prereqs**:
  - macOS + Xcode; downloads from GStreamer macOS binaries
- **Integration role**: Consumer-side app development guidance for framework-based integration.
- **Risks / caveats**:
  - Supported OS list (10.6–10.11) and old Xcode references are clearly legacy
  - Security-signing/hardened runtime advice may require modern revalidation
- **Study notes**:
  - Valuable technical content is the concrete framework and linker mechanics, despite dated platform matrix text.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/installing/on-windows.md`

- **Purpose**: Windows binary install and Visual Studio integration guidance for runtime + development packages.
- **Important symbols/config**:
  - Installer artifacts: runtime/devel MSI packages
  - Core env vars: `GSTREAMER_ROOT_X86` / `GSTREAMER_ROOT_X86_64`, `PATH`, `GST_PLUGIN_PATH`, `GST_PLUGIN_SYSTEM_PATH`
  - Plugin search path behavior and VS property-sheet workflow (`gstreamer-1.0.props`)
- **Dependencies/prereqs**:
  - Recommended Windows 10+ and VS 2019+ (but doc contains older VS 2010-specific workflows)
- **Integration role**: Platform-specific onboarding for app developers consuming prebuilt GStreamer on Windows.
- **Risks / caveats**:
  - Doc explicitly flags parts as out of date
  - Contains substantial legacy guidance (VS 2010, WinDDK 7.1, old runtime linking strategy)
  - Potential architecture mismatch pitfalls (Win32 vs x64 package/config)
- **Study notes**:
  - Keep only enduring concepts: install both runtime+devel, align architecture, and ensure plugin discovery paths.
  - Treat property-sheet/runtime-DDK sections as historical unless modernized elsewhere.

