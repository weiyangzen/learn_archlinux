# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source/file.sh.in

## Purpose
Handles non-VCS source files: downloading through protocol-specific client commands, extraction/decompression into `$srcdir`, and checksum calculation.

## Important symbols and config
- Guard: `LIBMAKEPKG_SOURCE_FILE_SH`.
- Imported helpers: `util/message.sh`, `util/pkgbuild.sh`.
- `download_file(netfile)`:
  - If `get_filepath` resolves an existing local file, reports found and returns.
  - Resolves protocol with `get_protocol` and download command via `get_downloadclient`.
  - Supports `%o` (output temp file) and `%u` (URL token) substitution in client command.
  - Special-cases `scp://` URL normalization.
  - Executes downloader, removes empty temp output on failure, then moves temp output to final filename in `$SRCDEST`.
- `extract_file(netfile)`:
  - Symlinks source from resolved path into `$srcdir`.
  - Skips files listed in `noextract`.
  - Detects MIME type with `@FILECMD@ -bizL` and chooses extractor (`bsdtar`, `gzip`, `bzip2`, `xz`, `zstd`).
  - Uses `bsdtar -tf` fallback probing for unknown MIME cases.
  - On success under root (`EUID==0`), recursively `chown -R 0:0 "$srcdir"`.
- `calc_checksum_file(netfile, integ)`:
  - Hashes resolved file using `${integ}sum`; prints `NOT FOUND` to stderr if unresolved.

## Dependencies
- External tools: selected downloader (`curl`/`wget`/etc via config), `@FILECMD@`, `bsdtar`, `gzip`, `bzip2`, `xz`, `zstd`, `${integ}sum`, `ln`, `mv`.
- Runtime globals/helpers: `SRCDEST`, `srcdir`, `noextract`, `get_protocol`, `get_downloadclient`, `get_filename`, `get_url`, `get_filepath`, `in_array`.

## Integration role
Default source backend for ordinary archives and files, complementing VCS-specific handlers. Provides extraction behavior relied on by most PKGBUILD `source=()` entries.

## Risks and edge cases
- Command template substitution (`%u`, `%o`) depends on trusted `get_downloadclient` config; malformed templates can break downloads.
- MIME + extension gating for gzip/bzip/xz/zst intentionally avoids false extraction but may skip atypical files.
- Root-mode recursive `chown` can be expensive on large source trees.
- Symlink-based staging means downstream operations depend on source path stability.

## Study notes
- Separation between download and extract is strict: download caches into `$SRCDEST`; extract operates in `$srcdir`.
- `bsdtar` fallback probing is important for extension-agnostic archive support.
