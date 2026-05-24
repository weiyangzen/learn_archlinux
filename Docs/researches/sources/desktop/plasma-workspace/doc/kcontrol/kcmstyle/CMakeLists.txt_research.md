# Research: sources/desktop/plasma-workspace/doc/kcontrol/kcmstyle/CMakeLists.txt

Source group: `group-012531-f10a08067f60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/kcmstyle/CMakeLists.txt`

### Purpose
Installs the KCM Style handbook documentation as part of the Plasma Workspace docs build/install pipeline.

### Important symbols/configuration
- `kdoctools_create_handbook(index.docbook ...)`
  - Declares `index.docbook` as the handbook source.
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`
  - Installs into the English doc bundle directory.
- `SUBDIR kcontrol/kcmstyle`
  - Publishes under the `kcontrol/kcmstyle` help path.

### Dependencies
- KDE CMake docs tooling (`kdoctools` macros).
- `KDE_INSTALL_DOCBUNDLEDIR` CMake install variable.
- Companion source file: `index.docbook`.

### Integration role
Connects the doc source to KDE’s help system packaging so runtime help lookup (via KDE help URLs) can find this module’s handbook.

### Risks
- Hardcoded `/en` destination implies translation docs must be handled elsewhere; misconfiguration can cause missing localized help.
- If `index.docbook` path/name changes, install silently breaks unless build catches it.

### Study notes
- Minimal file, but high leverage: this single macro is the “registration point” for this handbook in build/install.

---

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/kcmstyle/index.docbook`

### Purpose
User-facing handbook for the **Application Style** KCM (`kcmstyle`), explaining widget style selection and related toolbar/icon/GTK integration options.

### Important symbols/configuration
- Doc metadata:
  - `<article id="kcmstyle" ...>`
  - `<date>2021-04-09</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Cross-module link:
  - `help:/kcontrol/colors/index.html` (directs color config to Colors module).
- UI concepts documented:
  - Application style grid previews.
  - `Configure Style...` overlay for style-specific tuning.
  - `Configure Icons and Toolbars` pane options.
  - `Configure GNOME/GTK Application Style...` and “Get New …” workflow.
- Option semantics captured in variable list:
  - Show icons on buttons/in menus.
  - Main/secondary toolbar label modes (`None`, `Text only`, `Beside icons`, `Below icon`).

### Dependencies
- KDE DocBook DTD/entity system (`kdedbx45.dtd`, KDE entities like `&plasma;`, `&kde;`).
- KDE Help Center URL resolution (`help:/...`).
- UI strings/features from KCM Style and related configuration panes.

### Integration role
Acts as canonical help content surfaced from System Settings for KCM Style; complements implementation by documenting behavior, defaults, and where adjacent settings live (Colors, GTK style).

### Risks
- Potential doc drift: release tag is Plasma 5.20 (dated 2021-04-09), so newer UI/labels/feature availability may differ.
- Wording like “If implemented...” indicates backend/style-plugin capability variance, which can confuse users if not mapped to current plugins.
- Hard references to button labels must stay synchronized with actual UI text for search/help usability.

### Study notes
- This file is behavior-heavy documentation, useful for deriving expected UX and legacy option scope.
- Good source for identifying user-visible contracts and cross-module boundaries (Style vs Colors vs GTK interop).

