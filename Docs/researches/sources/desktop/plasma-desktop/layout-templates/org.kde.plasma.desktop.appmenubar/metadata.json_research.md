# Research: sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.appmenubar/metadata.json

Source group: `group-011933-87a2cef96649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.appmenubar/metadata.json`

**Purpose**
- Declares a KDE Plasma **layout template package** (`KPackageStructure: Plasma/LayoutTemplate`) for an “Application Menu Bar” panel profile.
- Serves as plugin metadata and discovery manifest, not runtime logic.

**Important symbols / configuration**
- `KPlugin.Id`: `org.kde.plasma.desktop.appmenubar` (stable identity for the template).
- `KPlugin.Name` / `Description`: user-facing label and explanation (“Panel containing the global menu applet”), heavily localized.
- `KPlugin.EnabledByDefault: true`: template is eligible by default.
- `X-Plasma-ContainmentCategories: ["panel"]`: scoped to panel containment use cases.
- `X-Plasma-Shell: "plasmashell"`: targets Plasma Shell environment.
- `KPlugin.License: LGPLv2+`, `Website`, `Authors`: packaging/compliance/attribution metadata.

**Dependencies**
- KDE Plasma packaging/plugin infrastructure (`KPackage`, `KPlugin` metadata schema).
- `plasmashell` runtime (explicit shell target).
- A global menu applet presence is implied by description; actual widget wiring is expected in other files in this template directory.

**Integration role**
- Acts as the entry manifest Plasma uses to list, identify, and present this layout template in UI/config flows.
- Bridges localization and plugin identity to the actual template implementation files.

**Risks**
- Metadata/implementation drift: description promises a global menu panel, but this file alone cannot guarantee template contents still match.
- Localization maintenance burden: many translated keys increase risk of stale/inconsistent translations.
- `EnabledByDefault` may expose broken UX if companion template files or required applet are missing.

**Study notes**
- Next verification step is to inspect sibling template files (layout definition/script) to confirm:
  - which applets are instantiated,
  - panel geometry/placement defaults,
  - failure behavior when global menu support is unavailable.
- Treat this file as authoritative for discovery/identity, but not for behavior.

