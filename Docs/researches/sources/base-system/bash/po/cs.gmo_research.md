# Research: sources/base-system/bash/po/cs.gmo

## Purpose
`cs.gmo` is the compiled GNU gettext message catalog for Bash Czech localization (`cs`). It supplies translated runtime strings (diagnostics, help, option text, job-control/parser messages) when Bash resolves Czech locale settings.

## Metadata / Provenance
- Path: `sources/base-system/bash/po/cs.gmo`
- Size: `192115` bytes
- Type: GNU message catalog (little endian), revision `0.0`, `613` messages
- Magic/header bytes: starts with `de 12 04 95` (MO magic `0x950412de` in little-endian form)
- SHA-256: `b34acb20879d0e617c9febcf1314ba216138eaab672e955651f87a05c48ee155`
- File timestamps in workspace: `mtime=2026-05-22 12:13:09` (local checkout time)

## Important Symbols / Config
Derived from local `msgunfmt` decoding of the catalog header:
- `Project-Id-Version: bash 5.3-rc2`
- `PO-Revision-Date: 2025-06-03 21:27+02:00`
- `Last-Translator: Petr Pisar <petr.pisar@atlas.cz>`
- `Language-Team: Czech <translation-team-cs@lists.sourceforge.net>`
- `Language: cs`
- `Content-Type: text/plain; charset=UTF-8`
- `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`
- Catalog structure checks: `613` `msgid` entries, `1` pluralized message block, no `msgctxt` entries.

## Dependencies
- Build-time dependency on GNU gettext tooling (`msgfmt`/`msgunfmt`) to compile/decompile MO/PO artifacts.
- Generated from sibling translation source (`sources/base-system/bash/po/cs.po`) within Bash PO build rules (`Makefile.in.in`, `Makevars`, etc. in same directory).
- Runtime dependency on Bash i18n + `libintl`/gettext domain loading; selection controlled by `LANG`/`LC_MESSAGES`/`LC_ALL`.

## Integration Role
Inside `sources/base-system/bash/po/`, `cs.gmo` is one locale payload among many `*.gmo` files shipped for Bash internationalization. In Arch/base-system packaging flow, this binary is what gets installed for runtime Czech output; `.po` remains editable source-of-truth for translators.

## Risks
- Staleness risk: binary can drift from `cs.po` if not rebuilt after translation edits.
- Auditability risk: binary diffs are opaque; review should include deterministic regeneration and PO-level diffing.
- Upgrade coupling: header pins `bash 5.3-rc2`; upstream POT/template changes can cause missing or outdated translations if merge/rebuild steps are skipped.
- QA signal: `msgunfmt` emits warnings about escape sequences (`\\a`, `\\r`) in messages; likely intentional for terminal behavior but worth periodic translator QA checks.

## Study Notes
- For semantic translation review, inspect `sources/base-system/bash/po/cs.po` rather than this compiled artifact.
- Quick local verification workflow used:
  - `file` + `xxd` for binary type/header sanity
  - `msgunfmt` for header and message-sample inspection
  - hash capture for reproducibility/provenance tracking
- Surrounding context confirms this file sits in the standard Bash PO locale matrix (`af.gmo`, `de.gmo`, `ko.gmo`, `zh_CN.gmo`, etc.).
