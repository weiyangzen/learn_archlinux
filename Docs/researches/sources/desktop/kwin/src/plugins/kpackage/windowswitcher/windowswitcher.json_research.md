# Research: sources/desktop/kwin/src/plugins/kpackage/windowswitcher/windowswitcher.json

Source group: `group-011341-5e1ef40dee46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/kpackage/windowswitcher/windowswitcher.cpp`

### Purpose
Defines a KPackage package structure plugin (`SwitcherPackage`) for KWin window switcher (tabbox) packages, including expected directories/files and required entrypoint script.

### Important symbols / configuration
- `class SwitcherPackage : public KPackage::PackageStructure`
- `initPackage(KPackage::Package *package)` configures package layout:
  - Default root: `kwin/tabbox/`
  - Directory defs:
    - `config` → `config` (MIME: `text/xml`)
    - `ui` → `ui`
    - `code` → `code`
  - File def:
    - `mainscript` → `ui/main.qml` (required)
  - Extra MIME assignment:
    - `setMimeTypes("windowswitcher", {"text/plain"})`
- Plugin export macro:
  - `K_PLUGIN_CLASS_WITH_JSON(SwitcherPackage, "windowswitcher.json")`

### Dependencies
- KDE Frameworks `KPackage` (`KPackage::PackageStructure`, `KPackage::Package`)
- Qt macros/types (`Q_OBJECT`, `QStringLiteral`, `QStringList`)
- KDE plugin metadata linkage via JSON.

### Integration role
This is the runtime schema/contract KWin uses to load a window switcher package: it tells the package system where UI/config/code live and which main QML file must exist.

### Risks / edge cases
- If `ui/main.qml` is missing, package load should fail (required file).
- MIME setup is strict for `config` (`text/xml`), so non-XML config payloads may be rejected.
- `setMimeTypes("windowswitcher", ...)` references a key not visibly defined in this file; if not defined elsewhere by framework behavior, this could be inert or misleading.

### Study notes
- Useful entry point for understanding KWin tabbox package discovery/validation.
- To trace behavior further, inspect where `KWin/WindowSwitcher` package structure is requested and how KPackage enforces MIME/required file rules.

---

## FILE: `sources/desktop/kwin/src/plugins/kpackage/windowswitcher/windowswitcher.json`

### Purpose
Provides plugin metadata mapping this package structure to the logical identifier KWin requests.

### Important symbols / configuration
- JSON key/value:
  - `"KPackageStructure": "KWin/WindowSwitcher"`

### Dependencies
- Consumed by KDE plugin system alongside `K_PLUGIN_CLASS_WITH_JSON(...)` in the C++ file.

### Integration role
Binds the compiled plugin class to the `KWin/WindowSwitcher` package structure name, enabling lookup/instantiation by that identifier.

### Risks / edge cases
- Identifier mismatch between callers and this string would break package-structure resolution.
- Minimal metadata means behavior is almost entirely in C++; JSON correctness is still critical for registration.

### Study notes
- Cross-check this identifier against KWin code paths that request a package structure by name.
- Keep this file in sync with any renamed package structure IDs during refactors.

