# Research: sources/base-system/attr/doc/INSTALL

## Purpose
Generic GNU installation manual shipped with the project, describing standard `configure`/`make`/`make install` workflows, optional targets, relocation techniques, and platform-specific caveats.

## Important Symbols/Config
- Core workflow: `./configure && make && make install`, with optional `make check`, `make installcheck`, `make uninstall`, `make distclean`.
- Directory/config variables: `--prefix`, `--exec-prefix`, `--bindir`, and related install-path flags.
- Relocation mechanisms: make variable overrides (e.g., `prefix=...`) and `DESTDIR=...`.
- Cross/build targeting: `--build=TYPE`, `--host=TYPE`, `--target=TYPE`.
- Caching/site config: `-C`/`--cache-file`, `CONFIG_SITE`, `config.site`.

## Dependencies
- Assumes Autoconf-generated `configure` script and Makefile targets.
- Depends on external toolchain availability (`make`, C compiler, shell utilities), plus package-specific features documented elsewhere (`README`, `configure --help`).
- Mentions interaction nuances with libtool/shared-library semantics when relocating installs.

## Integration Role
Provides operational playbook for builders and packagers in this repository’s `sources` tree. It anchors reproducible build/install expectations and helps align local package recipes with upstream GNU conventions.

## Risks
- This is intentionally generic; not every option/target is guaranteed to be implemented identically by the package.
- Misuse of relocation (`prefix` overrides vs `DESTDIR`) can cause partial relocation or unintended recompilation.
- Platform notes (HP-UX, Solaris, Haiku, Tru64, macOS universal binaries) are historical/generic guidance and may not map to current toolchains without verification.

## Study Notes
- Treat as baseline behavior; always confirm package-specific deltas in `README` and actual `configure --help`.
- For packaging automation, prefer explicit `configure` path flags and reserve `DESTDIR` for staged installs.
- For cross-compilation investigations, verify `build/host/target` usage in the actual package scripts before codifying.

