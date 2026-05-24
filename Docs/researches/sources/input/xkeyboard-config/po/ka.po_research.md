# Research: sources/input/xkeyboard-config/po/ka.po

Source group: `group-022830-d7c7ba796c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/ka.po`

**Purpose**
- Georgian (`ka`) gettext catalog for `xkeyboard-config`, localizing keyboard model names, layout names, language labels, and XKB option descriptions sourced from `rules/base.xml` and `rules/base.extras.xml`.
- Provides UI-facing strings for tools that display XKB layouts/options in Georgian.

**Important symbols/configuration**
- Standard PO header fields are present and meaningful for maintenance: `Project-Id-Version: 2.45.99`, `POT-Creation-Date: 2025-09-20`, `PO-Revision-Date: 2026-01-29`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-Generator: Poedit 3.8`.
- `msgid` values map to upstream English identifiers; `msgstr` contains Georgian translations.
- `#:` references point to source XML positions, enabling traceability during updates.
- Obsolete entries are retained with `#~` at the end, indicating historical strings no longer active upstream.

**Dependencies**
- Depends on upstream rule definitions in `rules/base.xml` and `rules/base.extras.xml` (as indicated by `#:` references).
- Depends on gettext PO processing in the build/release pipeline (compile/merge/update of translation catalogs).

**Integration role**
- Acts as locale data consumed when layout/model/option names are rendered in localized keyboard settings and related XKB-aware UI layers.
- Complements functional XKB definitions; it does not change keyboard behavior, only labels/descriptions.

**Risks**
- Translation quality inconsistencies are visible and could mislead users, especially for technical options and proper names (examples include apparent mistranslations or awkward phrasing like brand/model terms translated semantically instead of kept literal).
- Some entries appear inconsistent across similar strings (terminology, punctuation, capitalization), which can reduce UI coherence.
- Large catalog size increases drift risk when upstream adds/renames options; obsolete `#~` growth can hide needed cleanup.
- Typos/format issues in some strings may affect trust/readability for end users.

**Study notes**
- Treat this file as high-churn localization data tied to upstream XKB rule evolution.
- Prioritize QA around: keyboard option semantics (Caps/Alt/Win behaviors), language/region names, and brand/model literals.
- Use source-reference-driven review (`#:` lines) to validate questionable translations against exact upstream context.
- Keep an eye on obsolete blocks (`#~`) during sync cycles to distinguish removed upstream strings from active translation gaps.

