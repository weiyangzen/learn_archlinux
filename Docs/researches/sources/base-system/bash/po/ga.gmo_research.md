# Research: `sources/base-system/bash/po/ga.gmo`

## File Identity
- Path: `sources/base-system/bash/po/ga.gmo`
- Type: GNU gettext machine object catalog (`.gmo`, little-endian)
- Size: 100,049 bytes
- Permissions: `-rw-r--r--`
- Observed mtime: 2026-05-22 12:13:09 (local filesystem timestamp)

## Purpose
This binary catalog provides Irish (`ga`) runtime translations for GNU Bash message strings. It is the compiled form consumed by gettext at execution time, enabling localized diagnostics/help text without parsing `.po` sources at runtime.

## Important Symbols / Config Signals
- MO header indicates 498 translated message entries.
- Catalog header metadata (decoded via `msgunfmt`) includes:
  - `Project-Id-Version: bash 5.0`
  - `Language: ga`
  - `Plural-Forms: nplurals=5; ...`
  - `PO-Revision-Date: 2019-01-16 21:05+0000`
- Representative msgids/msgstrs include core shell diagnostics (allocation failures, option parsing errors, job-control errors), confirming operational rather than documentation-only coverage.

## Dependencies
- Built from adjacent source translation file: `sources/base-system/bash/po/ga.po`.
- Generated/managed by GNU gettext toolchain (`msgfmt`/`msgunfmt`) and `po` build files (`Makevars`, `Makefile.in.in`, `LINGUAS`).
- Runtime dependency: Bash linked with gettext locale resolution and installed locale directory layout.

## Integration Role
- Lives under Bash `po/` locale assets with many peer language catalogs (`*.gmo`).
- `LINGUAS` includes `ga`, so this catalog is part of the configured translation set.
- During packaging/install, this artifact is typically placed under locale message directories and loaded when user locale resolves to Irish.

## Risks
- Binary artifact drift risk: `.gmo` can become stale if `ga.po` or `bash.pot` changes without recompilation.
- Metadata age mismatch observed: source `ga.po` shows newer template creation date than revision date, implying potential fuzzy/unreviewed or untranslated newer strings.
- Binary files are hard to review in diff workflows; provenance should be tracked from `.po` plus tool versions.

## Provenance / Study Notes
- Verified as binary via `file` and hex header (`0x950412de` gettext magic).
- Partial semantic inspection performed with `msgunfmt` and `strings` to confirm content domain and locale correctness.
- Surrounding directory context confirms standard GNU Bash localization structure (`LINGUAS`, `Makevars`, many `xx.po`/`xx.gmo` pairs).
- For future deep audits, compare `ga.po` fuzzy counts and regenerate catalog deterministically with pinned gettext version.
