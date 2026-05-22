# Research: `sources/arch-packaging/pacman/src/pacman/po/gl.po`

## Purpose
Galician GNU gettext translation catalog for `pacman` CLI messaging and prompts.

## Important symbols/config
- Standard gettext units: `msgid`, `msgstr`, plural entries (`msgid_plural`/`msgstr[n]`), `#:` references.
- `#, c-format` on 359 entries; this locale must preserve placeholder ordering/types.
- Header highlights:
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Structural profile: 360 entries, 8 plural entries, 364 source-ref lines, 14 unique source files.

## Dependencies
- Consumed by gettext build flow and installed as locale data for pacman.
- Coupled to message extraction from pacman/userland C sources (same source footprint as sibling locale files).

## Integration role
Supplies Galician language UX for installation/removal/sync workflows and error reporting in pacman.

## Risks
- Moderate translation debt: **318 translated, 41 untranslated**.
- Some untranslated entries are operationally important (corrupt-file prompt, sandbox-user failure, config directive/value validation, mirror-variable diagnostics).
- Stale header revision timestamp (`PO-Revision-Date: 2010-11-29`) reduces metadata trustworthiness.

## Study notes
- File type: UTF-8 gettext catalog; size 54,263 bytes.
- Integrity snapshot: SHA-256 `d22610be3128422d228fb3487d657f9c5107752edaf68803b1442bafaac03859`.
- Validation: `msgfmt -c` passes.
