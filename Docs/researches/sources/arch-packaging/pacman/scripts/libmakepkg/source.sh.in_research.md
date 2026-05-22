# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source.sh.in

## Purpose
Coordinates source retrieval and extraction for package builds, including protocol-specific handlers.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_SOURCE_SH`
- Imports: `util/message.sh`, `util/pkgbuild.sh`, `util/source.sh`
- Dynamic hooks: source-specific modules from `source/*.sh`
- Entrypoints:
  - `download_sources([allarch] [novcs])`
  - `extract_sources()`
- Runtime selectors:
  - `get_source_fn` toggles between `get_all_sources_for_arch` and `get_all_sources`
  - `get_vcs` flag toggled by `novcs`
  - Protocol dispatch via `get_protocol` and function existence checks for `download_<proto>` / `extract_<proto>` with fallback to generic `download_file` / `extract_file`.

## Dependencies
- Requires helper functions from util imports and protocol modules.
- Uses environment paths/vars such as `SRCDEST` and PKGBUILD-derived source arrays.

## Integration Role
Core download/unpack gateway in makepkg flow, abstracting transport-specific behavior while preserving a generic fallback path.

## Risks
- Uses dynamic function invocation (`download_$proto`, `extract_$proto`); malformed protocol parsing or unexpected names can break dispatch.
- Relies on `pushd/popd` into `SRCDEST` for each source; path permission or race issues can surface in constrained environments.

## Study Notes
- Argument parsing loop intentionally strips recognized mode flags before execution.
