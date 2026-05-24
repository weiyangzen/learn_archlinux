# Research: sources/desktop/kwin/po/pt_BR/docs/kcontrol/desktop/index.docbook

Source group: `group-011119-82c8e91167d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pt_BR/docs/kcontrol/desktop/index.docbook`

### Purpose
Brazilian Portuguese (`pt_BR`) DocBook user documentation for KDE/Plasma virtual desktop configuration, focused on UI behavior in System Settings (add/remove/rename desktops, layout rows, switching behavior, effects).

### Important symbols / configuration
- Doc metadata:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` (KDE DocBook 4.5 variant)
  - Entity toggle: `<!ENTITY % Brazilian-Portuguese "INCLUDE">`
  - `<article id="desktop" lang="&language;">`
  - `<date>09/04/2021</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- Referenced UI options (`<guilabel>`):
  - `Navegação circular`
  - `Mostrar animação ao alternar` with choices `Deslizar`, `Animação do cubo da área de trabalho`, `Esmaecer`
  - `Mostrar visualização na tela ao alternar`
  - `Mostrar os indicadores de layout do ambiente`
- User actions/buttons:
  - `Renomear`, `Adicionar`, remove via trash icon
  - Pager behavior and mouse-wheel switching
  - Shortcut path reference to Desktop Settings (`Alt+D`, `Alt+S`)

### Dependencies
- KDE DocBook toolchain and DTD: `kdedbx45.dtd`
- Shared KDE XML entities (`&kde;`, author/mail entities like `&Mike.McBride;`)
- UI string alignment with Plasma/KWin settings modules and Pager component text

### Integration role
Localization-layer documentation artifact under `kwin/po/pt_BR/docs/...`; it provides translated end-user help tied to virtual desktop configuration UX, likely packaged with KDE help/docs for Brazilian Portuguese users.

### Risks / maintenance concerns
- Version staleness: explicitly tied to Plasma 5.20 (2021), may diverge from current UI/options.
- Terminology drift risk (`área de trabalho` vs `ambiente`) can reduce clarity if UI uses different current wording.
- Hardcoded navigation path/shortcuts may become invalid across Plasma releases.
- Animation option names can change with effect/plugin availability.

### Study notes
- Treat as translation + product-behavior snapshot, not current-source truth for runtime logic.
- For behavior validation, cross-check against current KWin/Plasma settings schemas and live UI labels.
- Useful for mapping historical UX vocabulary in pt_BR and for localization consistency audits.

