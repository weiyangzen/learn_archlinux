# Research: sources/desktop/kwin/src/plugins/kpackage/CMakeLists.txt

Source group: `group-011336-aa5f04dfb217`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/kpackage/CMakeLists.txt`

### Purpose
Defines how KWin builds and installs multiple KPackage structure plugins with a shared helper function to avoid repeated CMake boilerplate.

### Important symbols / configuration
- `function(kwin_add_kpackage_structure dir file)`: local CMake helper.
- `kcoreaddons_add_plugin(kwin_${dir} SOURCES ${file} INSTALL_NAMESPACE kf6/packagestructure)`:
  - Creates plugin target `kwin_<dir>`.
  - Installs plugin under `kf6/packagestructure` namespace.
- `target_link_libraries(kwin_${dir} KF6::Package)`: ensures each plugin links against KF6 Package API.
- Instantiated plugin targets:
  - `kwin_aurorae` from `aurorae/aurorae.cpp`
  - `kwin_decoration` from `decoration/decoration.cpp`
  - `kwin_effect` from `effect/effect.cpp`
  - `kwin_scripts` from `scripts/scripts.cpp`
  - `kwin_windowswitcher` from `windowswitcher/windowswitcher.cpp`

### Dependencies
- Build-time macro/function from KDE CMake stack: `kcoreaddons_add_plugin`.
- Link dependency: `KF6::Package`.
- Source files in corresponding subdirectories must exist and compile.

### Integration role
Acts as the plugin registration/build entrypoint for KWin package-structure modules. It standardizes target naming and install namespace so runtime plugin discovery can locate all package-structure handlers consistently.

### Risks
- Namespace mismatch (`kf6/packagestructure`) would break runtime discovery.
- Renaming `dir` values changes target names (`kwin_<dir>`) and may affect packaging/scripts expecting current names.
- Missing/renamed source paths silently break build at configure/compile time.
- Shared helper centralizes behavior; a bad change affects all listed plugins.

### Study notes
- To understand runtime behavior, inspect each listed `.cpp` file for the actual `KPackage::PackageStructure` implementation details.
- Confirm where KWin or KF6 scans `kf6/packagestructure` to map installed plugins to feature areas (aurorae/effect/etc.).
- If adding a new package structure, follow the same pattern: new source dir + one `kwin_add_kpackage_structure(...)` line.

