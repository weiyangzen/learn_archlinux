# Research: sources/arch-packaging/archiso/configs/releng/airootfs/usr/local/bin/choose-mirror

## Purpose
Boot-time helper that rewrites pacman mirror configuration based on kernel command-line parameters in the ArchISO live environment.

## Important Symbols / Config
- `get_cmdline()`: parses `/proc/cmdline` tokens and extracts `<key>=<value>` entries.
- `mirror="$(get_cmdline mirror)"`: primary mirror source from `mirror=` boot arg.
- `[[ "$mirror" == 'auto' ]] && mirror="$(get_cmdline archiso_http_srv)"`: fallback to `archiso_http_srv=` when mirror is set to `auto`.
- Rewrites `/etc/pacman.d/mirrorlist` with:
  - `Server = ${mirror%%/}/$repo/os/$arch`
- Preserves previous list as `/etc/pacman.d/mirrorlist.orig`.

## Dependencies
- Bash (`#!/bin/bash`) and bash-specific constructs (`[[ ... ]]`, command substitution style).
- Read access to `/proc/cmdline`.
- Write permission to `/etc/pacman.d/` (expected as root during live init).

## Integration Role
Provides deterministic repository source selection for package operations in live boot, enabling custom mirror or local HTTP serving scenarios during installation workflows.

## Risks
- Overwrites active mirrorlist each run; only one backup path is used (`mirrorlist.orig`).
- No validation of mirror URL reachability or scheme correctness.
- If boot args are malformed, script exits without modification and no explicit warning.

## Study Notes
- Exits early (`exit 0`) when no mirror input is found, minimizing side effects.
- Trims trailing slash via `${mirror%%/}` before constructing server URL.
