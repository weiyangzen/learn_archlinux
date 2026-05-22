# Research: sources/base-system/bash/po/Rules-quot

## Purpose
Provides specialized rules to synthesize English PO variants with different quotation styles (`en@quot`, `en@boldquot`).

## Important Symbols / Config
- Adds distribution extras: `quot.sed`, `boldquot.sed`, headers, insert template, and this rules file.
- Pattern rule `.insert-header.po-update-en`:
  - initializes a base PO via `msginit`,
  - injects custom header via per-language `*.insert-header` script,
  - normalizes with `msgconv -t UTF-8`,
  - rewrites quote style via `msgfilter sed -f <style>.sed`.
- Generates `en@quot.insert-header` / `en@boldquot.insert-header` from `insert-header.sin`.

## Dependencies
- gettext tools: `msginit`, `msgconv`, `msgfilter`.
- shell tools: `sed`, `cmp`, `mv`, `rm`.
- companion files listed in `DISTFILES.common.extra1`.

## Integration Role
Bridges message extraction with stylistic output variants used for English catalogs and consistency testing/distribution.

## Risks
- Multiple transformation stages increase fragility on toolchain differences (encoding/filter failures).
- On environments without GNU-compatible `sed`, generated headers/filters may diverge.

## Study Notes
- Rule includes no-op change detection (`cmp`) to avoid unnecessary PO timestamp churn.
