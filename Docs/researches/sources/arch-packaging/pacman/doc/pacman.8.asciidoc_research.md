# Research: `sources/arch-packaging/pacman/doc/pacman.8.asciidoc`

## Purpose
Comprehensive command manual for pacman operations (`-S/-R/-Q/-U/-F/-D/-T`), global options, transaction policies, and config-file handling semantics.

## Important Symbols / Config
- Operation families and suboption matrices (sync/query/remove/upgrade/database/files)
- Global path/config controls: `--root`, `--sysroot`, `--dbpath`, `--cachedir`, `--hookdir`, `--gpgdir`, `--config`
- Transaction modifiers: `--nodeps`, `--assume-installed`, `--overwrite`, `--noscriptlet`, print formatters
- Download safety/perf knobs: timeout and sandbox toggles
- Version comparison behavior and epoch precedence
- Backup file conflict handling matrix (`.pacnew`, `.pacsave` logic)

## Dependencies
- Uses libalpm backend and integrates with `pacman.conf(5)`, hooks, and signature/keyring behavior.

## Integration Role
Primary user-facing contract for package management behavior and scripting semantics.

## Risks
- Powerful options (`--nodeps`, `--overwrite`, `--noconfirm`) can cause system breakage if misused.
- `--root` vs `--sysroot` misuse can target wrong system context.

## Study Notes
- Manpage is dense but structured by operation-specific sections; scripts should scope options to matching operation.
