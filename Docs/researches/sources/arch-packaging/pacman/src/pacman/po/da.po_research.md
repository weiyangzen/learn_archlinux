# Research: `sources/arch-packaging/pacman/src/pacman/po/da.po`

## Purpose
Danish (`da`) gettext translation catalog for pacman command-line messaging.

## Important symbols and configuration
- File type: PO text catalog (UTF-8), 51,880 bytes, 2,003 lines.
- Header fields:
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Last-Translator: Frederik “Freso” S. Olesen ... 2011,2013`
- Entry profile:
  - Active translatable entries: 359
  - Plural entries: 8, all with slots `msgstr[0..1]` matching `nplurals=2`
  - `c-format` flagged entries: 359
  - Fuzzy entries: 0
  - Untranslated entries: 29
- Sample untranslated areas:
  - Conflict-removal prompts in `src/pacman/callback.c`
  - Download/update status lines in `src/pacman/callback.c`
  - Checksum and config diagnostics in `src/pacman/check.c` and `src/pacman/conf.c`

## Dependencies
- gettext tooling and pacman POT synchronization.
- Runtime locale selection and MO loading in pacman.
- Format-string compatibility with C code paths referenced by `#:` lines.

## Integration role
- Danish locale within pacman’s PO set.
- Provides localized output for most transaction flow, but currently falls back to English on 29 strings.
- Shares identical message key-space and source-reference distribution as the other locales in this group.

## Risks
- Translation gaps in operational/error strings reduce consistency for Danish users during troubleshooting.
- Older translator activity metadata suggests potential maintenance lag versus current POT date.
- Full `c-format` coverage means untranslated or mistranslated placeholders can break UX or emit confusing diagnostics.

## Study notes
- Prioritize filling untranslated strings in callback/check/conf modules first; they are user-visible and incident-critical.
- Add routine `msgmerge` and `msgfmt --check --statistics da.po` in localization maintenance.
- Cross-compare with complete locales (`ca`, `cs`) to accelerate accurate backfill.
