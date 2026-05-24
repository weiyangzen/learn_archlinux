# Research: sources/desktop/systemsettings/po/fr/systemsettings.po

Source group: `group-017577-d48135658520`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/fr/systemsettings.po`

**Purpose**
- French (`fr`) localization catalog for KDE System Settings / Info Center UI strings.
- Maps source `msgid` strings (from C++/QML/UI files) to French `msgstr` translations used at runtime.

**Important Symbols / Configuration**
- Header metadata defines localization behavior and provenance:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-29`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);` (French plural rule)
  - `X-Generator: Lokalize 25.12.1`
- Context-aware entries use `msgctxt` (example: translator identity placeholders, search-result context).
- Source references (`#: app/main.cpp:...`, `app/qml/...`) tie each translation to concrete UI call sites.
- Obsolete history is retained as `#~ msgid/msgstr` blocks (legacy/removed UI strings).

**Dependencies**
- Consumed by KDE i18n/gettext tooling and runtime translation loader.
- Depends on upstream template/string extraction from System Settings sources (`.cpp`, `.qml`, `.ui`).

**Integration Role**
- Provides localized labels, descriptions, prompts, action names, and warnings for:
  - App identity (`System Settings`, `Info Center`)
  - Navigation/actions (`Back`, `Show menu`, apply/reset flows)
  - UX messaging (unsaved changes prompts, no search results)
  - Runner description text (`systemsettingsrunner.cpp`)
- Directly affects French UX consistency across both desktop UI and KRunner integration text.

**Risks**
- Header dates show template newer than translation revision (`POT` April 2026 vs `PO` January 2026), so untranslated/new strings may exist elsewhere.
- Obsolete entries can confuse maintenance if mistaken as active; only non-`#~` entries are live.
- Accelerator markers (`&`) and punctuation/ellipsis style must stay consistent with KDE conventions to avoid UI shortcut conflicts.
- Pluralization correctness relies on keeping French rule unchanged unless framework expectations change.

**Study Notes**
- This file is data-only localization, not logic.
- Best maintenance checks: run msgfmt/l10n validation, scan for fuzzy/untranslated entries, verify UI accelerator collisions in French screens.
- Useful anchor points for behavior tracing: `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`, `runner/systemsettingsrunner.cpp`, and QML page references embedded in `#:` lines.

