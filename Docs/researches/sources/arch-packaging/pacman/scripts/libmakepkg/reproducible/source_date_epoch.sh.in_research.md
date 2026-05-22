# Research: sources/arch-packaging/pacman/scripts/libmakepkg/reproducible/source_date_epoch.sh.in

## Purpose
Implements a `libmakepkg` shell module that manages `SOURCE_DATE_EPOCH`, enabling deterministic/reproducible build behavior by ensuring the variable is always exported and marking reproducible mode when user-provided.

## Important Symbols / Config
- Include guard:
  - `[[ -n "$LIBMAKEPKG_REPRODUCIBLE_SOURCE_DATE_EPOCH_SH" ]] && return`
  - `LIBMAKEPKG_REPRODUCIBLE_SOURCE_DATE_EPOCH_SH=1`
- `MAKEPKG_LIBRARY=${MAKEPKG_LIBRARY:-'@libmakepkgdir@'}`:
  - default library path placeholder replaced at build/install time.
- Reproducibility logic:
  - If `SOURCE_DATE_EPOCH` already set: `REPRODUCIBLE=1`
  - Else: sets `SOURCE_DATE_EPOCH=$(date +%s)`
  - Always `export SOURCE_DATE_EPOCH`

## Dependencies
- Bash runtime (`#!/bin/bash`, `[[ ... ]]`, variable semantics).
- `date` utility (`date +%s`) for fallback epoch generation.
- Build-time template substitution for `@libmakepkgdir@`.
- Broader makepkg environment using flags like `REPRODUCIBLE` and library module sourcing conventions.

## Integration Role
Loaded as part of makepkg’s libmakepkg module stack. It centralizes one reproducibility primitive (`SOURCE_DATE_EPOCH`) so downstream packaging steps can consume a stable timestamp contract across build tooling.

## Risks
- Fallback to current time (`date +%s`) is not deterministic across runs; true reproducibility relies on caller/environment pre-setting `SOURCE_DATE_EPOCH`.
- `REPRODUCIBLE` is set only when variable is preexisting; workflows assuming `REPRODUCIBLE=1` whenever epoch exists may misinterpret fallback mode.
- Depends on shell module load order/usage: if sourced too late, some build steps may have already consumed timestamps.

## Study Notes
- The module is intentionally small: guard + env normalization only.
- Design separates “deterministic mode signal” from “always provide usable epoch value.”
- Template `.in` confirms this is an installed/generated runtime script, not directly executed from source tree.
