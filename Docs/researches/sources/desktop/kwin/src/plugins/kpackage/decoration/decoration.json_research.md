# Research: sources/desktop/kwin/src/plugins/kpackage/decoration/decoration.json

Source group: `group-011338-5c818c6c44f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/kpackage/decoration/decoration.cpp`

### Purpose
Defines a KPackage package-structure plugin (`DecorationPackage`) for KWin decorations, describing expected package layout, required files, and MIME expectations.

### Important symbols / configuration
- `class DecorationPackage : public KPackage::PackageStructure`
  - Extends KPackage metadata/validation behavior.
- `initPackage(KPackage::Package *package) override`
  - `setDefaultPackageRoot("kwin/decorations/")`
  - Directory keys:
    - `"config"` -> `config` (MIME: `text/xml`)
    - `"ui"` -> `ui`
    - `"code"` -> `code`
  - File key:
    - `"mainscript"` -> `code/main.qml` (required)
  - `setMimeTypes("decoration", {"text/plain"})` (declares MIME types for key `"decoration"` in package metadata context).
- `K_PLUGIN_CLASS_WITH_JSON(DecorationPackage, "decoration.json")`
  - Registers this class as a Qt/KPlugin using JSON metadata.

### Dependencies
- Qt meta-object system: `Q_OBJECT`, generated `decoration.moc`.
- KDE Frameworks KPackage API:
  - `KPackage::PackageStructure`
  - `KPackage::Package`
- Plugin metadata file `decoration.json`.

### Integration role
Acts as the schema/contract for KWin decoration packages so discovery/loading can validate directory structure and require a QML entrypoint (`code/main.qml`).

### Risks / edge cases
- Hardcoded paths/keys mean package authors must match exact names.
- Required `mainscript` makes non-QML or differently structured decorations invalid for this structure.
- MIME declarations appear minimal; if consumers rely on stricter type checks, mismatches could surface at runtime.

### Study notes
- Compare with other KWin KPackage structures to see conventions for keys like `"mainscript"` and MIME key usage.
- Confirm how key `"decoration"` MIME is consumed downstream, since no explicit file/dir definition for `"decoration"` appears here.

---

## `sources/desktop/kwin/src/plugins/kpackage/decoration/decoration.json`

### Purpose
Provides plugin metadata linking this plugin to a KPackage structure identifier.

### Important symbols / configuration
- `"KPackageStructure": "KWin/Decoration"`
  - Canonical structure ID used by consumers to request this package structure.

### Dependencies
- Consumed by `K_PLUGIN_CLASS_WITH_JSON(...)` in `decoration.cpp`.
- Requires KDE plugin metadata loading infrastructure.

### Integration role
Binds runtime plugin registration to the logical structure name (`KWin/Decoration`) used by KWin/KPackage code paths.

### Risks / edge cases
- Identifier mismatch with caller expectations would break plugin lookup/activation.
- Minimal metadata means any additional compatibility metadata must come from elsewhere.

### Study notes
- Track where `"KWin/Decoration"` is requested in KWin to map full package loading flow.
- Validate naming consistency against installed plugin metadata in runtime environment.

