# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/CMakeLists.txt

Source group: `group-014623-e8ebffa52d45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for Wayland shell integration plugins in Qt’s Wayland platform plugin tree. It conditionally includes plugin subdirectories based on enabled Qt feature flags.

### Important Symbols / Configuration
- `QT_FEATURE_wayland_client_fullscreen_shell_v1` → enables `add_subdirectory(fullscreen-shell-v1)`
- `QT_FEATURE_wayland_client_wl_shell` → enables `add_subdirectory(wl-shell)`
- `QT_FEATURE_wayland_client_xdg_shell` → enables `add_subdirectory(xdg-shell)`

These are build-time feature gates likely set by Qt’s configure system and propagated into CMake cache/feature headers.

### Dependencies
- CMake build system primitives (`if(...)`, `add_subdirectory(...)`)
- Existence of corresponding subdirectories and their own `CMakeLists.txt`
- Qt feature-detection/configuration pipeline that defines `QT_FEATURE_*` variables

### Integration Role
Acts as a plugin composition point for the Wayland client shell backends:
- Legacy/alternate protocols (`wl-shell`, `fullscreen-shell-v1`)
- Modern standard protocol (`xdg-shell`)

This file determines which shell integration implementations are compiled into the Qt build, affecting runtime protocol support on Wayland compositors.

### Risks
- Misconfigured feature flags can silently skip required shell plugins.
- Building only deprecated protocols (e.g., `wl-shell`) may reduce compatibility with modern compositors expecting `xdg-shell`.
- Missing/renamed subdirectories would fail configure/generate step when a feature is enabled.

### Study Notes
- Trace where `QT_FEATURE_wayland_client_*` values are defined (Qt configure/feature files) to understand default enablement.
- Review each subdirectory’s CMake to map produced plugin targets and install paths.
- For compatibility analysis, compare compositor protocol support expectations against enabled shell integrations.

