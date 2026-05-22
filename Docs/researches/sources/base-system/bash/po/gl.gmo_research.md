# Research: sources/base-system/bash/po/gl.gmo

## Purpose
Compiled GNU gettext message catalog (`.gmo`) for Bash Galician locale (`gl`). This is the runtime-consumed binary form of translated message mappings.

## Metadata / Provenance
- Path: `sources/base-system/bash/po/gl.gmo`
- Size: `48557` bytes (`wc -c`)
- Type: `GNU message catalog (little endian), revision 0.0, 416 messages` (`file`)
- SHA-256: `63845467029bd90dfc3210fbb95d83a792938bb2f864a2c8538130b7c0f2c8bc`
- Header bytes (first 64) show expected GNU MO magic `de 12 04 95` and catalog tables.
- Embedded metadata strings indicate:
  - `Project-Id-Version: bash 4.2`
  - `PO-Revision-Date: 2012-02-23 14:38+0100`
  - `Last-Translator: Leandro Regueiro <leandro.regueiro@gmail.com>`
  - `Language-Team: Galician <proxecto@trasno.net>`
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`

## Important Symbols / Config
- Binary message table count is 416, lower than the current `ga.po` text catalog scale in this tree, indicating older or different message template lineage.
- Runtime payload includes translated diagnostics/help strings and `%`-formatted message templates.

## Dependencies
- Produced from `sources/base-system/bash/po/gl.po` via gettext compilation (typically `msgfmt`).
- Consumed by Bash localization subsystem through system gettext runtime and locale configuration.
- Coupled to Bash msgids present at the time of compilation (here, version lineage suggests Bash 4.2-era source catalog).

## Integration Role
- Deployment artifact loaded by gettext at runtime; not intended for manual editing.
- Sits alongside many locale `.gmo/.po` pairs in `sources/base-system/bash/po`, as listed by `LINGUAS` and directory contents.

## Risks
- Version staleness risk: embedded project/revision data suggest older translation baseline than newer PO templates in tree.
- Binary opacity: regressions require regenerating from PO + source templates; direct diff/review is difficult.
- Placeholder mismatch risk persists if source PO had format-string issues at compile time.

## Study Notes
- Neighbor artifact `sources/base-system/bash/po/gl.po` exists (160011 bytes), enabling text-level audit and potential recompilation.
- If consistency matters across locales, compare `.gmo` build timestamp/version metadata against current `bash.pot` and regenerate stale catalogs.
