# Research: sources/desktop/plasma-desktop/po/id/docs/kcontrol/mouse/index.docbook

Source group: `group-012095-1e5aa67afe54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/id/docs/kcontrol/mouse/index.docbook`

- **Purpose**
  - Indonesian (`id`) DocBook help page for KDE Plasma’s Mouse KCM (`System Settings` input-device module).
  - Describes user-facing configuration across three tabs: `Umum` (General), `Tingkat lanjut` (Advanced), and `Navigasi Keyboard`.

- **Important symbols / configuration**
  - XML/DocBook scaffold:
    - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
    - Entities: `% addindex "IGNORE"`, `% Indonesian "INCLUDE"`, `lang="&language;"`
  - Document metadata:
    - `article id="mouse"`, title `Mouse`
    - Date `18-05-2018`, release `Plasma 5.13`
    - Translator credit present (`wantoyek@gmail.com`)
  - Key section IDs used for navigation/linking:
    - `kcm_mouse`, `mouse-general`, `mouse-advanced`, `keyboard-navigation`
  - Cross-doc link:
    - `help:/kcontrol/workspaceoptions/index.html` for single/double-click behavior location in Plasma 5.13.
  - KDE entity references embedded in content:
    - `&systemsettings;`, `&plasma;`, `&LMB;`, `&MMB;`, `&RMB;`, `&eg;`

- **Dependencies**
  - KDE DocBook toolchain and KDE DTD variant (`kdedbx45.dtd`).
  - Shared entity definitions for language and KDE symbols/macros.
  - KDE Help Center routing for `help:/...` links.

- **Integration role**
  - Serves as localized end-user documentation for the Mouse control module in Plasma Desktop.
  - Likely packaged into KDE docs/help and surfaced contextually from System Settings.

- **Risks / maintenance concerns**
  - Version-stamped to **Plasma 5.13**; settings location/behavior may drift in newer Plasma releases.
  - Inline `FIXME` comment flags historical inconsistency around reverse scroll behavior (Qt apps/libinput note), suggesting potentially stale or unresolved guidance context.
  - Translation quality/style inconsistencies may reduce clarity (terminology and grammar vary).
  - Entity/link dependency breakage risk if upstream docs/entities are renamed or removed.

- **Study notes**
  - This file is documentation-only (no runtime logic), but IDs and links are integration-critical for help navigation.
  - Good candidate for diffing against newer upstream English docs to detect behavioral drift and localization lag.

