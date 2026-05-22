# Research: sources/arch-packaging/archinstall/docs/Makefile

## Purpose
Minimal Sphinx wrapper Makefile for local documentation builds in `archinstall/docs`. It delegates all targets to `sphinx-build` in make-mode.

## Important symbols/config
- `SPHINXOPTS ?=`: optional extra Sphinx flags from environment/CLI.
- `SPHINXBUILD ?= sphinx-build`: command override point for alternate binaries.
- `SOURCEDIR = .`, `BUILDDIR = _build`: source and output roots.
- `help` target: invokes `$(SPHINXBUILD) -M help ...`.
- Pattern target `%: Makefile`: catch-all forwarding to `sphinx-build -M $@`.

## Dependencies
- GNU `make`.
- Sphinx executable (`sphinx-build`) available in PATH or provided via `SPHINXBUILD`.

## Integration role
Acts as the command gateway for docs contributors. It is the local interface referenced by `docs/README.md` (`make html`) and depends on behavior/config in `docs/conf.py`.

## Risks
- Any missing Sphinx dependency causes all targets to fail.
- Broad `%` catch-all can obscure misspelled target names by passing them through to Sphinx.

## Study notes
- This is stock Sphinx Makefile structure; low custom logic.
- Primary customization seam is environment variable override, useful for CI or virtualenv pinning.
