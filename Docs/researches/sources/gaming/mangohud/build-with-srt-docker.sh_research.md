# Research: sources/gaming/mangohud/build-with-srt-docker.sh

Source group: `group-017886-8e509d6dd204`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/mangohud/.editorconfig`
- **Purpose:** Repository-wide formatting policy for consistent whitespace and newline behavior.
- **Important symbols/config:** `root=true`; default `indent_style=space`, `indent_size=4`; targeted overrides set `indent_size=3` for key C/C++ source paths and Mesa subtree; `meson.build` uses 2 spaces.
- **Dependencies:** EditorConfig-capable editors/IDEs.
- **Integration role:** Keeps coding style stable across mixed code areas (core C/C++, generated/build config, Mesa-imported code style).
- **Risks:** Path globs are specific; new files outside covered patterns may unintentionally use 4-space indent.
- **Study notes:** Check whether 3-space indentation in selected `src/*` paths reflects legacy style that should be preserved during refactors.

### `sources/gaming/mangohud/.git`
- **Purpose:** Marks this directory as a Git submodule working tree.
- **Important symbols/config:** `gitdir: ../../../.git/modules/sources/gaming/mangohud`.
- **Dependencies:** Parent repository’s `.git/modules/...` metadata.
- **Integration role:** Binds MangoHud source snapshot into a larger monorepo/research tree.
- **Risks:** Submodule metadata breaks if parent `.git/modules` path is moved or cleaned.
- **Study notes:** Submodule revision management happens at parent repo level, not here.

### `sources/gaming/mangohud/.gitignore`
- **Purpose:** Excludes build artifacts, packages, caches, and vendored subproject expansions from tracking.
- **Important symbols/config:** Ignores `build*`, tarballs, object/library binaries, `.vscode`, `__pycache__`, and expanded Meson subprojects (`Vulkan-Headers-*`, `imgui-*`, `spdlog-*`, etc.).
- **Dependencies:** Git ignore mechanism; Meson subproject directory layout.
- **Integration role:** Prevents noisy diffs from local builds and dependency fetches.
- **Risks:** Broad globs (e.g., `*.out`, `*.a`) can hide accidentally created source artifacts if misnamed.
- **Study notes:** Ignore entries map directly to build/release scripts and Meson wrap/subproject behavior.

### `sources/gaming/mangohud/.gitmodules`
- **Purpose:** Declares external submodule dependency.
- **Important symbols/config:** Submodule `modules/minhook` from `https://github.com/flightlessmango/minhook`.
- **Dependencies:** Git submodule tooling; remote minhook repository.
- **Integration role:** Supplies Windows hooking dependency used in MinGW/Windows builds.
- **Risks:** Remote URL availability and pinned commit drift can affect reproducibility.
- **Study notes:** Cross-check with `meson.build` Windows path where `minhook` is required.

### `sources/gaming/mangohud/LICENSE`
- **Purpose:** Defines legal terms (MIT) for use, modification, redistribution.
- **Important symbols/config:** Standard MIT grant + warranty/liability disclaimer.
- **Dependencies:** None (legal document).
- **Integration role:** Enables broad downstream packaging and redistribution.
- **Risks:** None technical; packaging must preserve copyright/license text.
- **Study notes:** DFSG/source-clean scripts align with redistribution concerns but are separate from license permissiveness.

### `sources/gaming/mangohud/README.md`
- **Purpose:** Primary user/developer documentation: build/install methods, runtime usage, configuration, logging, metrics support matrix.
- **Important symbols/config:** Core env vars (`MANGOHUD`, `MANGOHUD_CONFIG`, `MANGOHUD_CONFIGFILE`, `MANGOHUD_PRESETSFILE`, `MANGOHUD_DLSYM`), Meson feature toggles, keybind defaults, FPS logging workflow.
- **Dependencies:** Documents runtime stack (Vulkan/OpenGL, X11/Wayland, optional NVML/XNVCtrl/DBus, Python tools for plotting).
- **Integration role:** Connects build scripts + Meson options to end-user operational behavior.
- **Risks:** Large option surface can drift from actual implementation; distro/package instructions can age quickly.
- **Study notes:** Treat as behavioral spec for config precedence and supported metrics; verify critical claims against `src/` and Meson options during deeper research.

### `sources/gaming/mangohud/build-source.sh`
- **Purpose:** Produces source tarballs, including a DFSG-pruned variant.
- **Important symbols/config:** `git describe`-based version naming; Meson `dist`; DFSG cleanup removes `include/nvml.h`, `modules/minhook`, selected bundled subprojects/artifacts.
- **Dependencies:** `meson`, `tar`, Git tags, existing subproject layout.
- **Integration role:** Packaging pipeline for source releases and stricter redistribution channels.
- **Risks:** Hardcoded removal paths/patterns may break if subproject names/layout change.
- **Study notes:** Script codifies what maintainers consider non-DFSG or unnecessary vendored content.

### `sources/gaming/mangohud/build-srt.sh`
- **Purpose:** Specialized build/package flow for Steam Runtime SDK environments (32/64-bit outputs).
- **Important symbols/config:** Uses `debian_chroot` fields for runtime metadata; builds `meson64` + `meson32`; packages into `build-srt/MangoHud-<version>_<runtime>-<srt>.tar.gz`.
- **Dependencies:** Apt/dpkg, pip, Meson, Ninja, GCC multilib, downloaded `libxnvctrl` debs, Git submodules.
- **Integration role:** Produces runtime-targeted distributables for Steam ecosystem compatibility.
- **Risks:** Fetches old hardcoded external artifacts over HTTP/URLs; dependency bootstrap is brittle and network-dependent.
- **Study notes:** Compare with generic `build.sh`; this script prioritizes reproducible Steam Runtime outputs over distro-native install flow.

### `sources/gaming/mangohud/build-with-srt-docker.sh`
- **Purpose:** Orchestrates containerized Steam Runtime build from a selected branch/runtime snapshot.
- **Important symbols/config:** Parameters `BRANCH`, `RUNTIME`, `VERSION`; generates Dockerfile from template; caches runtime sysroot tarball; runs `build-srt.sh clean build package release`.
- **Dependencies:** Docker, `wget`, remote Steam Runtime snapshot hosting, Git clone from upstream MangoHud.
- **Integration role:** End-to-end automation wrapper around `build-srt.sh` for clean isolated builds.
- **Risks:** Network and remote snapshot availability; uses `git://` protocol for clone; build reproducibility tied to external snapshot version and template assumptions.
- **Study notes:** Script is release-engineering glue, not project-local compilation logic.

### `sources/gaming/mangohud/build.sh`
- **Purpose:** Main developer/operator build/install script for local systems.
- **Important symbols/config:** Distro detection via `/etc/os-release`; dependency resolution per distro from `build_deps.sh`; commands `configure/build/package/install/reinstall/uninstall/release`; dual-arch Meson builds.
- **Dependencies:** Shell tools, package managers (`pacman/dnf/apt/zypper/eopkg`), Meson/Ninja, Git submodules, root escalation (`sudo`/`doas`).
- **Integration role:** Operational entrypoint for building and system-wide installing MangoHud artifacts and Vulkan layer files.
- **Risks:** Privileged file deletion/installation; distro heuristics and package names can drift; symlink layout assumptions may mismatch nonstandard systems.
- **Study notes:** Installation logic reveals runtime library search-path compatibility strategy (`/usr/lib/mangohud` symlink mesh for triplets/tls).

### `sources/gaming/mangohud/build_deps.sh`
- **Purpose:** Central package-name maps for distro-specific dependency installation.
- **Important symbols/config:** `DEPS_ARCH`, `DEPS_FEDORA`, `DEPS_DEBIAN`, `DEPS_SOLUS`, `DEPS_SUSE`, `DEPS_SUSE_EXTRA`.
- **Dependencies:** Consumed by `build.sh`.
- **Integration role:** Separates dependency data from installer logic for easier maintenance.
- **Risks:** Package names/version expectations can become stale; missing optional/runtime distinctions.
- **Study notes:** Includes both build-time and tooling deps (e.g., numpy/matplotlib for `mangoplot`).

### `sources/gaming/mangohud/meson.build`
- **Purpose:** Canonical build definition for MangoHud libraries/tools.
- **Important symbols/config:** Project settings (`c99`, `c++17`, Meson `>=0.60`), generated `version.h` via `vcs_tag`, compile defines (`SPDLOG_ACTIVE_LEVEL`, platform macros), feature-gated deps (`x11`, `wayland`, `dbus`, `xkb`), Vulkan codegen custom targets, subprojects (`vulkan-headers`, `vulkan-utility-libraries`, `imgui`, `implot`, fallback `spdlog`, Windows `minhook`).
- **Dependencies:** Meson, Python3+Mako, compiler feature probes, wrapped subprojects, system libraries.
- **Integration role:** Core integration hub linking platform options, generated Vulkan sources, third-party libs, and `src/` build.
- **Risks:** Heavy fallback/subproject logic can mask system dependency issues; generated code pipeline depends on Vulkan XML compatibility; strict warnings can break on toolchain changes.
- **Study notes:** This file is the best source for feature truth over README when behavior diverges.

### `sources/gaming/mangohud/meson_options.txt`
- **Purpose:** Declares user-configurable Meson options for feature toggles and build behavior.
- **Important symbols/config:** Options for `with_nvml`, `with_xnvctrl`, `with_x11`, `with_wayland`, `with_dbus`, `use_system_spdlog`, `mangoapp`, `mangohudctl`, `tests`, `mangoplot`, `dynamic_string_tokens`, `with_fex`, etc.
- **Dependencies:** Consumed by `meson.build` and subdirs.
- **Integration role:** Public configuration interface for packagers and advanced builds.
- **Risks:** Option semantics (`feature` vs `boolean` vs `combo`) can be misunderstood; defaults may enable optional surface area unexpectedly.
- **Study notes:** Map these options to conditional branches in `meson.build`/`src` to understand build matrix.

### `sources/gaming/mangohud/mingw32.txt`
- **Purpose:** Meson cross-file for 32-bit Windows (MinGW) builds.
- **Important symbols/config:** `i686-w64-mingw32-*` toolchain binaries; `host_machine` set to Windows x86; `needs_exe_wrapper=true`.
- **Dependencies:** MinGW cross toolchain, Meson cross-compilation support.
- **Integration role:** Enables non-native Windows-target artifact builds from Unix-like hosts.
- **Risks:** Toolchain path/name assumptions; runtime testing needs wrapper/emulation.
- **Study notes:** Coordinate with Windows-specific dependency handling in `meson.build` (`minhook`).

### `sources/gaming/mangohud/mingw64.txt`
- **Purpose:** Meson cross-file for 64-bit Windows (MinGW) builds.
- **Important symbols/config:** `x86_64-w64-mingw32-*` binaries; `host_machine` Windows x86_64; `needs_exe_wrapper=true`.
- **Dependencies:** 64-bit MinGW toolchain.
- **Integration role:** Parallel to `mingw32.txt` for 64-bit target packaging/testing.
- **Risks:** Same as 32-bit cross setup; mismatch with available pkg-config metadata can block builds.
- **Study notes:** Useful for validating portability of core overlay components beyond Linux runtime target.

### `sources/gaming/mangohud/steamrt.Dockerfile.in`
- **Purpose:** Template Dockerfile for constructing Steam Runtime SDK build image.
- **Important symbols/config:** `FROM scratch` + Steam Runtime sysroot tar `ADD`; `%RUNTIME%` placeholder; installs pip/meson/mako and `libxnvctrl` debs.
- **Dependencies:** Steam Runtime sysroot tarball, apt/dpkg inside SDK image, curl.
- **Integration role:** Base image generation used by `build-with-srt-docker.sh`.
- **Risks:** Uses hardcoded package versions and HTTP mirror URLs; fragile if upstream files disappear.
- **Study notes:** Template intentionally minimal and parameterized only by runtime codename.

### `sources/gaming/mangohud/version.h.in`
- **Purpose:** Template header for embedding build/version string.
- **Important symbols/config:** `#define MANGOHUD_VERSION "@VCS_TAG@"`.
- **Dependencies:** Meson `vcs_tag` step in `meson.build`.
- **Integration role:** Provides runtime/version reporting source of truth from Git metadata.
- **Risks:** Non-Git source trees or missing tags may yield less informative version strings.
- **Study notes:** Track where `MANGOHUD_VERSION` is consumed in `src/` for diagnostics/logging/version display.

