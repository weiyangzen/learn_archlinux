# util.c Research

## Purpose
Large utility implementation for filesystem helpers, archive extraction, chroot command execution, cache/download directory management, checksum/hash operations, pattern matching, parsing helpers, and generic memory/file helpers.

## Important Symbols / Config
- Path/file helpers: `_alpm_makepath_mode`, `_alpm_copyfile`, `_alpm_get_fullpath`, `_alpm_access`.
- Archive operations: `_alpm_open_archive`, `_alpm_unpack_single`, `_alpm_unpack`, `_alpm_archive_fgets`.
- Chroot execution stack: `_alpm_run_chroot`, `_alpm_reset_signals`, pipe I/O helpers.
- Cache/download helpers: `_alpm_filecache_find`, `_alpm_filecache_setup`, `_alpm_download_dir_setup`, `_alpm_remove_temporary_download_dir`.
- Digest/checksum: `alpm_compute_md5sum`, `alpm_compute_sha256sum`, `_alpm_test_checksum`.
- Parsing/compare utilities: `_alpm_splitname`, `_alpm_hash_sdbm`, `_alpm_strtoofft`, `_alpm_parsedate`, `_alpm_fnmatch_patterns`.
- Allocation/error helpers: `_alpm_realloc`, `_alpm_greedy_grow`, `_alpm_read_file`, `_alpm_alloc_fail`.

## Dependencies
- `libarchive`; optional `openssl` or `nettle` for hashing; POSIX process/fs/signal/poll APIs; sandbox feature probe (`_alpm_use_sandbox`).

## Integration Role
Cross-cutting infrastructure used by almost every libalpm subsystem (transactions, downloads, scriptlets, package validation).

## Risks
- High centrality: regressions can impact broad behavior.
- Chroot and pipe/poll logic is concurrency/error-path sensitive.
- TMPDIR fallback check appears logically fragile (`stat(tmpdir)` condition), worth auditing.

## Study Notes
Treat this file as shared platform-abstraction glue. For debugging, identify which helper family is involved (archive/chroot/cache/hash/parsing) before tracing call chains.
