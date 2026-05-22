# Research: sources/base-system/acl/autogen.sh

## Purpose
Bootstrap script to prepare a developer build system by regenerating translation metadata and Autotools infrastructure before configuration/build.

## Important Symbols / Config
- Shebang/options: `#!/bin/sh -ex` (exit on errors, echo commands).
- Runs `po/update-potfiles` first for gettext source list refresh.
- Executes `autopoint --force` to sync gettext infrastructure.
- Copies Automake `INSTALL` template into `doc/` using `automake --print-libdir`.
- Final step: `exec autoreconf -f -i` to regenerate configure/build files.

## Dependencies
- Toolchain: `sh`, `autopoint` (gettext), `automake`, `autoreconf`.
- Project script: `po/update-potfiles` must exist and be executable.

## Integration Role
- Primary developer bootstrap entrypoint when building from VCS snapshots.
- Ensures generated files expected by `.gitignore`, `configure.ac`, and `Makefile.am` are created consistently.

## Risks
- Fails if gettext/automake/autoconf versions are missing or incompatible.
- `--force` can overwrite local gettext-related changes.

## Study Notes
- Small but critical orchestration script; order is meaningful (translation prep before `autoreconf`).
