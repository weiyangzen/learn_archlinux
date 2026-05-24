# Research: sources/desktop/kwin/po/ca/docs/kcontrol/desktop/index.docbook

Source group: `group-010965-8de710adea99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ca/docs/kcontrol/desktop/index.docbook`

### Purpose
Catalan DocBook help page for KDE Plasma “Virtual Desktops” settings (`article id="desktop"`). It explains user-facing configuration in System Settings: creating/removing/renaming desktops, layout rows, switching behavior, and visual feedback options.

### Important symbols / configuration
- Doc type + DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`, `dtd/kdedbx45.dtd`.
- Entity toggles:
  - `%addindex "IGNORE"` (index generation control).
  - `%Catalan "INCLUDE"` (language include switch comment indicates this is the language pivot).
- Metadata:
  - `<date>9 d'abril de 2021</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
- Main documented options (UI labels in Catalan):
  - `La navegació dona la volta` (wrap-around desktop navigation).
  - `En canviar, mostra l'animació` with effects (`Diapositives`, `Animació de cub...`, `Esvaïment...`) and optional config tool button.
  - `En canviar, mostra a la pantalla` (OSD preview).
  - `Mostra els indicadors de la disposició dels escriptoris` (layout indicator preview).
- Cross-page behavior note:
  - Mouse wheel switching on desktop/pager.
  - Refers users to `Accions del ratolí` under `Arranjament de l'escriptori`, with shortcuts `Alt+D`, `Alt+S`.

### Dependencies
- KDE DocBook toolchain and KDE shared entities (`&kde;`, author/translator entities, key symbols like `&Alt;`).
- Runtime semantic dependency on Plasma/KWin settings pages and pager widget terminology.
- Translation pipeline context: file is under `po/ca`, so content tracks localized docs rather than source implementation logic.

### Integration role
Acts as localized end-user documentation linked to the desktop/virtual desktop KCM flow. It maps UI controls to expected behavior and connects this page to related settings (mouse actions), supporting help navigation and discoverability in Catalan locale.

### Risks
- Version drift: text targets Plasma 5.20; options/effect names may differ in newer Plasma/KWin releases.
- Terminology drift between docs and live UI strings can confuse users/localizers.
- Shortcut references (`Alt+D`, `Alt+S`) may become invalid if defaults change.
- Animation options may depend on installed effects/compositor capabilities; docs present them as generally available.

### Study notes
- Verify against current Plasma version docs/UI before using as authoritative behavior spec.
- Compare with upstream/source-language doc to detect stale localization or missing option changes.
- Treat this file as UX/help contract, not implementation truth; confirm with current KCM/QML and effect availability when researching behavior bugs.

