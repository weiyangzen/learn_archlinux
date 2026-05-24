# Research: sources/desktop/plasma-workspace/po/nl/docs/kcontrol/fontinst/index.docbook

Source group: `group-012921-2f9e687e11ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/nl/docs/kcontrol/fontinst/index.docbook`

**Purpose**
- Dutch DocBook help article for KDE Plasma’s Font Management KCM (`fontinst`), explaining install/remove/group/filter/preview/duplicate handling for fonts in System Settings.

**Important Symbols / Configuration**
- DocBook setup: `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` (KDE DocBook variant).
- Language/entity controls:
  - `% addindex "IGNORE"`
  - `% Dutch "INCLUDE"` (comment says language switch point)
  - `lang="&language;"` on `<article>`.
- Metadata:
  - `<article id="fontinst">`
  - `<date>2021-04-09</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`.
- Key section anchors used for navigation/help linking:
  - `kcm_fontinst`, `font-groups`, `font-hiding`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`.
- UI/resource references:
  - Icon image `edit-delete.png`
  - Help link `help:/kfontviewer/index.html`
  - Mentions external viewer `&kfontview;`.

**Dependencies**
- KDE documentation toolchain (entity expansion + KDE DocBook DTD).
- Runtime concepts tied to Plasma font KCM behavior and labels.
- Font stack dependency mention: `FontConfig`.
- “Get New Fonts” workflow implies KDE’s online content integration.

**Integration Role**
- Lives under `po/nl/docs/...`: localized end-user documentation bundled with Plasma workspace docs.
- Serves as user-facing guidance aligned with the font KCM UI actions and permissions model (personal vs system fonts).

**Risks**
- Version drift: text is pinned to Plasma 5.20; UI/behavior may differ in newer Plasma.
- Localization drift: translated button/menu labels must match actual Dutch UI strings, or help becomes confusing.
- Minor terminology inconsistency (`Systeem lettertypen` vs `Systeemlettertypen`) may reduce clarity.
- Hardcoded example assumptions (duplicate detection behavior, paths) may not fully match all systems.

**Study Notes**
- Validate parity against the source-language doc for missing/extra semantics.
- Verify all `id` anchors and `help:/...` targets still resolve in current doc/help builds.
- Cross-check Dutch labels against current KCM translations to keep docs and UI synchronized.

