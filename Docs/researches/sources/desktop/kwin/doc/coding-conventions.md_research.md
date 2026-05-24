# Research: sources/desktop/kwin/doc/coding-conventions.md

Source group: `group-010919-6e7de01a83b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/doc/CMakeLists.txt`
- Purpose: Registers documentation subdirectories conditionally during CMake configure, so doc targets are included only when each subdir is present/enabled.
- Important symbols/config: `ecm_optional_add_subdirectory(...)` (ECM macro) for `desktop`, `kwindecoration`, `kwinscreenedges`, `kwintabbox`, `kwintouchscreen`, `kwinvirtualkeyboard`, `windowbehaviour`, `windowspecific`, `kwineffects`.
- Dependencies: KDE ECM (`Extra CMake Modules`) providing `ecm_optional_add_subdirectory`.
- Integration role: Top-level doc aggregation point for KWin docs; keeps build resilient to missing optional doc folders.
- Risks: Silent omission of docs if folder names drift or docs are removed; can hide documentation coverage gaps unless CI checks doc presence explicitly.
- Study notes: Verify where ECM is imported and whether any packaging/docs install step assumes all optional subdirs exist.

## `sources/desktop/kwin/doc/TESTING.md`
- Purpose: Contributor-facing test execution guide for KWin unit/integration tests on X11/Wayland.
- Important symbols/config: `autotests` source location; recommended commands `dbus-run-session xvfb-run ctest` and per-test execution from `build/bin`.
- Dependencies: `Xvfb`, `Xephyr`, `glxgears`, `DMZ-white` cursor theme, `breeze` window decoration, Mesa (for `EGL_MESA_platform_surfaceless`/llvmpipe), and potentially `libglvnd`.
- Integration role: Defines expected pre-merge validation workflow and environment isolation strategy (dedicated DBus session, optional SSH isolation).
- Risks: Environment-sensitive flakiness (GPU driver stack, DISPLAY/session contamination); non-Mesa setups may fail unless GL loader/lib paths are correct.
- Study notes: Cross-check with CI scripts to ensure local instructions match automated test invocation and dependency provisioning.

## `sources/desktop/kwin/doc/coding-conventions.md`
- Purpose: KWin-specific addenda to KDE Frameworks coding style, focusing on readability and known Qt geometry pitfalls.
- Important symbols/config: Guidance on selective `auto` usage; strict cautions around `QRect::right()`/`bottom()` semantics; allowed exception patterns for `moveRight/moveBottom`, `setRight/setBottom`, and same-border comparisons.
- Dependencies: Conceptual dependency on Qt geometry APIs (`QRect`, `QRectF`) and KDE coding standards.
- Integration role: Prevents recurring off-by-one/layout bugs and keeps style decisions consistent across contributors.
- Risks: Misuse of `QRect` edge APIs can introduce subtle geometry regressions; overuse of `auto` can reduce maintainability in complex code paths.
- Study notes: When reviewing geometry code, explicitly check whether border comparisons/manipulations obey the documented “same-border” rule.

## `sources/desktop/kwin/doc/color-management.md`
- Purpose: Architecture-level design doc for KWin color management, including color-space modeling, transformation pipelines, blending/compositing strategy, night light, and capture workflows.
- Important symbols/config: `ColorDescription`, `ColorPipeline`, `ColorPipeline::create`, operation types (transfer/inverse transfer, matrix, multiplier, tonemapper, 1D/3D LUT), metadata (ranges + colorspace types), SDR reference luminance handling, HDR metadata, ICC/VCGT insertion behavior.
- Dependencies: Color science concepts (primaries/white point/transfer functions/XYZ), ICC profile processing, compositor backends (Wayland host compositor image description, DRM/KMS), GPU shader paths.
- Integration role: Core conceptual contract for how surfaces are converted to blending space, composited, then transformed to output signaling; also governs night-light application and screenshot/screencast/color-pick rendering behavior.
- Risks: High complexity and many transform stages increase risk of range/metadata mismatch, clipping, wrong white-point adaptation, or inconsistent results across shader vs KMS paths.
- Study notes: Trace one end-to-end scenario (SDR-on-HDR and HDR screenshot) against this doc to map where tonemapping and reference-luminance scaling occur, then compare with implementation classes that build pipelines.

