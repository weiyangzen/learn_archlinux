# Research: sources/desktop/kwin/src/plugins/kpackage/effect/effect.json

Source group: `group-011339-808a43fcc384`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/kpackage/effect/effect.cpp`

**Purpose**
- Implements a `KPackage::PackageStructure` plugin that defines how KWin effect packages are laid out and validated.
- Establishes default directories/files and dynamically chooses required main script entry based on package metadata API type.

**Important Symbols / Configuration**
- `EffectPackageStructure : public KPackage::PackageStructure`
  - `initPackage(KPackage::Package *package)`:
    - Sets root: `kwin/effects/`
    - Directory defs:
      - `"code"` -> `code` (MIME: `text/plain`)
      - `"ui"` -> `ui` (MIME: `text/plain`)
    - File defs:
      - `"config"` -> `config/main.xml` (MIME: `text/xml`)
      - `"configui"` -> `ui/config.ui` (MIME: `text/xml`)
  - `pathChanged(KPackage::Package *package)`:
    - Exits if metadata invalid.
    - Reads metadata key `X-Plasma-API`.
    - If `"javascript"`: requires `"mainscript"` at `code/main.js`.
    - If `"declarativescript"`: requires `"mainscript"` at `ui/main.qml`.
- `K_PLUGIN_CLASS_WITH_JSON(EffectPackageStructure, "effect.json")`
  - Registers plugin class with JSON metadata file.
- `#include "effect.moc"`
  - Required for Qt meta-object compilation due to `Q_OBJECT`.

**Dependencies**
- KDE Frameworks KPackage (`KPackage::PackageStructure`, `KPackage::Package`, metadata APIs).
- Qt Core types (`QStringLiteral`, `QStringList`, `QLatin1StringView`), Qt MOC.
- KDE plugin macro infrastructure (`K_PLUGIN_CLASS_WITH_JSON`).

**Integration Role**
- Serves as the package-structure resolver for KWin effect packages.
- Likely loaded by KPackage plugin discovery; determines what files KWin expects in effect bundles and what is mandatory per scripting backend.

**Risks / Edge Cases**
- MIME types for `"code"`/`"ui"` are `text/plain`; may be permissive and not enforce JS/QML specificity.
- Only two `X-Plasma-API` values are handled; unknown/absent values leave no required `"mainscript"` definition.
- Reliance on metadata validity and exact string matching can cause silent non-activation if metadata is malformed.

**Study Notes**
- Track where `X-Plasma-API` is produced in effect package metadata (`metadata.json`/desktop metadata path).
- Compare with other KPackage structures in KWin to see consistency of required entries.
- Verify runtime behavior when API is unknown: whether higher layers reject package or fail later.

---

### FILE: `sources/desktop/kwin/src/plugins/kpackage/effect/effect.json`

**Purpose**
- Minimal plugin metadata linking this package structure plugin to logical type `"KWin/Effect"`.

**Important Symbols / Configuration**
- JSON key:
  - `"KPackageStructure": "KWin/Effect"`

**Dependencies**
- Consumed by KDE plugin/KPackage registration path via `K_PLUGIN_CLASS_WITH_JSON(..., "effect.json")`.

**Integration Role**
- Declares the package structure identifier used for resolving KWin effect package handling.

**Risks / Edge Cases**
- If identifier mismatches callers’ expected type string, plugin won’t be selected.
- Sparse metadata implies most behavior is in C++ class; debugging resolution issues may require inspecting plugin discovery logs.

**Study Notes**
- Cross-check where `"KWin/Effect"` is referenced in KWin/KPackage consumers.
- Compare with other `effect.json`-style files to confirm naming conventions and discovery expectations.

