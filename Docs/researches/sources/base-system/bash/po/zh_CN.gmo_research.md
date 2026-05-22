# Research: `sources/base-system/bash/po/zh_CN.gmo`

## Purpose
`zh_CN.gmo` is the compiled GNU gettext message catalog for Bash Simplified Chinese localization. It is a binary runtime artifact generated from `zh_CN.po` and consumed by gettext/NLS at execution time to display translated diagnostics, help text, and prompts.

## File Provenance & Metadata
- Path: `sources/base-system/bash/po/zh_CN.gmo`
- Type: GNU message catalog (little endian), revision `0.0`
- Size: `176530` bytes
- Message count (from `file`): `613`
- Mode: `-rw-r--r--`
- SHA-256: `f7e81c95e45b722686a9cff822f594ddf8bb8b49c4fee7b5764cb3943f945d43`
- MD5: `fbdd0c2dc453d17946ac30cec9c13006`
- Timestamp observed: `May 22 12:13:09 2026`

## Important Symbols / Config Signals
- Embedded header signature indicates `Project-Id-Version: bash 5.3-rc2`.
- Catalog strings include shell errors/options/help fragments (e.g., timeout auto-logout text, invalid option diagnostics), confirming this file participates in user-visible CLI behavior.
- Locale key alignment is via filename convention (`zh_CN.gmo`) matching `Language: zh_CN` in the adjacent source `zh_CN.po`.

## Dependencies
- Upstream source dependency: `sources/base-system/bash/po/zh_CN.po` (editable translation source).
- Build-tool dependency: GNU gettext toolchain (`msgfmt`) during package/build generation.
- Runtime dependency: system libc/gettext locale resolution using `LANG`/`LC_MESSAGES` and domain lookup for Bash catalogs.

## Integration Role in Repository
- Located in Bash `po/` tree alongside other locale pairs (`*.po` + `*.gmo`) and gettext scaffolding (`LINGUAS`, `POTFILES.in`, `Makevars`).
- Serves as generated localization payload for Simplified Chinese users; no executable logic, but directly impacts UX consistency and diagnostics clarity.

## Risks
- Binary drift risk: direct edits are impractical/review-hostile; source-of-truth must remain `zh_CN.po`.
- Staleness risk: `.gmo` can lag behind `.po` updates if regeneration is missed in packaging workflows.
- Encoding/compatibility risk: malformed compile or wrong endianness/catalog version can silently break localized output fallback behavior.
- Traceability risk: without hash checks, it is hard to verify whether binary matches committed `.po` content.

## Study Notes
- `po/README` indicates GNU sed/gettext-oriented translation tooling assumptions.
- `LINGUAS` includes `zh_CN`, confirming this locale is part of the intended build matrix.
- For future audits, validate reproducibility by rebuilding `zh_CN.gmo` from `zh_CN.po` and comparing checksums/artifact diff.
