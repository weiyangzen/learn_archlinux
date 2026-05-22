# Research: `sources/arch-packaging/pacman/doc/meson.build`

## Purpose
Meson build script for generating/installing pacman documentation (manpages, optional HTML pages, optional doxygen man3 output).

## Important Symbols / Config
- `manpages` and `sitepages` arrays define source doc inventory
- Shared AsciiDoc attributes (`pacman_version`, `pkgext`, `srcext`, key filesystem dirs)
- Man generation via `a2x` with docbook manpage backend
- HTML generation via `asciidoc` custom targets, behind `run_target('html')`
- Symlink install scripts:
- `repo-remove.8` -> `repo-add.8`
- `pacman-hooks.5` -> `alpm-hooks.5`
- Optional doxygen target gated by meson `doxygen` option

## Dependencies
- Requires `a2x`, `asciidoc`, and optionally `doxygen`.
- Uses template `Doxyfile.in` and config `asciidoc.conf`.

## Integration Role
Central orchestrator that turns doc sources into installable manual/documentation artifacts in the build system.

## Risks
- Missing external tools or option misconfiguration leads to partial doc outputs.
- Hardcoded page lists require updates when new docs are added.

## Study Notes
- `build_by_default: false` for HTML means manpages remain the primary default artifact.
