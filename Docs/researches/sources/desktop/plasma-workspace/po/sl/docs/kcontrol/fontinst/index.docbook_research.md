# Research: sources/desktop/plasma-workspace/po/sl/docs/kcontrol/fontinst/index.docbook

Source group: `group-013008-389ca20dde09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sl/docs/kcontrol/fontinst/index.docbook`

- **Purpose**: Slovenian DocBook user documentation for KDE Plasma Font Management (`fontinst`) control module; explains installing/removing fonts, grouping, enable/disable behavior, filtering, duplicate detection, preview, and “Get New Fonts”.
- **Important symbols/configuration**:
- `<!DOCTYPE ... kdedbx45.dtd>` and language entities (`% Slovenian "INCLUDE"`) define localization/doc build behavior.
- `<article id="fontinst" lang="&language;">` anchors this help page in KDE docs.
- Section IDs structure navigable help topics: `kcm_fontinst`, `font-groups`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`.
- Metadata ties doc to release context: `<date>09.04.2021</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
- Uses KDE doc entities/macros like `&RMB;`, `&npr;`, `&kfontview;`, and UI tags (`<guibutton>`, `<guilabel>`, `<ulink>`).
- **Dependencies**:
- KDE DocBook toolchain and KDE-specific DTD/entity set (`kdedbx45.dtd`, common entity definitions).
- Runtime concepts referenced from platform stack: FontConfig, kfontviewer help target (`help:/kfontviewer/index.html`), “Get Hot New Stuff” online font flow.
- Image asset dependency: `edit-delete.png`.
- **Integration role**:
- Lives under `po/sl/...`, so it is part of localized documentation shipped with Plasma Workspace.
- Provides user-facing behavior contract for the font installer KCM (groups, admin requirement for system fonts, duplicate cleanup semantics, preview options).
- Connects KCM actions to related KDE components (kfontviewer) and FontConfig behavior.
- **Risks / maintenance concerns**:
- **Staleness risk**: text is explicitly for Plasma 5.20; UI labels/flows may drift in later Plasma versions.
- **Localization consistency risk**: translated labels must match actual UI strings; mismatches hurt discoverability.
- **Entity/link fragility**: unresolved entities (`&npr;` etc.) or broken `help:/...` links can break rendering/navigation.
- **Behavioral ambiguity risk**: duplicate-font explanation depends on filesystem case behavior and FontConfig resolution details.
- **Study notes**:
- Treat this as product-behavior documentation for the Font KCM, not implementation.
- Cross-check with source of `kcm_fontinst` and current UI string catalogs when validating regressions.
- If auditing docs, verify each section ID still maps to reachable help anchors and current actions in the module.

