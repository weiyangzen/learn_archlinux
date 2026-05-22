# Research: sources/arch-packaging/pacman/src/pacman/meson.build

## Purpose
Defines Meson source-file groups for building `pacman` and `pacman-conf` binaries.

## Important Entries
- `pacman_sources` list includes command modules, callbacks, config, and shared util files.
- `pacman_conf_sources` includes config parser stack plus callback/util helpers.

## Dependencies
- Build-time dependency on listed file paths and Meson `files()` resolution.

## Integration Role
- Controls which translation units are compiled into each executable.

## Risks
- File list in this snapshot references `util.h util.c`; this manifest includes `util-common.*` separately, indicating potential repo/version split between utility layers.

## Study Notes
- Source grouping mirrors architectural split: main CLI vs config-query helper binary.
