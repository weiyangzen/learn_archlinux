## File: `sources/base-system/tar/ChangeLog.CVS` (chunk `d353a2e298f2-00002-of-00002`)

### Purpose
Historical maintenance log for GNU tar (mostly 1997–1999) documenting behavior changes, portability fixes, security hardening, option semantics, and build-system evolution. This chunk is a chronological record of why code changed across `src/`, `lib/`, `m4/`, `doc/`, and tests.

### Important symbols / configuration surfaced in this chunk
- CLI/behavior options:
  - `--overwrite` added and wired through extraction logic.
  - `--absolute-names` behavior tightened around `..` path components.
  - `--atime`, `--no-same-owner`, `--no-same-permissions`, `-I/--bzip2` evolution.
- Central API/diagnostic symbols in headers:
  - `fatal_exit`, `apply_delayed_set_stat`, `old_files_option` (replacing older toggles), many `*_error` / `*_warn` helpers.
  - Widespread adoption of quoting helpers (`quote`, `quote_n`, `quotearg`).
- Type/portability infrastructure:
  - Extensive migration to `off_t`, `size_t`, `ssize_t`, `uintmax_t`, `TYPE_MAXIMUM/MINIMUM`.
  - `system.h` compatibility macros for mode bits, open flags, stdio fds, ctype wrappers, large-file behavior.
- Archive encoding/parsing:
  - Base-256 handling, checksum parsing robustness, header field conversion helpers (`*_to_chars`, `*_from_header` renames).

### Dependencies and external/tooling changes
- Autotools/m4 churn: `configure.in`, many new/updated `m4/*.m4` probes (largefile, fnmatch, signedchar, getline, xstrtoumax, etc.).
- Texinfo/doc toolchain updates (texinfo 4.0 notes).
- Library imports/syncs from GNU ecosystem (`fnmatch`, `getopt`, `getdate`, gettext-related files).
- New helper libs/files for safe I/O and path/exclude handling (`safe-read`, `exclude`, `basename`, `xstrto*` family).

### Integration role in the repo
- Acts as the authoritative rationale layer for old tar codepaths:
  - Extraction safety model (`..` rejection, overwrite semantics, `O_EXCL` vs `O_TRUNC`, directory stat timing).
  - Incremental backup semantics (`incremen.c`, name collection/chdir handling).
  - Remote tape and archive I/O behavior (`rmt.c`, `rtapelib.c`, `buffer.c`).
- Useful for tracing when/why semantics changed before inspecting current source implementations.

### Risks / caveats when using this chunk
- Not executable truth: records intent and edits, but final behavior must be verified in current source at corresponding revision.
- Mid-entry chunk start means first listed edits are context-continuation from earlier bytes.
- Terminology/options may have changed later; this chunk is historical and version-specific.
- Large density of portability workarounds (AIX/HP-UX/QNX/etc.) can be misread as universally relevant today.

### Study notes
- High-value subsystems to cross-read next:
  - `src/extract.c`, `src/create.c`, `src/list.c`, `src/incremen.c`, `src/common.h`, `src/system.h`.
- For security/history analysis, prioritize entries about:
  - path traversal (`..`), overwrite/open flags, delayed stat application, sparse-file handling.
- For build/portability analysis, map dated `configure.in` and `m4/` changes to current build scripts to identify retained vs obsolete compatibility logic.
