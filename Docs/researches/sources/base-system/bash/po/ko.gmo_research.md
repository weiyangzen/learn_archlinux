# Research: sources/base-system/bash/po/ko.gmo

## Purpose
`ko.gmo` is the compiled GNU gettext message catalog for Bash Korean localization (`ko`). It provides runtime-translated UI/error/help strings for Bash when locale resolution selects Korean.

## File Format and Provenance
- Path: `sources/base-system/bash/po/ko.gmo`
- Size: `192128` bytes
- Type: GNU message catalog (`little endian`, revision `0.0`)
- Catalog summary (`file`): `613 messages`, project id indicates `bash-5.3-rc2`
- Binary magic/header pattern matches MO format (`0x950412de`, little-endian layout)
- Source provenance in same directory strongly indicates build from sibling [`ko.po`] via `msgfmt` during i18n build steps.

## Important Symbols / Config Signals
Derived by local `msgunfmt` inspection of the catalog header and entries:
- `Project-Id-Version: bash-5.3-rc2`
- `PO-Revision-Date: 2025-06-04 11:25+0900`
- `Language: ko`
- `Plural-Forms: nplurals=1; plural=0;`
- `X-Generator: Poedit 3.6`
- Message domain content includes shell diagnostics/options/help text (e.g., job control, parser errors, builtin docs).

## Dependencies
- Runtime: GNU gettext-compatible lookup path/domain loading used by Bash (`libintl` behavior).
- Build-time: generated from `.po` by gettext tooling (`msgfmt`); build orchestration likely via `po/Makefile.in.in` and related rules in the same directory.
- Locale environment variables (`LANG`, `LC_ALL`, `LC_MESSAGES`) determine whether this catalog is selected.

## Integration Role in Repository
Within `sources/base-system/bash/po/`, this file is one language-specific compiled artifact among many `*.gmo` files. In packaging/base-system context, it is deployed alongside Bash locale assets so end users get Korean output without requiring source `.po` files at runtime.

## Risks and Maintenance Notes
- Drift risk: `ko.gmo` can become stale relative to `ko.po` if not rebuilt after translation updates.
- Binary reviewability: direct diff/code review is weak for MO binaries; provenance checks should compare against `ko.po` + deterministic `msgfmt` regeneration.
- Encoding/escape hygiene: local `msgunfmt` emits warnings about escape sequences (`\a`, `\r`) in messages; likely intentional for terminal behavior, but these warnings are useful for translator QA.
- Version coupling: header points to `bash-5.3-rc2`; upgrading Bash templates may require msg merge/rebuild to avoid missing/fuzzy strings.

## Study Notes
- For deep text analysis, inspect sibling `sources/base-system/bash/po/ko.po` instead of the binary.
- Quick validation workflow:
  - `file ko.gmo` for structural sanity
  - `msgunfmt ko.gmo` for content/header inspection
  - regenerate with `msgfmt -o ko.gmo ko.po` and compare checksums for reproducibility checks.
