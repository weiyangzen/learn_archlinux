# Research: `sources/arch-packaging/aurweb/po/sr.po`

## Purpose
Serbian (`sr`) gettext catalog for `aurweb` (Latin-script Serbian), translating AUR web interface strings for standard and privileged workflows.

## Important symbols and config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/archlinux/aurweb/-/issues`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `PO-Revision-Date: 2011-04-10 13:21+0000`
  - `Language: sr`
  - `Plural-Forms: nplurals=3; ...`
- `#, php-format` flags: 66 entries.
- Pluralized messages: 5 entries using Serbian 3-form plural logic.
- Coverage profile:
  - 526 effective entries
  - 428 translated
  - 98 untranslated
  - 0 fuzzy

## Dependencies
- gettext PO conventions and compiler checks (`msgfmt`).
- aurweb source references from `html/`, `template/`, `lib/`, `aurweb/`, `scripts/`.
- Runtime printf placeholder contract in format-marked strings.

## Integration role
Supplies Serbian translations for key UX surfaces: account control, package search/detail/actions, request handling, and informational/maintenance notices.

## Risks
- 98 untranslated strings produce fallback English segments.
- At least one security/account phrase remains untranslated (`Invalid password.`), affecting consistency in auth errors.
- Stale revision timestamp reduces confidence in metadata chronology.
- Shared source-comment typo (`templaets/...`) appears here too.

## Study notes
- Completion is ~81% by message count.
- Gaps are concentrated in governance text, onboarding/help content, and parts of account recovery/admin flows.
- Zero fuzzy entries indicates unresolved work is mostly explicit untranslated blocks, not tentative translations.
