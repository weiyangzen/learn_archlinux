# Research: sources/desktop/plasma-workspace/lookandfeel/CMakeLists.txt

Source group: `group-012671-be86163de7ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/lookandfeel/CMakeLists.txt`

### Purpose
Build/install wiring for Plasma Look-and-Feel assets and a reusable QML component module used by Breeze-themed login/session UI pieces.

### Important symbols / configuration
- `plasma_install_package(...)` (3 calls):
  - Installs `org.kde.breeze`, `org.kde.breezedark`, `org.kde.breezetwilight` as look-and-feel packages.
  - Maps package IDs to desktop metadata IDs and installs under `lookandfeel`.
- `ecm_add_qml_module(components URI "org.kde.breeze.components" NO_GENERATE_PLUGIN_SOURCE)`:
  - Defines QML module `org.kde.breeze.components`.
  - Plugin source generation is disabled, so plugin entry is handled manually.
- `ecm_target_qml_sources(...)`:
  - Registers QML sources (buttons, battery/clock, user/session screens, virtual keyboard variants, animations, wallpaper fader).
- `target_sources(components PRIVATE components/componentsplugin.cpp)`:
  - Explicit C++ plugin source for the module.
- `target_link_libraries(components PRIVATE Plasma::Plasma)`:
  - Hard dependency on Plasma library APIs.
- `ecm_finalize_qml_module(... DESTINATION ${KDE_INSTALL_QMLDIR})`:
  - Finalizes/install target into KDE’s QML install dir.
- `qt6_add_shaders(...)`:
  - Precompiles/batches/optimizes fragment shaders.
  - Shader resource prefix: `/qt/qml/org/kde/breeze/components/shaders/`.
  - Inputs: `UserDelegate.frag`, `WallpaperFader.frag`; outputs `.qsb` binaries.

### Dependencies
- KDE ECM CMake macros (`ecm_add_qml_module`, `ecm_target_qml_sources`, `ecm_finalize_qml_module`).
- Plasma packaging/install macro (`plasma_install_package`).
- Qt 6 shader pipeline (`qt6_add_shaders`).
- `Plasma::Plasma` target linkage.
- Runtime expects matching QML/shader resource paths.

### Integration role
- Connects theme package deployment with QML module build artifacts.
- Provides module URI and shader resources likely consumed by Plasma workspace/login UI.
- Central point where adding/removing component QML or shaders affects install and runtime availability.

### Risks
- URI/resource prefix drift can break runtime imports or shader lookup.
- Missing file updates in `ecm_target_qml_sources` / `qt6_add_shaders` can cause build success but runtime feature gaps.
- `NO_GENERATE_PLUGIN_SOURCE` increases reliance on correctness of `componentsplugin.cpp`.
- Wayland/X11 behavior split implied by `VirtualKeyboard_wayland.qml`; platform-specific regressions possible if not coordinated.

### Study notes
- Verify where `org.kde.breeze.components` is imported to trace runtime usage.
- Check `componentsplugin.cpp` for type registration and plugin metadata.
- Confirm `.qsb` outputs are referenced by QML/ShaderEffect with the same prefix path.
- Compare this file with other look-and-feel CMake modules for shared conventions and divergence.

