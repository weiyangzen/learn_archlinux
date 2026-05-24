# Research: sources/desktop/sddm/components/CMakeLists.txt

Source group: `group-017512-4e7db466349d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/sddm/components/CMakeLists.txt`

### Purpose
Defines how SDDM QML component assets are prepared and installed, with special handling for `2.0/LayoutBox.qml` via CMake-time configuration.

### Important symbols / configuration
- `configure_file("2.0/LayoutBox.qml" "2.0/LayoutBox.qml")`
  - Copies (and potentially substitutes variables in) `LayoutBox.qml` into the build tree under `CMAKE_CURRENT_BINARY_DIR/2.0/`.
- `QML_INSTALL_DIR`
  - Install-root variable used to place files under `${QML_INSTALL_DIR}/SddmComponents`.
- Install rules:
  - Install `2.0/` from source, but **exclude** `LayoutBox.qml`.
  - Install `common/` from source.
  - Install generated `2.0/` from build dir (which includes configured `LayoutBox.qml`).

### Dependencies
- CMake built-ins: `configure_file`, `install`.
- Directory layout assumptions:
  - Source dirs `2.0/` and `common/` must exist.
  - Build dir output path `${CMAKE_CURRENT_BINARY_DIR}/2.0/`.
- External packaging/install context depends on a correctly defined `QML_INSTALL_DIR`.

### Integration role
Acts as a packaging bridge between source QML assets and runtime install layout for SDDM components. It ensures most QML files are shipped verbatim from source, while `LayoutBox.qml` is shipped from the configured build artifact to avoid duplicate/conflicting installation.

### Risks
- If `QML_INSTALL_DIR` is unset/incorrect, install target path breaks.
- Exclusion/install ordering relies on current rules; future edits could accidentally install both source and configured `LayoutBox.qml`.
- `configure_file` behavior (copy vs substitution) may introduce unexpected changes if template variables are present.

### Study notes
- Verify whether `LayoutBox.qml` contains `@VAR@` substitutions; if not, this is effectively a controlled copy override.
- Confirm downstream packaging expects `SddmComponents/2.0` and `SddmComponents/common` exactly.
- Check adjacent CMake files for where `QML_INSTALL_DIR` is defined and validated.

