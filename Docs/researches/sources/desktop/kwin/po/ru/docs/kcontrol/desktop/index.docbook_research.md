# Research: sources/desktop/kwin/po/ru/docs/kcontrol/desktop/index.docbook

Source group: `group-011132-ae1000f82fa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/desktop/index.docbook`

### Purpose
Russian DocBook documentation page for KDE/Plasma virtual desktop settings in System Settings (`Рабочие столы`). It explains user-facing operations (rename/add/remove desktops, row layout) and behavior toggles (cycling, switch animation, OSD, desktop layout preview, mouse-wheel switching).

### Important symbols / configuration
- DocBook root and KDE DTD:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
- Language/entity controls:
  - `%Russian "INCLUDE"` and `lang="&language;"`
  - `%addindex "IGNORE"` (index generation toggle at entity level)
- Metadata:
  - `<date>9 апреля 2021 г.</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- UI labels documented (Russian localized strings), including:
  - `Переименовать`, `Добавить`, `Новый рабочий стол`
  - `С переходом по циклу`
  - `Анимация при переключении` with options:
    - `Прокрутка`
    - `Анимация куба рабочих столов`
    - `Плавная смена рабочих столов`
  - `Показывать экранное уведомление при переключении`
  - `Схематический обзор всех рабочих столов`
  - Context path: `Настроить рабочий стол…` → `Действия мыши`
  - Shortcuts shown: `Alt+D`, `Alt+S`

### Dependencies
- KDE DocBook toolchain and shared entity definitions (`&kde;`, author/mail entities).
- Localization pipeline for `po/ru` docs.
- Semantically coupled to Plasma virtual desktop and KWin effects/settings UI (names/options must match shipped UI text).

### Integration role
Acts as localized end-user documentation for the virtual desktop control module under KControl/System Settings. It bridges UI behavior and discoverability for desktop switching mechanics and related visual effects.

### Risks
- Version drift: content targets Plasma 5.20; option names/paths may differ in newer Plasma releases.
- Localization mismatch risk if UI strings or effect names change but docs are not updated.
- Shortcut/path ambiguity: documented navigation and key combos may be environment- or version-dependent.

### Study notes
- This file is documentation-only (no executable logic), but it encodes expected UX behavior and option taxonomy.
- Good anchor for auditing RU translation consistency against current Plasma desktop settings module.
- If researching behavior changes, compare this page against newer upstream docs and current KWin desktop-switch effects availability.

