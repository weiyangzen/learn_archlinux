# Research: sources/graphics/wlroots/subprojects/wayland-protocols.wrap

Source group: `group-022308-e2c4c1a41a14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/subprojects/libdisplay-info.wrap`
- **Purpose:** Meson wrap file to fetch `libdisplay-info` as a git subproject fallback for wlroots builds.
- **Important symbols/configuration:** `[wrap-git]`, `url=https://gitlab.freedesktop.org/emersion/libdisplay-info.git`, `revision=HEAD`.
- **Dependencies:** Pulls directly from freedesktop GitLab; depends on network + git during configure/build when fallback is used.
- **Integration role:** Provides display/EDID-related parsing library source to wlroots when system package is unavailable or fallback is enabled.
- **Risks:** `revision=HEAD` is non-reproducible and can break builds over time; upstream default-branch changes can alter behavior unexpectedly.
- **Study notes:** Check top-level Meson options (`fallback`, `wrap_mode`) to confirm when this wrap is actually used vs system-installed dependency.

## `sources/graphics/wlroots/subprojects/libdrm.wrap`
- **Purpose:** Declares git source for `libdrm` subproject.
- **Important symbols/configuration:** `[wrap-git]`, `url=https://gitlab.freedesktop.org/mesa/drm.git`, `revision=HEAD`.
- **Dependencies:** freedesktop/Mesa DRM repository; requires git/network for fallback fetch.
- **Integration role:** Supplies DRM userspace interfaces needed by wlroots’ KMS/GBM paths when not using distro-provided `libdrm`.
- **Risks:** Floating `HEAD` can introduce ABI/API drift; build outcomes vary by fetch date.
- **Study notes:** Verify whether wlroots pins `libdrm` via pkg-config first and only uses this wrap in fallback mode.

## `sources/graphics/wlroots/subprojects/libliftoff.wrap`
- **Purpose:** Wrap for `libliftoff` git source.
- **Important symbols/configuration:** `[wrap-git]`, `url=https://gitlab.freedesktop.org/emersion/libliftoff.git`, `revision=HEAD`.
- **Dependencies:** freedesktop GitLab + git/network.
- **Integration role:** Enables plane-allocation/composition helper library for DRM compositing optimization paths.
- **Risks:** `HEAD` instability; performance/behavior regressions possible if upstream heuristics change.
- **Study notes:** Correlate with wlroots DRM backend feature toggles to see whether `libliftoff` is optional or hard-required in this tree.

## `sources/graphics/wlroots/subprojects/libxkbcommon.wrap`
- **Purpose:** Wrap for fetching `libxkbcommon`.
- **Important symbols/configuration:** `[wrap-git]`, `url=https://github.com/xkbcommon/libxkbcommon.git`, `revision=HEAD`.
- **Dependencies:** GitHub source availability + git/network.
- **Integration role:** Provides keyboard keymap/state handling dependency used by wlroots input stack.
- **Risks:** Unpinned `HEAD` impacts reproducibility; cross-host differences if fetched at different times.
- **Study notes:** Confirm whether build prefers system `libxkbcommon` and whether fallback can be disabled for distro packaging compliance.

## `sources/graphics/wlroots/subprojects/pixman.wrap`
- **Purpose:** Wrap for `pixman` subproject source.
- **Important symbols/configuration:** `[wrap-git]`, `url=https://gitlab.freedesktop.org/pixman/pixman.git`, `revision=HEAD`.
- **Dependencies:** freedesktop GitLab + git/network.
- **Integration role:** Supplies pixel-manipulation primitives used indirectly by rendering/compositing paths.
- **Risks:** `HEAD` may introduce build-system or SIMD-path changes that affect portability/perf.
- **Study notes:** Check if pixman is pulled only for software rendering-related configurations or always part of dependency closure.

## `sources/graphics/wlroots/subprojects/seatd.wrap`
- **Purpose:** Wrap for fetching `seatd`.
- **Important symbols/configuration:** `[wrap-git]`, `url=https://git.sr.ht/~kennylevinsen/seatd`, `revision=HEAD`.
- **Dependencies:** SourceHut git hosting + network access.
- **Integration role:** Provides seat/session management backend dependency used in non-systemd/logind setups.
- **Risks:** Floating `HEAD`; external host availability differences; potential runtime privilege/session behavior changes across upstream commits.
- **Study notes:** Review wlroots session backend selection logic to understand when seatd is chosen versus logind/libseat alternatives.

## `sources/graphics/wlroots/subprojects/wayland-protocols.wrap`
- **Purpose:** Wrap for `wayland-protocols` repository.
- **Important symbols/configuration:** `[wrap-git]`, `url=https://gitlab.freedesktop.org/wayland/wayland-protocols.git`, `revision=HEAD`.
- **Dependencies:** freedesktop Wayland protocols repo.
- **Integration role:** Supplies XML protocol definitions used at build time for scanner/codegen and protocol support matrix.
- **Risks:** Protocol additions/changes at `HEAD` can affect generated interfaces and compatibility expectations.
- **Study notes:** Map wlroots’ required protocol set and minimum protocol versions to reduce ambiguity from floating upstream.

## `sources/graphics/wlroots/subprojects/wayland.wrap`
- **Purpose:** Wrap for core `wayland` repository (`wayland` + `wayland-scanner` tooling).
- **Important symbols/configuration:** `[wrap-git]`, `url=https://gitlab.freedesktop.org/wayland/wayland.git`, `revision=HEAD`.
- **Dependencies:** freedesktop Wayland core repo.
- **Integration role:** Provides core protocol library/tooling dependency central to wlroots build and runtime protocol handling.
- **Risks:** `HEAD` drift can change scanner output, ABI expectations, or build flags; high reproducibility risk.
- **Study notes:** For stable research/build baselines, pin commit hashes or tags across all wraps, especially `wayland` and `wayland-protocols` pairs.

