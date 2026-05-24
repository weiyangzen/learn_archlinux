# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/keyboard/index.docbook

Source group: `group-012218-1b3ab0e8293e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/keyboard/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/keyboard/index.docbook)

**Purpose**
- Brazilian Portuguese DocBook manual page for KDE Plasma System Settings keyboard module (`kcontrol/keyboard`).
- Explains end-user behavior/configuration across three tabs: `Hardware`, `Layouts`, and `Advanced`.

**Important symbols/configuration**
- Doc metadata and localization:
  - `<!ENTITY % Brazilian-Portuguese "INCLUDE">`, `lang="&language;"` (localized language wiring).
  - `<date>05/12/2020</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
- Key documented options:
  - Hardware: keyboard model, NumLock startup state, key-hold behavior (`accent popup` / `do nothing` / `repeat`), repeat `Atraso` (delay) and `Taxa` (rate), test area.
  - Layouts: tray indicator (ISO code/flag), switching policy (`Application`, `Window`, `Global`, `Desktop`), primary/3rd-level/alternative shortcuts, add/remove/reorder layouts, language filtering, preview.
  - Additional layouts: describes X.org 4-layout limit and Plasma-managed extension up to 8 total (4 primary + 4 additional).
  - Advanced: XKB option tree via GUI and reference to freedesktop XKeyboardConfig page.

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd`.
- KDE doc entity set (author entities like `&Mike.McBride;`, UI entities like `&plasma;`, `&X11;`).
- Runtime behavior described depends on X11/X.org and XKB capabilities.

**Integration role**
- User-facing localized documentation bundled with Plasma Desktop translation tree (`po/pt_BR/docs`).
- Serves as help content aligned to keyboard KCM functionality and constraints (X.org handling vs Plasma-level handling).

**Risks / quality concerns**
- Potential translation/terminology issues:
  - “Indicador da layout” appears grammatically off in PT-BR (likely “do layout”).
  - Mixed terminology (`layout` gender/number agreement varies).
- Temporal drift risk:
  - Document targets Plasma 5.21 (2020); behavior/UI may differ in later Plasma versions.
- Technical caveat clarity:
  - Mentions unsupported hardware/server features and shortcut limitations; these are easy to become outdated if backend/input stack changes (e.g., non-X11 environments).

**Study notes**
- This file is documentation, not executable logic; treat as UX contract/reference for expected settings behavior.
- For source research, cross-check related KCM implementation and XKB/Xorg handling to verify whether documented limits/policies still match current code paths.


