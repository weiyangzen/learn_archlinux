# Research: sources/desktop/plasma-workspace/po/it/docs/kcontrol/fontinst/index.docbook

Source group: `group-012863-2de5c9e8ce4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/it/docs/kcontrol/fontinst/index.docbook`

**Purpose**
- Italian DocBook user documentation for KDE/Plasma Font Management (`fontinst`) in System Settings.
- Describes end-user workflows: install/uninstall fonts, grouping, enable/disable, filtering, duplicate detection, previewing, and “Get New Fonts”.

**Important symbols / configuration**
- Doc metadata and localization:
- `<!DOCTYPE ... kdedbx45.dtd>` (KDE DocBook variant)
- Entities: `%Italian "INCLUDE"` and `lang="&language;"`
- `<article id="fontinst">`, `<date>09/04/2021</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- Major section IDs used for structure/cross-reference:
- `kcm_fontinst`, `font-groups`, `font-hiding`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`
- UI labels and flows documented:
- Built-in groups: “Tutti i caratteri”, “Caratteri personali”, “Caratteri di sistema”, “Non classificati”
- Actions: install from file, delete, context-menu enable/disable/print/open in viewer/reload, duplicate finder, preview mode changes

**Dependencies**
- KDE DocBook toolchain and DTD (`dtd/kdedbx45.dtd`)
- KDE help integration link: `help:/kfontviewer/index.html`
- External runtime concepts referenced in docs: `FontConfig`, `kfontview`, admin privileges for system font operations
- Image asset reference: `edit-delete.png`

**Integration role**
- This is a localized documentation source in `po/it/docs`, feeding KDE help/manual output for Italian users.
- Complements the font KCM UI by mapping controls and behaviors to user-facing guidance.

**Risks / quality flags**
- Likely localization/markup issue in context-menu link text: `...<guilabel>Apri nel visore di caratteri</guilabel>t...` (extra trailing `t`).
- Documentation may drift from actual UI behavior across Plasma versions (doc says Plasma 5.20; translator note mentions 5.12 revision history).
- Admin-privilege and duplicate-removal behaviors are described; if backend behavior changes, this page can become misleading.

**Study notes**
- Section IDs are a useful anchor map for tracing related C++/QML KCM features.
- The duplicate-font explanation gives practical insight into FontConfig-visible vs file-level duplication behavior.
- “Get New Fonts” path indicates downloaded fonts land in personal scope first, then can be promoted to system scope with elevated privileges.

