# Research: `sources/arch-packaging/pacman/doc/pacman-conf.8.asciidoc`

## Purpose
Manual for `pacman-conf`, a script-friendly parser exposing fully resolved pacman configuration values.

## Important Symbols / Config
- Supports querying all directives or selected directive values
- Handles includes and interpolation in a way consistent with `pacman`
- Key options: `--config`, `--rootdir`, `--repo`, `--repo-list`, `--verbose`

## Dependencies
- Depends on pacman config semantics from `pacman.conf(5)`.

## Integration Role
Used by scripts/automation that need canonical config values without replicating parser logic.

## Risks
- Consumers may assume defaults without passing intended `--config`/`--rootdir` context.

## Study Notes
- Good tool for avoiding brittle grep/sed parsing of `pacman.conf`.
