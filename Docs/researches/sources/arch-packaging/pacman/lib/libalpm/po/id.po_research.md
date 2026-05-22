# Research: sources/arch-packaging/pacman/lib/libalpm/po/id.po

## Purpose
Indonesian GNU gettext translation catalog for `libalpm` messages used by pacman internals.

## Important Symbols / Config
- Catalog type: `.po` locale file (`Language: id`, ASCII text with gettext structure).
- Header metadata highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Plural-Forms: nplurals=1; plural=0;`
- Message format markers:
  - `c-format` present across most entries (234 occurrences).
  - Fuzzy state present (`#, fuzzy` count: 4).
- Coverage (`msgfmt --statistics`): `155 translated`, `4 fuzzy`, `75 untranslated`.

## Dependencies
- GNU gettext localization workflow.
- Depends on msgid parity with `libalpm.pot`.
- References same core emitters as other locales (`error.c`, `util.c`, `hook.c`, `signing.c`, `sync.c`, etc.).

## Integration Role
Enables Indonesian output for library-level package management diagnostics. Because coverage is partial, runtime output is expected to be mixed Indonesian + English for untranslated/fuzzy strings.

## Risks
- Partial translation coverage is significant; operator-facing error clarity may vary by code path.
- Fuzzy entries may be semantically outdated after upstream msgid evolution.
- Single plural rule (`nplurals=1`) must stay aligned with language policy; incorrect plural config can produce unnatural/incorrect strings for counted messages.

## Study Notes
- File size/shape: 31,848 bytes, 1,239 lines.
- Lexical scope includes database consistency, signature/keyring validation, dependency and conflict reporting, download/verification, and hook stages.
- Candidate maintenance target: reduce untranslated and fuzzy backlog to improve consistency with other higher-completeness locales.
