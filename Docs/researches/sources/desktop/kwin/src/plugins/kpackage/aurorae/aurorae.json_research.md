# Research: sources/desktop/kwin/src/plugins/kpackage/aurorae/aurorae.json

Source group: `group-011337-9257bcae981f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/kpackage/aurorae/aurorae.cpp`

### Purpose
Defines a `KPackage::PackageStructure` plugin (`AuroraePackage`) for KWin Aurorae window-decoration themes. It declares what files a theme package may/ must contain and how paths are resolved.

### Important symbols / configuration
- `class AuroraePackage : public KPackage::PackageStructure`
- `initPackage(KPackage::Package *package)`:
  - `setContentsPrefixPaths(QStringList())`: no extra content prefix lookup paths.
  - `setDefaultPackageRoot("aurorae/themes/")`: default theme root.
  - Required asset:
    - `"decoration"` -> `decoration.svgz` (`setRequired(..., true)`).
  - Optional button/state assets:
    - `close.svgz`, `minimize.svgz`, `maximize.svgz`, `restore.svgz`, `alldesktops.svgz`, `keepabove.svgz`, `keepbelow.svgz`, `shade.svgz`, `help.svgz`.
  - `"configrc"` default entry initially points to `configrc`.
  - Default MIME type restricted to compressed SVG: `image/svg+xml-compressed`.
- `pathChanged(KPackage::Package *package)`:
  - If package path exists, rewrites `"configrc"` to `<pluginId>rc` using metadata plugin ID.
- `K_PLUGIN_CLASS_WITH_JSON(AuroraePackage, "aurorae.json")`:
  - Registers plugin class with JSON metadata.

### Dependencies
- Qt (`QString`, `QStringList`, QObject macro machinery).
- KDE Frameworks KPackage (`KPackage::PackageStructure`, `KPackage::Package`).
- Build-time MOC include: `#include "aurorae.moc"`.

### Integration role
This is the package-structure adapter KWin uses to interpret Aurorae theme packages. Other KWin/theme-loading components can query canonical keys (`"decoration"`, `"close"`, etc.) rather than hardcoding file paths.

### Risks / edge cases
- Only compressed SVG MIME type is defaulted; uncompressed SVG themes may not match expected type handling.
- `"decoration"` is mandatory; missing file makes theme invalid.
- `pathChanged()` depends on metadata `pluginId()`: malformed/empty IDs can produce unexpected rc filename (`"rc"`).

### Study notes
- Compare with other KPackage structures in KWin to see shared conventions for button asset naming.
- Track consumers of key `"configrc"` to confirm how `<pluginId>rc` is resolved at runtime.

---

## `sources/desktop/kwin/src/plugins/kpackage/aurorae/aurorae.json`

### Purpose
Minimal plugin metadata binding the package-structure identifier to KWin’s Aurorae package structure.

### Important symbols / configuration
- `"KPackageStructure": "KWin/Aurorae"`

### Dependencies
- Consumed by KDE plugin loader via `K_PLUGIN_CLASS_WITH_JSON(...)` in `aurorae.cpp`.

### Integration role
Provides the structure ID used for discovery/registration so KPackage/KWin can select this structure implementation for Aurorae themes.

### Risks / edge cases
- If the structure string changes or mismatches expected IDs elsewhere, plugin discovery/association can fail.

### Study notes
- Verify where `"KWin/Aurorae"` is referenced in KWin theme-loading code and packaging metadata to confirm end-to-end mapping.

