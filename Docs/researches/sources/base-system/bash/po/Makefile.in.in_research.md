# Research: sources/base-system/bash/po/Makefile.in.in

## Purpose
Template makefile for gettext translation lifecycle in Bash (`po/`): extraction (`.pot`), merge/update (`.po`), compile (`.gmo/.mo`), install/uninstall, and dist packaging.

## Important Symbols / Config
- Core substitution vars: `@PACKAGE_NAME@`, `@PACKAGE_VERSION@`, `@USE_NLS@`, `@POFILES@`, `@GMOFILES@`, `@CATALOGS@`.
- Toolchain vars: `XGETTEXT`, `MSGFMT`, `GMSGFMT`, `MSGMERGE`, `MSGINIT`, `MSGCONV`, `MSGFILTER`.
- High-value targets:
  - `$(DOMAIN).pot-update`: regenerates POT, runs `builtins.pot-update`, removes volatile POT-Creation-Date before cmp.
  - `update-po`: updates POT then PO catalogs, then `update-gmo`.
  - `install-data-yes`: installs localized `.mo` files into `$(localedir)/<lang>/LC_MESSAGES` and extra locale categories.
  - `dist`/`dist2`: ensures PO assets, rule files, LINGUAS, and changelogs are packaged.
- Includes `.NOEXPORT` to avoid GNU make variable export overflow on older make versions.

## Dependencies
- Relies on inserted `Makevars` block (`# Makevars gets inserted here`).
- Uses `remove-potcdate.sin` -> `.sed` for deterministic POT comparison.
- Requires `$(srcdir)/Rules-builtins`; optional extra rules injected via `DISTFILES.common.extra*`.
- Depends on top-level `config.status` regeneration path.

## Integration Role
This is the localization control plane between upstream source strings (`POTFILES.in`) and shipped runtime catalogs (`.mo`), plus dist-time inclusion logic.

## Risks
- If gettext tools are missing/incompatible, update targets fail mid-pipeline.
- Timestamp normalization mistakes can cause noisy POT churn and merge conflicts.
- Install logic for extra locale categories (`ln -s` fallback to hardlink/copy) can behave differently across filesystems.

## Study Notes
- Designed for portability and incremental updates (avoid touching unchanged catalogs).
- Explicitly avoids forcing POT updates on normal `all` to keep common builds fast.
