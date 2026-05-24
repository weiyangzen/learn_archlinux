# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/baloo/index.docbook

Source group: `group-012236-099202be7682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/plasma-desktop/po/ru/docs/kcontrol/baloo/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/docs/kcontrol/baloo/index.docbook)

**Purpose**
Russian DocBook help article for KDE System Settings “File Search” (Baloo), explaining end-user indexing behavior and per-folder controls.

**Important symbols / configuration exposed**
- Metadata: `article id="baloo"`, release `Plasma 5.20`, date `06 апреля 2021 г.`
- Enable/disable core search service: `Включить службу поиска файлов`
- Content indexing toggle: `Также индексировать содержимое файлов`
- Hidden items toggle: `Индексировать скрытые файлы и папки` (with note that dot-prefixed names are hidden)
- Per-folder policy UI: `Параметры для отдельных папок` with `Индексировать` / `Не индексировать`
- Folder configuration action: `Настроить параметры папки…` -> index or exclude via folder chooser
- Default scope described as `$HOME`; external media indexing disabled by default unless exclusion removed

**Dependencies**
- KDE DocBook stack: `kdedbx45.dtd`, entities (`&systemsettings;`, `&krunner;`, `&dolphin;`, `&kfind;`, `&plasma;`)
- Baloo runtime concept and KDE apps consuming its index
- External reference link: `https://community.kde.org/Baloo/Configuration`

**Integration role**
- Serves as localized (ru) end-user documentation for the Baloo KCM (`kcontrol/baloo`) in Plasma Desktop docs.
- Bridges UI controls to expected search behavior across Dolphin, KRunner, and other KDE apps.

**Risks**
- Version drift: content targets Plasma 5.20 (2021); behavior/UI may differ in newer Plasma.
- Translation drift vs upstream source can mislead on defaults (especially external media and exclusion semantics).
- External wiki link may change or become stale.

**Study notes**
- Compare against current upstream English DocBook for Baloo KCM to detect changed defaults/labels.
- Validate exact exclusion/indexing precedence rules (especially for removable mounts outside `$HOME`) against current Baloo config docs.
- If maintaining localization QA, prioritize terminology consistency for “index”, “exclude”, and hidden-file behavior.

