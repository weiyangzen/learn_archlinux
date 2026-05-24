# Research: sources/desktop/kwin/src/plugins/desktopchangeosd/package/metadata.json

Source group: `group-011295-8921b9d7e7d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/desktopchangeosd/package/metadata.json`

**Purpose**
- Declares package metadata for a KWin script plugin named `desktopchangeosd`.
- Describes the plugin as an on-screen display (OSD) shown when desktop/virtual desktop changes.

**Important symbols / configuration**
- `KPackageStructure: "KWin/Script"`: marks this as a KWin script package type.
- `KPlugin.Id: "desktopchangeosd"`: stable plugin identifier used for discovery/enabling.
- `X-Plasma-API: "declarativescript"`: indicates the script API/runtime expected by Plasma/KWin.
- `KPlugin.Name`, `Description`: user-facing metadata with extensive i18n variants.
- `KPlugin.Icon: "preferences-system-windows-script-test"`: icon key for UI presentation.
- `KPlugin.License: "GPL"` and `Authors`: legal/attribution metadata.

**Dependencies**
- Depends on KDE plugin infrastructure interpreting `KPackageStructure`, `KPlugin`, and `X-Plasma-API`.
- Relies on translation-capable metadata consumption (many localized `Name[...]`/`Description[...]` entries).

**Integration role**
- Acts as manifest/registration point so KWin/Plasma can list, identify, and load the desktop-change OSD script package.
- Supplies metadata for plugin management UIs (name, description, icon, author, license).

**Risks**
- ID/API mismatch risk: incorrect `Id`, `KPackageStructure`, or `X-Plasma-API` would prevent proper loading.
- Localization maintenance risk: many per-locale entries increase chance of drift/inconsistency.
- Icon key may be outdated/missing in some environments, reducing UI quality but not core functionality.

**Study notes**
- This file is declarative only; behavior is implemented elsewhere (script sources not included in this work item).
- For deeper analysis, pair with package contents (entry script and any QML/JS) to confirm runtime hooks and OSD trigger path.

