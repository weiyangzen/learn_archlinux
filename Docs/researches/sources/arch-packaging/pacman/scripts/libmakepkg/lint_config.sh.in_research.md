# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config.sh.in

## Purpose
Aggregates lint checks for `makepkg.conf` correctness.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_LINT_CONFIG_SH`
- Default library path differs from templates: `/usr/share/makepkg` (not `@libmakepkgdir@`).
- Imports: `util/message.sh`, `util/util.sh`
- Registry: `lint_config_functions`
- Entrypoint: `lint_config()`

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/lint_config/"*.sh` lint rules.
- Expects utilities/messages from imported util scripts.

## Integration Role
Provides modular config validation stage, returning non-zero if any lint rule fails.

## Risks
- Hardcoded default path can diverge from build-time substitution behavior in other modules, potentially causing environment inconsistency.
- Limited context in this wrapper; actionable diagnostics are delegated to plugins.

## Study Notes
- Shebang uses `/usr/bin/bash` style (`#!/usr/bin/bash`) unlike most peers (`#!/bin/bash`), indicating minor portability/style variance.
