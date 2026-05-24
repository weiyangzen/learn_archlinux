# Research: sources/input/xkeyboard-config/po/ru.po

Source group: `group-022838-71b2ecaad6fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/ru.po`

- **Purpose:** Russian localization catalog for `xkeyboard-config` keyboard model/layout/option names and descriptions shown in XKB-aware tools.
- **Important symbols/configuration:** Standard GNU gettext PO header with modern metadata (`Project-Id-Version: 2.44.99`, `POT-Creation-Date: 2025-05-27`, `PO-Revision-Date: 2025-06-04`, `Plural-Forms` for Russian). Entries map `msgid` values from `rules/base.xml` and `rules/base.extras.xml` to Russian `msgstr`. Contains active entries plus many obsolete `#~` historical strings.
- **Dependencies:** Depends on source string IDs from XKB rule XML files; consumed via gettext tooling in `xkeyboard-config` packaging/build and by downstream desktop/X11 configuration UIs.
- **Integration role:** Acts as a large, user-facing dictionary for keyboard hardware names, language/layout names, and option descriptions (layout switching, modifier behavior, compose key, LED behavior, keypad modes, etc.) in Russian locales.
- **Risks:** Very large surface area increases drift risk when upstream IDs change; mixed terminology quality (`dead keys` translated inconsistently, some untranslated brand/model text, occasional awkward wording/typos) can confuse users; obsolete entries can mislead maintainers if reused accidentally.
- **Study notes:** This file reflects current upstream breadth (base + extras) and is a good anchor for auditing localization completeness/consistency against latest XML rule identifiers.

## FILE: `sources/input/xkeyboard-config/po/rw.po`

- **Purpose:** Kinyarwanda localization catalog for `xkeyboard-config`, but clearly from an early project era.
- **Important symbols/configuration:** Header shows old snapshot (`Project-Id-Version: 0.5`, 2005 POT/PO dates). References point to `rules/base.xml.in.h` (legacy generated header workflow) rather than current XML paths. Many entries are marked `#, fuzzy`, many `msgstr` are empty, and several are partially translated or transliterated.
- **Dependencies:** Tied to historical source identifiers from legacy build extraction (`*.xml.in.h`); depends on gettext PO processing.
- **Integration role:** Intended to localize keyboard labels/options for Kinyarwanda users, but likely provides incomplete/low-confidence UI text coverage due to fuzzies and untranslated strings.
- **Risks:** Staleness and format-era mismatch with modern xkeyboard-config can cause poor coverage or fallback to English; fuzzy/empty translations reduce quality; terminology inconsistency suggests low maintainability without refresh against current POT.
- **Study notes:** Treat as legacy technical debt. If maintaining localization quality, prioritize re-syncing this PO with current templates and resolving fuzzy/empty entries before relying on it for end-user UI.

