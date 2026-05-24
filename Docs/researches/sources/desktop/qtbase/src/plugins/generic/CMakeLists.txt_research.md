# Research: sources/desktop/qtbase/src/plugins/generic/CMakeLists.txt

Source group: `group-014518-da4bde97ce1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/generic/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for QtBase “generic” input plugins. It conditionally includes plugin subdirectories based on platform and feature flags, controlling which input backends are built.

### Important Symbols / Configuration
- `QT_FEATURE_evdev`  
  Enables Linux evdev plugin set:
  - `evdevmouse`
  - `evdevtouch`
  - `evdevkeyboard`
- `QT_FEATURE_evdev AND QT_FEATURE_tabletevent`  
  Gates `evdevtablet` on both evdev support and tablet event support.
- `QT_FEATURE_vxworksevdev`  
  Enables VxWorks evdev plugins:
  - `vxkeyboard`
  - `vxmouse`
  - `vxtouch`
- `QT_FEATURE_tslib` → `tslib`
- `QT_FEATURE_tuiotouch` → `tuiotouch`
- `QT_FEATURE_libinput` → `libinput`
- `FREEBSD` block currently commented out:
  - `bsdkeyboard`, `bdsmouse` disabled with `TODO: QTBUG-112770`.

### Dependencies
- Build-time dependency on Qt feature-detection/configuration machinery that defines `QT_FEATURE_*` variables.
- Implicit dependency on each subdirectory containing valid plugin CMake targets.
- Platform condition branch for `FREEBSD`.

### Integration Role
Acts as the aggregation point for generic input plugin backends in QtBase. It ensures backend compilation is aligned with configured capabilities and target OS, preventing unsupported plugins from entering the build.

### Risks / Maintenance Concerns
- Feature-flag mismatches can silently skip expected plugins.
- Commented FreeBSD backends indicate known gap/technical debt (`QTBUG-112770`), potentially affecting FreeBSD input support coverage.
- Adding new backend plugins requires updating this dispatcher; omission here prevents build integration.

### Study Notes
- Trace where each `QT_FEATURE_*` is defined (Qt configure/CMake feature files) to understand enablement paths.
- Compare this file with per-plugin `CMakeLists.txt` for required external libs and compile options.
- Track status of `QTBUG-112770` before assuming FreeBSD generic input plugin availability.

