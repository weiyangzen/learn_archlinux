# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source/fossil.sh.in

## Purpose
Implements Fossil SCM source backend for makepkg: clone/pull repository database and open/update a working checkout in `$srcdir`.

## Important symbols and config
- Guard: `LIBMAKEPKG_SOURCE_FOSSIL_SH`.
- Imports: `util/error.sh`, `util/message.sh`, `util/pkgbuild.sh`.
- `download_fossil(netfile)`:
  - Honors `get_vcs` gate.
  - Repository DB path from `get_filepath` or `$SRCDEST/<filename>`.
  - Normalizes URL by removing `fossil+`, fragment, query.
  - Initial fetch: `fossil clone`.
  - Update path validates `fossil remote -R "$db"` matches expected URL; mismatch exits with `E_NOT_A_CLONE_OF`.
  - Pull failures warn (offline-tolerant).
- `extract_fossil(netfile)`:
  - Derives workdir name from DB basename without `.fossil` suffix.
  - Validates existing checkout via `.fslckout` and `fossil info` repository path.
  - Creates checkout using `fossil open ... --workdir` if missing.
  - Supports fragment refs: `branch`, `commit`, `tag`; default `tip`.
  - Applies ref via `fossil update`.

## Dependencies
- External tools: `fossil`, `awk`.
- Runtime globals/helpers: `SRCDEST`, `srcdir`, `HOLDVER`, `E_NOT_A_CLONE_OF`, `get_url`, `get_filename`, `get_filepath`, `get_uri_fragment`, `cd_safe`.

## Integration role
VCS protocol adapter for Fossil sources in makepkg’s source pipeline; consistent with other adapters in exposing `download_*` and `extract_*` phases.

## Risks and edge cases
- Repository identity check compares literal remote URL string; equivalent but differently formatted URLs can false-fail.
- Existing directory without valid Fossil metadata hard-fails to prevent clobbering.
- No checksum helper in this file; reproducibility for Fossil refs depends on broader makepkg behavior.

## Study notes
- Distinguishes immutable DB cache (`$SRCDEST/*.fossil`) from mutable checkout (`$srcdir/<dir>`).
- Strong safety checks prioritize repository provenance over convenience.
