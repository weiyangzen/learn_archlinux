# Research: sources/base-system/bash/doc/README

## Purpose
Minimal orientation file for the `doc/` directory, listing major documentation assets and giving instructions for deploying per-builtin manpage stubs via `.so` includes.

## Important Symbols and Config
- Enumerates principal source/docs: `FAQ`, `INTRO`, `article.ms`, `bash.1`, `builtins.1`, `bashref.texi`, `bashref.info`, `readline.3`.
- Defines output artifact families: `.ps`, `.html`, `.0`, `.txt`.
- Builtins manpage guidance:
  - Create `man/man1/<builtin>.1` files.
  - Content should be `.so man1/builtins.1`.
  - Adjust include path in `builtins.1` as needed.

## Dependencies
- Depends on groff/man toolchain conventions and manpage include semantics (`.so`).
- Ties directly to generated docs described by `Makefile.in` rules.

## Integration Role
- Quick contributor/operator note for doc consumers and packagers.
- Explains how one canonical builtins manual can back multiple command-specific manpage entries.

## Risks
- Instructions are concise and assume manual path/layout handling; misconfigured `.so` paths can break manpage resolution.
- Mentions artifact types without build constraints, so users may miss tool prerequisites.

## Study Notes
- Read alongside `Makefile.in` for actual generation/install mechanics.
- Useful mainly as a directory map and manpage aliasing hint.
