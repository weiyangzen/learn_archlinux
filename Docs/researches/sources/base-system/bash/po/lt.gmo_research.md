# Research: sources/base-system/bash/po/lt.gmo

## Purpose
Compiled Lithuanian GNU gettext message catalog for Bash. This binary artifact provides runtime-localized messages for locale `lt`.

## File Identity
- Path: `sources/base-system/bash/po/lt.gmo`
- Type: GNU message catalog binary (`little endian`, revision `0.0`)
- Size: 26,385 bytes
- `file`-reported message count: 294
- Provenance hint from header payload: `Project-Id-Version: bash-4.0`

## Binary Provenance / Metadata Findings
- Direct text inspection is not applicable (binary `.gmo`).
- Decompiled with local gettext tool (`msgunfmt`) for semantic verification.
- Decompiled PO-equivalent scan results:
  - line count: `935`
  - `msgid=294`, `msgstr=294`
  - no source reference comments or flags preserved in compiled form (`comments/refs/flags = 0`)
- Header metadata recovered from decompile:
  - `PO-Revision-Date: 2009-03-25 16:49+0200`
  - `Last-Translator: Gintautas Miliauskas`
  - `Language: lt`
  - `X-Generator: KBabel 1.11.4`
  - plural forms: `nplurals=3; ...`
- `msgunfmt` emitted warnings about escaped control sequences (`\a`, `\r`) in messages; these appear to be embedded message content rather than structural corruption.

## Important Symbols / Config
- Contains standard Bash runtime/user-visible strings (errors, usage lines, parser diagnostics, builtin docs) as msgid/msgstr pairs in compiled lookup table form.
- Includes canonical shell strings such as warnings, conditional-parser token errors, and builtin synopsis lines.

## Dependencies
- Runtime dependency: GNU gettext/libintl loading binary catalogs from locale paths.
- Build/decompile tooling dependency for maintenance/audit: `msgfmt`/`msgunfmt`.
- Tight coupling to Bash `msgid` keys from an older source baseline (`bash-4.0`).

## Integration Role
- Serves as deployable translation artifact consumed by Bash at runtime.
- Represents a snapshot/legacy localization state distinct from newer PO files in this repo (e.g., Korean PO targeting Bash 5.3-rc2).
- Useful for historical compatibility and regression comparison between catalog generations.

## Risks
- Version skew risk: this compiled catalog aligns to Bash 4.0-era strings; newer Bash msgids may not map cleanly.
- Binary-only maintenance risk: without paired up-to-date `lt.po`, direct edits are impractical and provenance can be opaque.
- Potential QA blind spots because compiled catalogs omit source refs/flags that aid format-check review.
- Control-sequence-containing strings warrant extra validation in terminal rendering contexts.

## Study Notes
- Treat as generated/binary artifact; authoritative editable source should be the corresponding Lithuanian `.po` (if available elsewhere).
- For modernization, regenerate from current POT with `msgmerge` + `msgfmt` and run format checks before replacement.
- Decompiled output is sufficient for semantic audit but not a substitute for source-comment context.
