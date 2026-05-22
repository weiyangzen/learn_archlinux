# Research: sources/base-system/bash/po/pl.gmo

## File identity
- Source path: `sources/base-system/bash/po/pl.gmo`
- File type: GNU gettext compiled message catalog (`.gmo` / `.mo`), little-endian, revision 0.0
- Size: 190807 bytes
- Permissions: `-rw-r--r--`
- Last modified (workspace): 2026-05-22 12:13:09
- SHA-256: `d5c75d442a39991044d4df8fa4fcb8f77cc009dc7dd9c2da6e1bd57ff8e649d2`

## Purpose
- Provides compiled Polish localization strings for Bash runtime/user-facing messages.
- Acts as deployment-ready i18n artifact generated from `sources/base-system/bash/po/pl.po`.

## Important symbols/config observed
- GNU MO magic/header bytes detected (`de 12 04 95`), consistent with little-endian catalog format.
- `file` metadata reports:
  - 613 messages
  - project id/version includes `bash 5.3-rc2`
- Sample recovered strings (from `strings`) include translated/format-bearing runtime diagnostics such as:
  - `timed out waiting for input: auto-logout`
  - format templates like `%s: invalid option`, `%s: cannot assign`, etc.

## Dependencies and build/runtime linkage
- Upstream source dependency: `sources/base-system/bash/po/pl.po` (human-editable translation source).
- Build pipeline dependency: gettext tooling (`msgfmt`) typically compiles `.po` -> `.gmo/.mo`.
- Runtime dependency: Bash locale/message lookup path and current locale (`LANG`/`LC_MESSAGES`) determine when this catalog is used.

## Integration role in repository
- Located in `sources/base-system/bash/po/`, alongside many locale `.po` and `.gmo` files plus PO build helpers (`LINGUAS`, `Makevars`, `POTFILES.in`, `Makefile.in.in`).
- Represents one locale unit in the broader Bash internationalization bundle shipped with this source tree.

## Risks and maintenance concerns
- Binary artifact is not review-friendly in diffs; semantic changes are opaque without corresponding `.po` diff.
- Potential drift risk if `.po` is edited but `.gmo` is stale (or regenerated with differing gettext versions).
- Format-specifier safety risk: malformed translations around `%s`/`%d` placeholders can cause runtime message issues.
- Version coupling: catalog header references `bash 5.3-rc2`; upgrading Bash without translation refresh may leave outdated wording.

## Study notes
- For functional translation review, inspect `sources/base-system/bash/po/pl.po` rather than this compiled binary.
- For reproducibility checks, compare regenerated checksum from controlled gettext toolchain against recorded SHA-256.
- For packaging/debugging, validate locale loading via Bash with Polish locale environment and spot-check representative diagnostics.
