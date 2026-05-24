# Research: sources/desktop/plasma-workspace/po/id/docs/kcontrol/fontinst/index.docbook

Source group: `group-012844-67a30879c729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/id/docs/kcontrol/fontinst/index.docbook`

**Purpose**
- Indonesian DocBook help page for KDE Plasma Font Management (`fontinst`) in System Settings.
- Explains user-facing workflows: install/uninstall, grouping, enable/disable, filtering, duplicate scan, preview, and getting new fonts.

**Important symbols / configuration**
- Doc type and KDE DTD binding: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`.
- Language toggle pattern via entities:
  - `% Indonesian "INCLUDE"` (comment says language is switched here).
  - `<article ... lang="&language;">` relies on entity resolution from KDE doc toolchain.
- Stable IDs used for cross-reference/navigation: `fontinst`, `kcm_fontinst`, `font-groups`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`.
- KDE entity references and UI tokens: `&Craig.Drummond;`, `&RMB;`, `&kfontview;`, `<guibutton>`, `<guilabel>`, `help:/kfontviewer/index.html`.

**Dependencies**
- KDE documentation build pipeline (DocBook + KDE entity catalogs).
- Plasma font KCM behavior and labels must stay aligned with this text.
- External/system components mentioned by behavior: FontConfig, admin privilege flow for system fonts, “Get Hot New Stuff” path for downloading fonts.

**Integration role**
- Acts as localized end-user documentation shipped with `plasma-workspace` Indonesian docs.
- Supports KCM discoverability by documenting actions available in group list, font list context menu, and tool menu.
- Cross-links to font viewer help (`help:/kfontviewer/index.html`), tying KCM docs to adjacent tooling.

**Risks / maintenance concerns**
- Version staleness risk: content is dated `31-03-2018`, release `Plasma 5.12`; UI/actions may have drifted in newer Plasma.
- Terminology consistency issues in translation (e.g., mixed “fungsikan/nonfungsikan”, “displai”, “uninstall” forms) can reduce clarity.
- Label drift risk if actual UI strings changed (buttons/menu items must match localized interface).
- Help-link fragility if internal help path or app IDs changed.
- Duplicate-font explanation depends on FontConfig behavior assumptions; needs revalidation if backend handling changed.

**Study notes**
- Functional structure is clear and task-oriented:
  - Group model (`All`, `Personal`, `System`, `Unclassified`) + drag/drop semantics.
  - Privilege boundary: system-wide installs/removals require admin rights.
  - Filter dimensions include family/style/foundry/fontconfig match/file metadata/writing system.
  - Duplicate scan rationale is concrete (`times.ttf` vs `times.TTF` case variant example).
- Good candidate for modernization pass: terminology cleanup + verification against current Plasma KCM UI.

