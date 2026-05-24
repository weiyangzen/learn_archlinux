# Research: sources/desktop/plasma-desktop/toolboxes/plasma-toolbox-paneltoolbox.desktop

Source group: `group-012401-eaf18eff723e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/toolboxes/CMakeLists.txt`

- **Purpose**: Installs the panel toolbox plugin package into Plasma’s package/plugin tree during build/install.
- **Important symbol/config**:  
  - `plasma_install_package(paneltoolbox org.kde.paneltoolbox packages package)`
  - This maps source dir `paneltoolbox` to plugin/package id `org.kde.paneltoolbox` with install type metadata (`packages package`).
- **Dependencies**: Relies on KDE/Plasma CMake macros providing `plasma_install_package` (not defined in this file).
- **Integration role**: Build-system entrypoint that makes the panel toolbox discoverable at runtime under the plugin id used by Plasma.
- **Risks**:
  - Package id mismatch with desktop metadata (e.g., `X-KDE-PluginInfo-Name`) can break discovery/loading.
  - Directory naming/layout drift (`paneltoolbox`) can produce install-time success but runtime missing assets.
- **Study notes**:
  - Verify where `plasma_install_package` is imported in parent CMake.
  - Cross-check installed path and runtime lookup for `org.kde.paneltoolbox`.

### `sources/desktop/plasma-desktop/toolboxes/plasma-toolbox-paneltoolbox.desktop`

- **Purpose**: Declares a Plasma toolbox service plugin (“Panel toolbox”) with localization, identity, and loader metadata.
- **Important symbols/configuration**:
  - `Type=Service`
  - `X-KDE-ServiceTypes=Plasma/ToolBox` (service interface contract)
  - `X-KDE-Library=plasma_toolbox_paneltoolbox` (runtime library to load)
  - `X-KDE-PluginInfo-Name=org.kde.paneltoolbox` (plugin id; should align with install id)
  - `X-KDE-PluginInfo-EnabledByDefault=true`
  - Extensive `Name[...]` / `Comment[...]` translations.
- **Dependencies**:
  - KDE plugin/service loader honoring `X-KDE-*` keys.
  - Binary/library `plasma_toolbox_paneltoolbox` must exist and be ABI-compatible.
  - Translation infrastructure consumes localized entry keys.
- **Integration role**: Runtime registration artifact that lets Plasma enumerate and load the default panel toolbox implementation.
- **Risks**:
  - `X-KDE-Library` mismatch or missing library causes load failure.
  - Plugin id divergence from CMake install id (`org.kde.paneltoolbox`) causes discovery inconsistencies.
  - Version is static (`0.1`), potentially low signal for compatibility/debugging.
- **Study notes**:
  - Confirm where `plasma_toolbox_paneltoolbox` is built and exported.
  - Trace service discovery path for `Plasma/ToolBox` to validate load order/default selection.
  - For future edits, keep plugin id and service type stable to avoid regression.

