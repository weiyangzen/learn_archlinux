# Research: sources/desktop/kwin/src/plugins/kpackage/scripts/scripts.json

Source group: `group-011340-afdc2b7a3a4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/kpackage/scripts/scripts.cpp`

**Purpose**
Defines a KPackage package-structure plugin (`ScriptsPackage`) for KWin scripts, including directory layout and how the runtime entrypoint is chosen from package metadata.

**Important symbols / configuration**
- `class ScriptsPackage : public KPackage::PackageStructure`
  - Overrides:
    - `initPackage(KPackage::Package *package)`
    - `pathChanged(KPackage::Package *package)`
- `initPackage()`:
  - `setDefaultPackageRoot("kwin/scripts/")`
  - Directory definitions:
    - `"config"` → `config` (MIME: `text/xml`)
    - `"ui"` → `ui`
    - `"code"` → `code`
  - Also sets MIME for key `"scripts"` to `text/plain` (not defined as a directory/file in this snippet).
- `pathChanged()`:
  - Guards on `package->metadata().isValid()`.
  - Reads metadata key `X-Plasma-API`.
  - If `javascript`: defines required file `"mainscript"` at `code/main.js`.
  - If `declarativescript`: defines required file `"mainscript"` at `ui/main.qml`.
- Plugin export:
  - `K_PLUGIN_CLASS_WITH_JSON(ScriptsPackage, "scripts.json")`
  - `#include "scripts.moc"` for Qt meta-object generation.

**Dependencies**
- KDE Frameworks `KPackage` (`PackageStructure`, `Package`, metadata access).
- Qt (`QObject`, `QStringLiteral`, `QStringList`).
- KDE plugin macro infrastructure (`K_PLUGIN_CLASS_WITH_JSON`).

**Integration role**
Acts as the contract between KWin script packages and KPackage resolution logic:
- Enforces expected package root and subdirectories.
- Dynamically binds the required main entry file based on package metadata API type.

**Risks / edge cases**
- Only two API values are handled (`javascript`, `declarativescript`); other values leave no required `mainscript` definition.
- `setMimeTypes("scripts", ...)` appears to target a key not declared in this file; could be benign/legacy, but worth verifying against consumer expectations.
- Strong coupling to metadata correctness (`X-Plasma-API` must be present and exact).

**Study notes**
- Track where `KWin/Script` package structures are consumed to confirm fallback/error behavior when `mainscript` is missing.
- Verify whether `"scripts"` MIME assignment is intentional or stale.

---

## `sources/desktop/kwin/src/plugins/kpackage/scripts/scripts.json`

**Purpose**
Minimal plugin metadata mapping this plugin to a package-structure identifier.

**Important symbols / configuration**
- `"KPackageStructure": "KWin/Script"`

**Dependencies**
- Consumed by `K_PLUGIN_CLASS_WITH_JSON(...)` in `scripts.cpp` during plugin registration/loading.

**Integration role**
Provides the identifier used by KPackage/KWin to locate and instantiate this package structure plugin.

**Risks / edge cases**
- Mis-typed structure name would break discovery/association.
- No additional metadata here; behavior relies almost entirely on C++ implementation.

**Study notes**
- Useful anchor when tracing how KWin requests package structures by name (`KWin/Script`).

