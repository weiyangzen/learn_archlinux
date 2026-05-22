# Research: sources/arch-packaging/mkinitcpio-archiso/Makefile

## Purpose
Build orchestration for lint checks and installation of mkinitcpio-archiso hooks/install scripts/docs.

## Important symbols/config
- Install path variables:
  - `PREFIX ?= /usr/local`
  - `INSTALL_DIR=$(DESTDIR)$(PREFIX)/lib/initcpio/install`
  - `HOOKS_DIR=$(DESTDIR)$(PREFIX)/lib/initcpio/hooks`
  - `DOC_DIR=$(DESTDIR)$(PREFIX)/share/doc/mkinitcpio-archiso`
- File sets via wildcards:
  - `INSTALL_FILES=$(wildcard install/*)`
  - `HOOKS_FILES=$(wildcard hooks/*)`
  - `DOC_FILES=$(wildcard docs/*) $(wildcard *.rst)`
- Targets:
  - `check` -> `shellcheck` + `shfmt`
  - `install` -> `install-initcpio` + `install-doc`
- Lint specifics:
  - shellcheck: `bash` on install scripts, `dash` on hook scripts.
  - shfmt: `-i 4 -ci -d` on both hook/install files.

## Dependencies
- Runtime tools: `install`, `cp`, `find`, `shellcheck`, `shfmt`, `make`.
- Directory structure expectations: `install/`, `hooks/`, `docs/`.

## Integration role
Defines the project’s local and CI automation interface (`make check`, `make install`) used by contributors and pipeline.

## Risks
- `find -P $(INSTALL_FILES)` on expanded file list works but is slightly unusual and can be brittle if wildcards are empty.
- File-type assumptions are broad (`find ... -type f`), so accidental non-shell files in these dirs could be linted unexpectedly.

## Study notes
- Design is intentionally small and packaging-focused; no compilation/build artifacts involved.
