# Research: `sources/arch-packaging/pacman/src/pacman/po/hr.po`

## Purpose
Croatian GNU gettext catalog for the `pacman` CLI. It localizes user-facing terminal strings for package operations, dependency/conflict resolution, config parsing errors, prompts, and help text.

## Important symbols/config
- Core gettext keys: `msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, and source references via `#:`.
- Format safety: 359 entries flagged with `#, c-format`.
- Header metadata:
  - `Language: hr`
  - `Plural-Forms: nplurals=3; plural=n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Last-Translator: Viktor Coric <viktor_coric94@hotmail.com>, 2016`
- Structure observed: 360 message entries, 8 pluralized entries, no fuzzy/obsolete entries.

## Dependencies
- Built by gettext tooling (`msgfmt`) into binary MO artifacts during packaging/install flows.
- Tracks translatable strings extracted from pacman sources; most references point to `src/pacman/pacman.c`, `util.c`, `callback.c`, `sync.c`, and `package.c`.

## Integration role
Provides Croatian-language runtime UX for pacman front-end interactions. It affects operational clarity for upgrades, conflict decisions, file/conf checks, and signature/config diagnostics.

## Risks
- Coverage gap: `msgfmt --statistics` reports `309 translated messages, 50 untranslated messages`.
- Untranslated items include operational progress/status lines; users can see mixed English/Croatian output during critical package actions.
- Header revision date is old (`PO-Revision-Date: 2010-11-29`), so header recency metadata does not reflect current template updates.

## Study notes
- File type: GNU gettext message catalog, UTF-8 text.
- Size: 51,058 bytes.
- Validation: `msgfmt -c --check-format` passes (no format-string or syntax errors).
