# Research: `sources/base-system/bash/po/nb.gmo`

## Purpose
`nb.gmo` is the compiled GNU gettext message catalog for Bash's Norwegian Bokmal (`nb`) localization. It provides runtime-translated user-facing strings (errors, prompts, diagnostics) when locale resolution selects Norwegian Bokmal.

## File Metadata / Provenance
- Path: `sources/base-system/bash/po/nb.gmo`
- Type: GNU message catalog (`.gmo`/`.mo`), little-endian, revision `0.0`
- Size: `120592` bytes
- Permissions: `-rw-r--r--`
- Timestamp (workspace): `May 22 12:13:09 2026`
- SHA-256: `49b7e31bad92c0e32046a54cf169870a043c6ec57d78a78e6bd1a2eb59dd8c9e`
- Magic/header bytes: `de120495` (`MO` magic in little-endian form)
- Catalog cardinality (from `file`): `534` messages
- Embedded project/version hint (from `file`): `Project-Id-Version: bash-5.2-rc1`

## Important Symbols / Config
Binary catalog, so no source-level symbols. Operationally important fields include:
- gettext MO header (endianness, revision, string table offsets)
- message count (`534`)
- metadata entry containing project/version and translator/domain metadata

## Dependencies
- Consumed by gettext/libintl at runtime (`bindtextdomain`/`textdomain` lookup path).
- Built from corresponding source translation file `sources/base-system/bash/po/nb.po` through the gettext toolchain (`msgfmt`).
- Packaged alongside other locale catalogs in `sources/base-system/bash/po/`.

## Integration Role
- Participates in Bash i18n distribution artifacts.
- Selected via environment locale variables (`LANG`, `LC_ALL`, `LC_MESSAGES`) and system locale availability.
- Works as data input; no executable logic in this file.

## Risks
- Binary opacity: direct diffs/reviews are hard; changes should be validated against `nb.po` or regenerated reproducibly.
- Version drift risk if `.gmo` and `.po` are not regenerated together.
- Locale fallback behavior can hide missing/incorrect translations until runtime locale testing.
- Potential stale metadata (`bash-5.2-rc1`) may not reflect final packaged Bash version if catalogs were copied forward.

## Study Notes
- Neighboring directory context confirms standard gettext layout (`LINGUAS`, `bash.pot`, many `*.po` + `*.gmo`).
- For deeper auditing, inspect `nb.po` for translation quality and check build scripts that invoke `msgfmt`.
- For deterministic provenance checks, keep SHA-256 and message count snapshots in release notes/CI artifacts.
