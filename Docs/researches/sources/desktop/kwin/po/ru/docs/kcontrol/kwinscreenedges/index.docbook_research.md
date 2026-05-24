# Research: sources/desktop/kwin/po/ru/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011135-0cd36de56220`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/kwinscreenedges/index.docbook`

**Purpose**
- Russian DocBook help page for KDE Plasma System Settings module “Screen Edges” (`kwinscreenedges`).
- Explains how users assign actions/effects to screen edges/corners and tune edge-trigger behavior.

**Important symbols / configuration**
- Doc type and localization setup:
  - `<!DOCTYPE article ... kdedbx45.dtd>` (KDE DocBook variant).
  - Entities: `% Russian "INCLUDE"` and `lang="&language;"` indicate localized build path.
- Document metadata:
  - `<article id="kwinscreenedges">`, title “Края экрана”, date `9 апреля 2021 г.`, release `Plasma 5.20`.
- Functional UI terms captured in text:
  - Edge state color semantics (blue = assigned action, gray = none).
  - Delay settings:
    - `Задержка перед реакцией...` (initial trigger delay).
    - `Задержка перед повторной реакцией` (retrigger delay).
  - Window tiling/snap behavior options tied to top/left/right edges.
  - Desktop switching behavior when cursor crosses screen boundary.
- Cross-module link:
  - `<ulink url="help:/kcontrol/kwineffects/index.html">` to KWin Effects config.

**Dependencies**
- KDE help/documentation toolchain that resolves:
  - Shared entities (`&language;`, author entities like `&Mike.McBride;`).
  - `help:/` internal documentation URLs.
  - KDE DocBook DTD `kdedbx45.dtd`.
- Runtime feature availability depends on enabled KWin effects (as documented).

**Integration role**
- Serves as localized end-user documentation for the KWin Screen Edges KCM.
- Bridges user-facing behavior with effect enablement in the separate “Effects” module.
- Part of `po/ru` tree, so it contributes to Russian help output rather than core logic.

**Risks / maintenance concerns**
- Version drift risk: text references `Plasma 5.20`; behavior/options may differ in newer Plasma.
- Terminology consistency risk across RU translations (effect names and labels must match UI strings).
- Broken-doc risk if `help:/kcontrol/kwineffects/index.html` target path changes.
- Entity/DTD coupling risk: unresolved entities break doc generation.

**Study notes**
- Verify current KCM labels against this translation to detect stale wording.
- Check whether “Все окна” mapping still corresponds to desktop-switch behavior in current KWin.
- Track this file together with corresponding source-language doc to spot untranslated upstream changes.

