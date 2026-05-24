# Research: sources/base-system/libarchive/examples/tarfilter.c

Source group: `group-003622-e8bb184afbc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/examples/tarfilter.c`

- **Purpose:** Stream filter example: read any libarchive-supported archive from `stdin`, emit an uncompressed `ustar` archive to `stdout`, transforming metadata on the fly.
- **Important symbols/configuration:**
  - `die(fmt, ...)`: fatal error helper, prints to `stderr` and exits.
  - `archive_read_support_filter_all()` + `archive_read_support_format_all()`: broad input auto-detection.
  - `archive_write_set_compression_none()` + `archive_write_set_format_ustar()`: fixed output format (plain ustar).
  - Entry policy:
    - keep only regular files (`S_ISREG`),
    - force ownership to `uid=0,gid=0` and names `root/wheel`,
    - force mode to `0744` while stripping special bits: `(m & ~07777) | 0744`.
- **Dependencies:** `libarchive` runtime APIs; build comment shows linkage with `-larchive -lz -lbz2` for compression backends.
- **Integration role:** Canonical template for archive transformation pipelines (format conversion, metadata normalization, selective include/exclude) using read-header / write-header / stream-data loops.
- **Risks/limitations:**
  - Hardcoded group name `"wheel"` is platform/convention-specific.
  - Non-regular entries (dirs, symlinks, device nodes, metadata-only entries) are silently skipped.
  - One-shot fatal behavior (`die`) makes it unsuitable as-is for long-running batch jobs.
  - Uses older compression API (`archive_write_set_compression_none`), relevant for compatibility discussions.
- **Study notes:**
  - Uses `archive_read_open_fd(..., 10240)` and `archive_read_data()` buffered copy (`8192` bytes).
  - Good example of where to insert custom per-entry policy before `archive_write_header()`.

### FILE: `sources/base-system/libarchive/examples/untar.c`

- **Purpose:** Minimal tar lister/extractor optimized for small static binary size, with deliberate avoidance of heavier libc features.
- **Important symbols/configuration:**
  - CLI parser (manual, no `getopt`) supports `-t`, `-x`, `-v`, `-p`, `-f`.
  - Default extract flags: `ARCHIVE_EXTRACT_TIME`; `-p` adds `ARCHIVE_EXTRACT_PERM | ARCHIVE_EXTRACT_ACL | ARCHIVE_EXTRACT_FFLAGS`.
  - `extract(filename, do_extract, flags)`:
    - reader: `archive_read_new()` + `archive_read_support_format_tar()` (tar-only),
    - writer: `archive_write_disk_new()` + `archive_write_disk_set_options(flags)`.
  - `copy_data()` uses block API (`archive_read_data_block` / `archive_write_data_block`) with version-gated offset type (`int64_t` vs `off_t`).
  - Logging/error helpers (`msg`, `errmsg`, `warn`, `fail`) use `write()` instead of stdio formatting.
- **Dependencies:** `libarchive`, POSIX syscalls (`write`, `exit`, file/stat headers), conditional compile on `ARCHIVE_VERSION_NUMBER`.
- **Integration role:** Reference implementation for embedded/static environments needing basic tar list/extract behavior with tight size constraints.
- **Risks/limitations:**
  - Format support is intentionally narrow (tar only; no gzip/bzip enabled).
  - Extraction safety posture depends on libarchive defaults; no explicit secure-extract flags are set here.
  - `extract()` calls `exit(0)` directly, reducing composability/reusability as a library-like routine.
  - Manual option parsing is compact but less robust than standard parsers for edge cases.
- **Study notes:**
  - `filename == "-"` maps to `NULL` to read from `stdin`.
  - Comments provide practical binary-size tradeoffs (e.g., uname/gname lookup and decompressor costs).

