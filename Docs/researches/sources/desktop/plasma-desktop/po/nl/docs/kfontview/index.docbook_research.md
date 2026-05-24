# Research: sources/desktop/plasma-desktop/po/nl/docs/kfontview/index.docbook

Source group: `group-012179-e2eae05f41fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/kfontview/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook user manual page for KDE `kfontview` (Font Viewer).
- Describes supported font formats, preview modes, Unicode inspection behavior, and install flow (personal vs system-wide).

**Important symbols / configuration**
- DocBook declaration: KDE variant DTD `dtd/kdedbx45.dtd` (DocBook XML 4.5-based).
- Entity toggles:
  - `%addindex` set to `IGNORE`
  - `%Dutch` set to `INCLUDE`
- Root metadata:
  - `<article id="kfontview" lang="&language;">`
  - `<date>2018-03-31</date>`, `<releaseinfo>Plasma 5.12</releaseinfo>`
- Heavy use of KDE DocBook entities/macros (`&kfontview;`, `&systemsettings;`, `&ark;`, `&TrueType;`, etc.).
- Embedded screenshot reference: `kfontview.png`.
- Internal help link: `help:/kcontrol/fontinst/index.html`.

**Dependencies**
- KDE documentation toolchain that resolves shared entities and KDE-specific DTD extensions.
- Localized assets (notably `kfontview.png`).
- Cross-doc linkage to System Settings font management help page.

**Integration role**
- Serves as localized end-user documentation shipped with Plasma desktop docs.
- Supports discovery/usage of `kfontview` from both standalone launch and System Settings integration.
- Complements font-management docs by positioning `kfontview` as detailed preview/install tool.

**Risks / maintenance concerns**
- Version staleness: release metadata still references Plasma 5.12.
- Contains commented `FIXME`/legacy section (Konqueror service path), indicating potential drift.
- Terminology/wording quality issues in Dutch text (minor typos/awkward phrasing) may reduce clarity.
- Behavior claims (install flow, restart requirements, UI labels) may diverge from current Plasma versions.

**Study notes**
- Compare with upstream English source to check translation sync and outdated feature text.
- Validate that linked help target and screenshot path still resolve in current doc build.
- If modernizing, prioritize: release info refresh, removal/resolution of stale commented blocks, and Dutch language cleanup.

