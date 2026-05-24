# Research: sources/desktop/plasma-workspace/po/it/docs/kcontrol/fonts/index.docbook

Source group: `group-012864-bad5c9527f26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/it/docs/kcontrol/fonts/index.docbook`

### Purpose
Italian DocBook user documentation for KDE/Plasma Fonts KCM (`kcontrol/fonts`), explaining how users configure font families, styles, sizes, anti-aliasing, and DPI behavior in the desktop settings UI.

### Important symbols and configuration
- Document metadata:
  - `article id="fonts"` and `lang="&language;"`
  - `date` = `9/4/2021`, `releaseinfo` = `Plasma 5.20`
  - translation credits in `<othercredit role="translator">`
- Core UI groups documented:
  - `Generale`, `Larghezza fissa`, `Piccolo`, `Barra degli strumenti`, `Menu`, `Titolo della finestra`, `Barra delle applicazioni`, `Desktop`
- Key controls described:
  - Per-group `Scegli...`
  - `Sistema tutti i caratteri...` (batch adjust family/style/size)
  - `Mostra solo caratteri a spaziatura fissa`
  - Anti-aliasing section (`fonts-aa`): enablement, exclusion range, subpixel rendering, hinting, forced DPI
  - DPI section (`fonts-dpi`): `Forza DPI per i caratteri`, with `xdpyinfo | grep resolution` guidance
- Media references:
  - `main.png`
  - `adjust-all.png`

### Dependencies
- DocBook KDE DTD: `dtd/kdedbx45.dtd`
- KDE entity set (`&kde;`, author entities, `&Qt;`, `&language;`)
- External links: Wikipedia pages for subpixel rendering, hinting, DPI
- Runtime concepts depend on X11 tooling (`xdpyinfo`) and Qt/KDE font rendering stack.

### Integration role
- Part of localized (`po/it`) end-user documentation shipped with Plasma workspace docs.
- Maps UI labels and behavior to Italian text; must stay aligned with actual KCM options and wording.
- Supports help systems and offline/packaged documentation workflows using DocBook sources.

### Risks
- Staleness risk: references to Plasma `5.20` and X11-centric DPI commands may be outdated for newer Plasma/Wayland workflows.
- Translation drift risk if UI labels in code changed after this document update.
- Minor quality issues in text (spacing/typo style) can reduce clarity in localized help.
- External Wikipedia links are informative but non-authoritative for platform-specific behavior.

### Study notes
- Treat this as user-facing contract text: verify current KCM option names before reusing in tooling/tests.
- If auditing localization quality, compare this file against the source-language DocBook and current KCM UI strings.
- For platform behavior research, cross-check anti-aliasing/DPI semantics with current Plasma + Qt docs, especially Wayland differences.

