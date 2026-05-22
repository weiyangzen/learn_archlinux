# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source/hg.sh.in

## Purpose
Implements Mercurial (`hg`) source handling: clone/pull repository cache, materialize checkout in `$srcdir`, and optional checksum generation for pinned revisions/tags.

## Important symbols and config
- Guard: `LIBMAKEPKG_SOURCE_HG_SH`.
- Imports: `util/message.sh`, `util/pkgbuild.sh`.
- `download_hg(netfile)`:
  - Honors optional `get_vcs` gate.
  - Normalizes URL by removing `hg+` and fragment.
  - Uses `hg clone -U` for non-working cache clone.
  - Uses `hg pull` for updates when `HOLDVER` is false.
- `extract_hg(netfile)`:
  - Determines fragment from `#...`; default ref `default`, or `@` if repository supports it.
  - Supported fragment keys: `branch`, `revision`, `tag`.
  - Existing working copy path: `hg pull && hg update -C -r <ref>`.
  - Missing copy path: `hg clone -u <ref> <cache> <workdir>`.
- `calc_checksum_hg(netfile, integ)`:
  - For `tag`/`revision`, exports tar archive (`hg archive --type tar --rev`) and hashes stream.
  - Otherwise returns `SKIP`.

## Dependencies
- External tools: `hg`, `${integ}sum`.
- Runtime globals/helpers: `SRCDEST`, `srcdir`, `HOLDVER`, `get_url`, `get_filename`, `get_filepath`, `get_uri_fragment`, `dir_is_empty`, `cd_safe`.

## Integration role
Mercurial protocol adapter in makepkg source subsystem, following same download/extract/checksum contract as other VCS handlers.

## Risks and edge cases
- Fragment parser accepts only `branch|revision|tag`; anything else aborts.
- Update failures during download are warnings (offline-friendly but stale-cache risk).
- Unpinned/default refs lead to checksum `SKIP`.

## Study notes
- Uses non-working clone in cache and separate checkout clone in build dir, matching the module’s common architecture.
- Explicit `update -C` discards local working-copy modifications for deterministic builds.
