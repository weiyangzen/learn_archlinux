# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source/svn.sh.in

## Purpose
Implements Subversion (`svn`) source backend: checkout/update repository cache and copy working tree into `$srcdir`.

## Important symbols and config
- Guard: `LIBMAKEPKG_SOURCE_SVN_SH`.
- Imports: `util/message.sh`, `util/pkgbuild.sh`.
- `download_svn(netfile)`:
  - Honors optional `get_vcs` gate.
  - Parses optional fragment; only `revision=<rev>` is accepted (default `HEAD`).
  - Normalizes URL: strips `svn+` except `svn+ssh`, strips fragment.
  - Cache dir from `get_filepath` or `$SRCDEST/<filename>`.
  - Initial checkout: creates `$dir/.makepkg` and runs `svn checkout -r <ref> --config-dir "$dir/.makepkg"`.
  - Update path: `svn update -r <ref>` when `HOLDVER` is false; failures are warnings.
- `extract_svn(netfile)`:
  - Materializes source by `cp -au "$dir" "$srcdir"`.

## Dependencies
- External tools: `svn`, `cp`.
- Runtime globals/helpers: `SRCDEST`, `srcdir`, `HOLDVER`, `get_url`, `get_filename`, `get_filepath`, `dir_is_empty`, `cd_safe`.

## Integration role
Subversion protocol adapter in the makepkg source subsystem. Unlike Git/Hg/Bzr extractors, it reuses the checked-out directory by archival copy into build directory.

## Risks and edge cases
- Only `revision` fragment is supported; unsupported fragments are fatal.
- `cp -au` extraction preserves timestamps/attributes and skips newer files, which can leave stale content in some incremental scenarios.
- Update failures are non-fatal warnings, allowing offline builds but risking stale sources.

## Study notes
- Uses per-repo SVN config dir (`$dir/.makepkg`) to isolate runtime config from user defaults.
- Simpler extraction strategy than other VCS handlers (copy vs fresh checkout in `$srcdir`).
