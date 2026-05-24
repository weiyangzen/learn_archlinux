# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/meson.build

Source group: `group-024591-6964d0e2767d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/meson.build`

### Purpose
Meson build definition for the bundled `libmfx` dispatcher used by the QSV (`sys/qsv`) area in `gst-plugins-bad`.  
It selects platform-specific dispatcher sources, configures compile flags/deps, and exposes a static internal dependency for the rest of the build.

### Important symbols / configuration
- Source groups:
  - `mfx_win32_sources`: Windows dispatcher implementation files.
  - `mfx_linux_sources`: Linux loader (`dispatcher/linux/mfxloader.cpp`).
  - `vpl_sources`: oneVPL dispatcher/common logic.
- Platform selection:
  - `libmfx_sources = vpl_sources` plus:
    - Windows: `mfx_win32_sources`
    - Linux: `mfx_linux_sources`
    - Else: hard error (`Only Windows or Linux build is supported`).
- Linux-only module search path:
  - `libmfx_modules_dir = get_option('mfx-modules-dir')`
  - Fallback to `join_paths(prefix, get_option('libdir'))`
  - Injected as compile define: `-DMFX_MODULES_DIR="..."`
- Warning suppression:
  - MSVC: `/wd4189`
  - Non-MSVC: several `-Wno-*` suppressions.
- Build products:
  - `libmfx_static = static_library('libmfx-static', ...)`
  - `libmfx_internal_dep = declare_dependency(...)` with includes `dispatcher`, `api`, `api/vpl`.

### Dependencies
- Always depends on `gst_dep`.
- Linux adds runtime-link helpers:
  - `cc.find_library('dl')`
  - `cc.find_library('pthread')`
- Include dirs: `dispatcher`, `api`, and exported `api/vpl`.

### Integration role
Provides an internal static `libmfx` dispatcher dependency for QSV-related compilation in this subtree, abstracting platform differences and exposing a consistent include/link surface through `libmfx_internal_dep`.

### Risks / caveats
- Linux fallback `MFX_MODULES_DIR` is explicitly noted as “likely wrong” in some layouts; runtime module discovery may fail in nonstandard packaging/install paths.
- Broad warning suppression can hide legitimate issues.
- Build support is limited to Windows/Linux; other hosts fail at configure time.

### Study notes
- Confirm where `libmfx_internal_dep` is consumed to understand full QSV link chain.
- Inspect Meson option definition for `mfx-modules-dir` to verify expected distro/package overrides.
- For runtime debugging on Linux, trace how `MFX_MODULES_DIR` is used by `dispatcher/linux/mfxloader.cpp`.

