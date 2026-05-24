# Research: sources/desktop/plasma-desktop/containments/desktop/package/contents/config/config.qml

Source group: `group-011771-9b8920a3b034`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/package/contents/config/config.qml`

### Purpose
Defines the configuration dialog category model for this containment/package, and conditionally exposes pages only when the plasmoid is Folder View.

### Important Symbols / Configuration
- `ConfigModel { id: configModel }`: root model for config pages.
- `property bool isFolder`: `Plasmoid.pluginName === "org.kde.plasma.folder"`.
- Three `ConfigCategory` entries, each gated by `visible: configModel.isFolder`:
  - `Location` → `ConfigLocation.qml`
  - `Icons` → `ConfigIcons.qml`
  - `Filter` → `ConfigFilter.qml`
- Uses `i18nc(...)` for translatable page titles and freedesktop icon names.

### Dependencies
- QML imports:
  - `QtQuick`
  - `org.kde.plasma.plasmoid` (for `Plasmoid.pluginName`)
  - `org.kde.plasma.configuration` (`ConfigModel`, `ConfigCategory`)
- Runtime dependency on sibling config page QML files referenced by `source`.

### Integration Role
Acts as the entry-point model for the settings UI; it decides whether folder-specific pages appear at all based on plugin identity.

### Risks
- Hardcoded plugin ID string: if plugin naming changes, pages disappear.
- Referenced QML source files must exist and remain compatible.
- No fallback categories shown when `isFolder == false` (intentional but easy to misread as “empty config”).

### Study Notes
- This file is purely UI-configuration wiring; no persistence logic here.
- Effective behavior is tightly coupled to `main.xml` keys actually consumed by `ConfigLocation/Icons/Filter.qml` and backend code.

---

## FILE: `sources/desktop/plasma-desktop/containments/desktop/package/contents/config/main.xml`

### Purpose
Declares persistent configuration schema (`kcfg`) for desktop containment / Folder View behavior: location, icon layout/sorting, filtering, previews, and containment-specific state.

### Important Symbols / Configuration
- Root:
  - `<kcfgfile name=""/>` and group `<group name="General">`.
- Compact icon settings:
  - `icon` (default `folder-symbolic`)
  - `useCustomIcon` (bool)
- Containment state/internal:
  - `ItemsGeometries` (hidden string, encoded geometry data)
  - `ToolBoxButtonState`, `ToolBoxButtonX/Y`
  - `FirstStartup` (hidden, default `true`)
  - `positions` (hidden `StringList`)
- Location/label:
  - `url` default `desktop:/`
  - `labelMode` enum-like int (0..3)
  - `labelText`
- Arrangement/sorting/interaction:
  - `arrangement`, `alignment`, `locked`
  - `sortMode`, `sortDesc`, `sortDirsFirst`
  - `toolTips`, `selectionMarkers`, `renameInline`
- Preview/display:
  - `popups`, `previews`, `previewPlugins`
  - `viewMode`, `iconSize`, `labelWidth`, `textLines`, `textColor`
- Filtering:
  - `filterPattern` (default `*`)
  - `filterMode` (0 show all / 1 include match / 2 exclude match)
  - `filterMimeTypes` (default `all/all`)
  - `showHiddenFiles`, `useTypeAhead`

### Dependencies
- KDE KConfig XT schema (`http://www.kde.org/standards/kcfg/1.0`).
- Consumed by generated config accessors and by QML/C++ code in containment and Folder View components.
- Semantics reference KIO thumbnailing (`KIO::PreviewJob::defaultPlugins`) via `previewPlugins` behavior.

### Integration Role
This is the authoritative config contract between:
1. Config UI pages (`config.qml` + page QML),
2. Runtime Folder View/containment logic,
3. Serialized user settings storage.

### Risks
- Many enum-like `Int` settings encode behavior by numeric convention; changes require strict migration/back-compat handling.
- Hidden/internal fields (`ItemsGeometries`, `positions`, toolbox coords) can become stale/corrupt and affect layout UX.
- `textColor` default `"white"` may be theme-contrast sensitive when used on varied wallpapers.
- Filter defaults (`*`, `all/all`) and preview toggles can have performance impact on large directories.

### Study Notes
- Useful split: “containment-only” keys (`locked`, `textColor`, toolbox state) vs widget/full-representation keys (`viewMode` note in label).
- For refactors, map each key to read/write sites in QML/C++ before changing defaults or enum values.
- Hidden entries signal migration-sensitive state; treat as compatibility-critical even if not user-visible.

