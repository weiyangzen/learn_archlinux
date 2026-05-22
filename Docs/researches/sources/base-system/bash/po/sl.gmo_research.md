# Research: `sources/base-system/bash/po/sl.gmo`

## File identity and provenance
- Source path: `sources/base-system/bash/po/sl.gmo`
- File type: GNU message catalog (`.gmo`/compiled gettext catalog), little-endian
- Size: `66,641` bytes
- Last modified (workspace): `2026-05-22 12:13:09 +0800`
- Catalog metadata observed from local decode (`msgunfmt`):
  - `Project-Id-Version: bash-4.2`
  - `Language: sl`
  - `PO-Revision-Date: 2013-03-09 20:21+0100`
  - `Last-Translator: Klemen Košir <klemen913@gmail.com>`
  - `Plural-Forms: nplurals=4; ...`
- Message count signature from `file`: `429 messages`

## Purpose
Compiled Slovenian localization payload for Bash runtime/user-facing strings. This is the machine-consumable artifact produced from the editable `sl.po` translation source.

## Important symbols/configuration
- Gettext header fields define language behavior and parsing (`charset=UTF-8`, plural formula, translation-team metadata).
- Contains translated runtime diagnostics and UI text (examples include timeout/auto-logout messages, invalid option errors, job-control and builtin/function identification strings).
- Encodes escape-sensitive strings (`\a`, `\r`) that appeared during decode warnings.

## Dependencies and generation chain
- Upstream input dependency: `sources/base-system/bash/po/sl.po`.
- Tooling dependency: GNU gettext utilities (`msgfmt` to compile, `msgunfmt` to inspect/decompile).
- Build-system context: resides with `LINGUAS`, `Makevars`, `POTFILES.in`, and `bash.pot` in Bash `po/` localization pipeline.

## Integration role in repository
- Part of `sources/base-system/bash/po` locale set containing parallel `.po`/`.gmo` pairs for many languages.
- Acts as shipping/consumable translation artifact used when Bash resolves Slovenian locale messages through gettext catalogs (typically installed as `bash.mo` under locale message directories during package install).

## Risks and maintenance concerns
- Age/staleness risk: translation metadata points to Bash `4.2` era and 2013 revision date; may lag newer message catalogs if source code evolved.
- Binary review risk: `.gmo` diffs are opaque in code review; semantic changes should be audited via `.po` or `msgunfmt` output.
- Escape-sequence warning risk: inspection surfaced warnings for `\a`/`\r`; likely intentional for terminal formatting, but easy to mishandle if regenerated incorrectly.

## Study notes
- For future audits, prefer this sequence:
  1. `file <catalog.gmo>` for type/count fingerprint.
  2. `msgunfmt <catalog.gmo>` for header + message verification.
  3. Compare with sibling `.po` and `bash.pot` for drift assessment.
- Surrounding context confirms this file is one locale artifact among a complete gettext translation set under Bash `po/`.
