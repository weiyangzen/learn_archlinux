# Research: sources/desktop/plasma-workspace/po/ca/docs/kcontrol/colors/index.docbook

Source group: `group-012727-15950866fb08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/ca/docs/kcontrol/colors/index.docbook`

**Purpose**
- Catalan DocBook user documentation for KDE Plasma’s Colors KCM (`kcontrol/colors`).
- Explains how users manage color schemes, accent colors, scheme editing, color sets/rules, window-manager colors, and disabled/inactive state effects.

**Important symbols / configuration**
- `<!DOCTYPE ... kdedbx45.dtd>`: KDE DocBook 4.5-based DTD binding.
- Entity toggles:
  - `% Catalan "INCLUDE"` selects language-specific entity set.
  - `% addindex "IGNORE"` disables extra index injection.
- Root metadata:
  - `<article id="colors" lang="&language;">`
  - `<date>29 de gener de 2023</date>`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
- Structural anchors used for cross-reference and sectioning:
  - `sect2 id="color-scheme"`, `sect3 id="color-options"`, `sect3 id="color-colors"`, `sect3 id="color-effects"`.
- Key UI labels documented (Catalan strings) include controls like `Edita l'esquema`, `Elimina l'esquema`, accent-color source options, tint intensity, contrast/effect modes.

**Dependencies**
- KDE DocBook toolchain and DTD (`dtd/kdedbx45.dtd`).
- KDE entity catalogs/macros (e.g., `&plasma;`, `&kde;`, `&etc;`, translator/author entities).
- Cross-linking relies on internal IDs (`linkend="color-effects"`).

**Integration role**
- Part of `po/ca/docs`, so it serves as localized end-user help content for Plasma Workspace docs.
- Couples UI behavior descriptions to Plasma 5.27-era Colors module semantics (including accent tinting and inactive-window effects).
- Supports consistency between KCM UI and Help Center/manual output for Catalan-speaking users.

**Risks**
- Version drift: text may become inaccurate if KCM options/labels/behavior changed after Plasma 5.27.
- Localization fidelity risk: nuanced terms (“current” vs “active” scheme) can be misread if terminology diverges from UI translations.
- Entity/DTD fragility: broken entity definitions or ID/link mismatches can fail doc builds or cross-references.

**Study notes**
- The doc clearly distinguishes:
  - “current scheme” (state restored on Cancel) vs
  - “active scheme” (state applied on Apply).
- Color model is organized by **sets** (`Visualitza`, `Finestra`, `Botó`, `Selecció`, `Consell`, `Complementari`) and shared **rules** (normal/alternate background, link/visited/active/neutral/positive/negative text, focus/hover decoration).
- Inactive/disabled rendering is treated as composable effects across **intensity**, **color**, and **contrast**, each with multiple algorithms (e.g., shading, darken/lighten, desaturate/fade/tint).

