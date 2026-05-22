# Group Research Trace: group-000046-8abe344d83c8

## Scope summary
This group covers Irish localization artifacts for `archinstall` message domain `base` under `locales/ga/LC_MESSAGES`:
- `base.po` (editable gettext source)
- `base.mo` (compiled runtime catalog)

Together they provide Irish translations for interactive installer text across partitioning, encryption, network, package/profile selection, and post-install flows.

## Cross-file integration notes
- `base.po` is the source of truth for translation edits; `base.mo` is generated output used at runtime.
- Runtime loading path is implemented in `archinstall/lib/translationhandler.py` via `gettext.translation('base', ...)` and language folder conventions.
- Current translation health (from `.po` statistics) shows partial completion with non-trivial fuzzy/untranslated backlog, so Irish UX is mixed translated/English in places.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/ga/LC_MESSAGES/base.mo_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/ga/LC_MESSAGES/base.po_research.md`

## Primary risks in this group
- Staleness risk between `.po` edits and compiled `.mo` if regeneration is missed.
- Placeholder integrity risk for `python-brace-format` strings.
- User comprehension risk from fuzzy/untranslated strings in sensitive installer prompts.
