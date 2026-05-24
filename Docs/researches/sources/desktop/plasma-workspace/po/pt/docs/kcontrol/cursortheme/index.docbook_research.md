# Research: sources/desktop/plasma-workspace/po/pt/docs/kcontrol/cursortheme/index.docbook

Source group: `group-012945-91b56983777e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/pt/docs/kcontrol/cursortheme/index.docbook`

**Purpose**
- Portuguese (`pt`) DocBook page for the KDE/Plasma System Settings module **Cursor Theme** (`cursortheme`).
- Documents user-facing actions: selecting installed cursor themes, previewing, installing/removing extra themes, downloading via **Get New Themes**, and choosing cursor size/resolution-dependent behavior.

**Important symbols / configuration**
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based DTD binding.
- Internal entities:
  - `% Portuguese "INCLUDE"`: language-switch include flag (comment says language changed here).
  - `% addindex "IGNORE"`: indexing behavior toggle.
- `<article id="cursortheme" lang="&language;">`: page identity and language via entity expansion.
- Metadata:
  - `<date>2016-09-21</date>`
  - `<releaseinfo>Plasma 5.8</releaseinfo>`
- UI labels embedded in text:
  - `<guibutton>Obter Temas Novos</guibutton>`
  - `<guilabel>Obter Coisas Novas</guilabel>`
  - `<guilabel>dependente da resolução</guilabel>`

**Dependencies**
- KDE documentation toolchain that resolves shared entities/macros (`&systemsettings;`, author entities like `&Mike.McBride;`) and DTD.
- Plasma/`kcontrol` cursor theme module behavior and UI strings as the referenced functional target.

**Integration role**
- Part of localized KDE docs tree under `po/pt/docs/kcontrol/...`; provides end-user help content aligned to the cursor theme KCM.
- Bridges functional UI features to Portuguese-language guidance, including network-based theme acquisition workflow.

**Risks / maintenance concerns**
- **Staleness risk:** metadata tied to Plasma 5.8 (2016); UI/workflow may have changed in newer Plasma versions.
- **String drift risk:** literal UI labels in docs can diverge from current translated UI text.
- **Entity resolution fragility:** build/render depends on external entity definitions and KDE DocBook setup.

**Study notes**
- Good reference for how KDE localized DocBook files structure metadata, translator credit, and UI markup.
- If auditing docs quality, compare this file against current cursor KCM UI and Get Hot New Stuff wording for regression in documentation accuracy.

