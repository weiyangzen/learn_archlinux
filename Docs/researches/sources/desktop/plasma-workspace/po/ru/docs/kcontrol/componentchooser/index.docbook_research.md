# Research: sources/desktop/plasma-workspace/po/ru/docs/kcontrol/componentchooser/index.docbook

Source group: `group-012979-d658a5ef369a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/componentchooser/index.docbook`

### Purpose
Russian DocBook user documentation for KDE System Settings module “Default Applications” (`default-components`). It explains what component chooser does and how users select default apps for common tasks.

### Important symbols / configuration
- DocBook root: `<article id="default-components" lang="&language;">`
- DTD/config:
  - `kdedbx45.dtd` (KDE DocBook variant)
  - Entity toggles: `% Russian "INCLUDE"` and `% addindex "IGNORE"`
- Metadata:
  - Title: “Приложения по умолчанию”
  - Release tag: `Plasma 5.24`
  - Date in doc: `12 января 2012 г.`
- UI terms/components documented:
  - Browser, File Manager, Mail Client, Terminal Emulator, Map, Dialer
  - “Другое...” opens app-selection dialog (“Выбор приложения”)

### Dependencies
- KDE documentation toolchain supporting KDE DocBook 4.5 variant and entity resolution.
- Shared localization/doc entity definitions (for `&language;`, `&systemsettings;`, `&kde;`, author entities like `&Burkhard.Lueck;`).

### Integration role
- Part of `plasma-workspace` localized docs (`po/ru/docs/...`), specifically for KCM/component chooser help.
- Provides RU help content surfaced in KDE help/documentation UI for System Settings default-app behavior.

### Risks
- Potential staleness mismatch: body date (2012) vs releaseinfo (`Plasma 5.24`) may confuse maintenance chronology.
- Terminology drift risk if actual UI labels/options changed in newer Plasma releases.
- Localization consistency risk if shared entities or translated UI labels diverge from runtime strings.

### Study notes
- This file is descriptive documentation only; no runtime logic.
- Good anchor for mapping user-facing KCM concepts to configurable default handlers in KDE.
- If auditing accuracy, compare listed component types and dialog labels with current Plasma UI and KCM implementation.

