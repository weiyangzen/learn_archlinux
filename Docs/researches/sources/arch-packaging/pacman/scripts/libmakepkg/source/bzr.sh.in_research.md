# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source/bzr.sh.in

## Purpose
Implements Bazaar (`bzr`) source handling for makepkg: remote fetch/update, working-copy materialization into `$srcdir`, and conditional checksum generation for pinned revisions.

## Important symbols and config
- Guard: `LIBMAKEPKG_SOURCE_BZR_SH` prevents double sourcing.
- Library root: `MAKEPKG_LIBRARY` defaulting to `@libmakepkgdir@`.
- Imported helpers: `util/message.sh`, `util/pkgbuild.sh`.
- `download_bzr(netfile)`:
  - Honors optional `get_vcs` gate.
  - Normalizes URL (`bzr+` stripped except `bzr+ssh`).
  - Uses `bzr branch ... --no-tree --use-existing-dir` for initial mirror-like clone.
  - Uses `bzr pull` for update when `HOLDVER` is false.
- `extract_bzr(netfile)`:
  - Supports URI fragment `#revision=<rev>`; default `last:1`.
  - Creates/updates checkout in `$srcdir/<repo_dir>` via `bzr checkout` or `bzr pull` + `bzr clean-tree`.
- `calc_checksum_bzr(netfile, integ)`:
  - For `revision` fragment, exports tar stream and hashes with `${integ}sum`.
  - Otherwise returns `SKIP`.

## Dependencies
- External tools: `bzr`, `${integ}sum` (e.g., `sha256sum`).
- Runtime globals/helpers: `SRCDEST`, `srcdir`, `HOLDVER`, `get_url`, `get_filename`, `get_filepath`, `get_uri_fragment`, `dir_is_empty`, `cd_safe`, logging helpers.

## Integration role
One protocol backend in `libmakepkg/source`. It is called by higher-level source orchestration based on source URI scheme and fragment. Works with other VCS handlers (`git`, `hg`, `svn`, `fossil`) under a shared contract: `download_*`, `extract_*`, `calc_checksum_*`.

## Risks and edge cases
- `extract_bzr` sets `displaylocation="$url ..."` without defining `url` locally; low-impact (unused later) but indicates stale variable usage.
- Revision parsing supports only `revision=...`; any other fragment hard-fails.
- `calc_checksum_bzr` requires exact fragment semantics; unpinned or alternate refs become `SKIP`, reducing reproducibility guarantees.
- Update failures in `download_bzr` are warnings (offline-friendly but may hide stale source state).

## Study notes
- Pattern mirrors other VCS handlers: fetch cache in `$SRCDEST`, materialize working copy in `$srcdir`.
- Pipefail preservation/restoration in checksum path is deliberate to avoid leaking shell option changes.
