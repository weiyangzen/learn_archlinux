# Research: sources/base-system/bash/lib/readline/STANDALONE

## Purpose
States packaging intent: this in-tree copy is not meant to be built/installed as a standalone public Readline library.

## Important Symbols / Config
- No code symbols.
- Clear directive to use the full external Readline distribution for standalone installation.

## Dependencies
- Documentation-only dependency that complements `README` and `Makefile.in` install warnings.

## Integration Role
Prevents misuse of Bash-vendored Readline as a drop-in system library.

## Risks
- Ignoring this note can lead to incomplete installs, missing ancillary assets, or version mismatch with official Readline releases.

## Study Notes
- Reinforced by `Makefile.in` `install` target intentionally refusing installation.
