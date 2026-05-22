# Research: sources/arch-packaging/arch-install-scripts/Makefile

## Purpose
Build, test, lint, manpage generation, and install orchestration for `arch-install-scripts`.

## Important Symbols/Config
- Version variable: `VER=26`.
- Build outputs: `BINPROGS = arch-chroot genfstab pacstrap`.
- Man outputs: `doc/*.8` built from AsciiDoc.
- Template expansion command: `m4 -P $@.in >$@ && chmod go-w,+x $@`.
- `check` target: syntax-checks built scripts (`bash -n`) then runs `test/test_*`.
- `shellcheck` target: strict mode (`-W 99`) over binprogs and tests.
- `install` target installs binaries, shell completions, and manpages under `$(PREFIX)`.

## Dependencies
- Build/runtime tools: `make`, `m4`, `bash`, `a2x` (asciidoc), `shellcheck`, POSIX shell test environment.

## Integration Role
Central integration point connecting templates (`*.in` + helper includes), docs, tests, and packaging install layout.

## Risks
- `m4` preprocessing errors can generate broken scripts while still creating files.
- Test loop assumes `test/test_*` exists/executable; missing tests can silently reduce coverage.
- `install` paths depend on distro conventions; mismatch can break completion/man discovery.

## Study Notes
- Generated scripts are first-class build artifacts; reading `.in` alone is insufficient for execution debugging.
