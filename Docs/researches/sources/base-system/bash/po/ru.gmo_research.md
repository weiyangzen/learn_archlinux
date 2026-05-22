# Research: sources/base-system/bash/po/ru.gmo

## Purpose
Compiled GNU gettext message catalog (`.gmo`) for Bash Russian localization (`ru`). This binary is consumed at runtime by gettext/libintl to render translated diagnostics, help text, and shell messages.

## File Metadata / Provenance
- Path: `sources/base-system/bash/po/ru.gmo`
- Size: `105270` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Message count: `498` (from `file` signature)
- SHA-256: `152d9ae0666682c6ba97b77fa925fd34e098b947e5dc86921e7882a2bcd6ef66`

## Important Symbols / Config
Extracted catalog header (via local `msgunfmt`) indicates:
- `Project-Id-Version: bash 5.2-rc1`
- `Language: ru`
- `PO-Revision-Date: 2023-08-04 09:34+0300`
- `Plural-Forms: nplurals=3; ...`
- `X-Generator: Poedit 3.2.2`

Representative translated symbol domains:
- Invocation/option text (`-c`, `-O`, startup options)
- Parser and expansion errors (`bad substitution`, token errors)
- Job/process control diagnostics
- Memory/system errors (`cannot allocate ...`, core dump text)
- Shell classification strings (`function`, `builtin`, `keyword`)

## Dependencies
- Runtime: GNU gettext/libintl loader for `.mo/.gmo` files.
- Build/update pipeline dependency: source `ru.po` and gettext tooling (`msgfmt`/`msgunfmt`) in the Bash `po/` localization workflow.
- Consumer: Bash executable and scripts/features that emit translatable strings.

## Integration Role
This file is one locale artifact in `sources/base-system/bash/po/` alongside many other language catalogs. It maps Bash msgids to Russian msgstr values and must stay synchronized with the Bash version’s POT/PO set; otherwise users see fallback English strings or fuzzy/missing translations.

## Risks
- Version skew risk: catalog references `bash 5.2-rc1`; deploying with newer/older msgid sets can reduce translation coverage.
- Binary opacity: direct diff reviews are weak; quality control should happen at `.po` level.
- Encoding/locale mismatch risk if runtime locale setup is incomplete.

## Study Notes
- Treat `.gmo` as generated artifacts; primary review surface is corresponding `.po` source.
- For audit/maintenance, use `msgunfmt` + PO diffing to verify semantic changes.
- Plural rules are explicitly defined for Russian and are critical for grammatically correct runtime output.
