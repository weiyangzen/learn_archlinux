# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012203-5931c02bfceb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/spellchecking/index.docbook`

- **Purpose:** Portuguese (pt) DocBook help page for KDE/Plasma spell-checking settings in KControl/System Settings. It explains global Sonnet defaults, per-app override behavior, and user dictionary ignore-list operations.
- **Important symbols/configuration:** Declares DocBook 4.5 KDE variant DTD; uses entities like `&sonnet;`, `&kde;`, `&language;`, `&LMB;`. Core documented options are default language selection, automatic language detection, automatic spell-check while typing, uppercase-word handling, concatenated-word handling, and ignore-word list add/remove/reset/apply actions.
- **Dependencies:** Runtime spell-check ecosystem is external (Aspell/Hspell/Hunspell plus language dictionaries). Documentation rendering depends on KDE DocBook toolchain and shared entity catalogs (`kdedbx45.dtd` and KDE entities/macros).
- **Integration role:** This is localized end-user documentation, not executable logic. It maps UI labels and expected behavior for Plasma 5.3-era spell-check configuration and supports consistency across KDE apps using Sonnet.
- **Risks:** Contains likely wording/semantic inconsistencies in translation versus label intent. Example: “Ignorar todas as palavras maiúsculas” section says uppercase words “will be checked,” which conflicts with “ignore.” The “Ignorar palavras coladas” paragraph/tip pair also appears internally inconsistent about whether glued words are treated as errors. Outdated external links (`http`) and 2015-era release context may reduce current accuracy.
- **Study notes:** Treat this file as a localization/documentation artifact for behavior expectations and terminology, useful for UI text audits and translation QA, but not as authoritative source for current implementation semantics without checking Sonnet/KCM code and current docs.

