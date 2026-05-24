# Research: sources/desktop/systemsettings/po/is/systemsettings.po

Source group: `group-017593-7a7972fb49e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/po/is/systemsettings.po`

**Purpose**
- Icelandic (`Language: is`) localization catalog for KDE System Settings / Info Center UI.
- Maps source `msgid` strings to Icelandic `msgstr` for C++/QML surfaces and KRunner plugin text.

**Important symbols / configuration**
- PO header metadata defines catalog behavior and provenance:
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-02-25`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 23.08.5`
- Translation mechanics used:
  - `msgctxt` for disambiguation (e.g., translator identity, button semantics).
  - Positional placeholders like `%1` and token `:q:` that must be preserved exactly.
  - Multiline strings and action labels (including ellipsis `…`) that should stay format-consistent.
- Includes active entries plus many obsolete historical entries marked `#~` (some with `#, fuzzy`).

**Dependencies**
- GNU gettext PO tooling semantics (`msgid/msgstr`, plural handling).
- KDE i18n extraction/runtime (`kde-format` comments, source refs like `app/main.cpp`, QML files, runner).
- Upstream source string stability: any source text change invalidates matched translation.

**Integration role**
- Runtime localization layer for System Settings modules, navigation, prompts, and runner descriptions.
- Connects to multiple components (`app/*`, `app/qml/*`, `runner/*`) via extracted source references, enabling Icelandic UI coherence across app + launcher search integration.

**Risks**
- Header date gap (`POT` newer than `PO revision`) suggests potential untranslated/new strings.
- Placeholder corruption risk (`%1`, `:q:`) can break runtime formatting.
- Obsolete/fuzzy legacy blocks can cause maintenance noise if not pruned/reviewed.
- Terminology drift across modules (e.g., “Settings”, “Module”, “View”) may reduce UX consistency.

**Study notes**
- QA pass should prioritize:
  - placeholder integrity,
  - plural correctness under Icelandic rules,
  - context-sensitive strings (`msgctxt`) and action labels.
- Compare against latest POT to identify missing/unfinished entries before release.
- Historical `#~` section is useful for terminology history but should not be treated as active coverage.

