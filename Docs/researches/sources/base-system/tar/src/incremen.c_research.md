# Research: sources/base-system/tar/src/incremen.c

Source group: `group-009195-d6a3ee5e4aed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/tar/src/incremen.c`
- **Purpose:** Implements GNU tar incremental snapshot logic: directory state tracking during create/update, snapshot read/write (formats 0/1/2), rename encoding, and purge behavior during incremental restore.
- **Important symbols/configuration:** `struct directory`, `struct dumpdir`, flags `DIRF_*`, child policy `NO_CHILDREN/CHANGED_CHILDREN/ALL_CHILDREN`; snapshot version constant `TAR_INCREMENTAL_VERSION=2`; parser/writer entry points `read_directory_file`, `write_directory_file`; traversal core `scan_directory` + `procdir`; rename encoding via `R/T/X` records and `append_incremental_renames`.
- **Dependencies:** Heavy use of shared tar globals/options from `common.h` (`listed_incremental_option`, `one_file_system_option`, date filters, exclusion tags, recursion flags), hash tables (`hash.h`), path normalization from `misc.c`, name traversal helpers, and archive block I/O for dumpdir members.
- **Integration role:** Central bridge between filesystem scan and persisted incremental DB; feeds directory-content templates used in archive metadata and restore-time purge decisions.
- **Risks:** Complex global mutable state (`dirhead`, hash tables) and flag interactions; NFS device/inode heuristics can misclassify renames; multiple legacy snapshot formats increase parser edge cases; rename-chain/cycle handling is subtle and easy to regress.
- **Study notes:** Track lifecycle: `read_directory_file` → `collect/scan` (`procdir`, `makedumpdir`) → `append_incremental_renames` → `write_directory_file`; separately study restore path `is_dumpdir`/`purge_directory`.

## `sources/base-system/tar/src/list.c`
- **Purpose:** Archive read/list engine: reads headers, validates checksums, decodes metadata, applies name/time filters, transforms names, prints listings, and skips member payloads.
- **Important symbols/configuration:** Global header state (`current_header`, `current_format`, long-name/link buffers); control loop `read_and`; header parser `read_header`; decoder `decode_header`; numeric decoder `from_header`; checksum checker `tar_checksum`; listing path `list_archive`/`print_header`.
- **Dependencies:** Uses name matching/exclusion (`names.c`), sparse handlers (`sparse.c`), xheader processing, incremental dumpdir support (`is_dumpdir`, `list_dumpdir`), and archive block cursor primitives.
- **Integration role:** Front door for all read-side operations (`-t`, extract, compare): normalizes raw tar blocks into `tar_stat_info` consumed by higher-level command actions.
- **Risks:** Many format branches (V7/USTAR/GNU/STAR/POSIX + extensions) and compatibility quirks; duplicate/early mtime parsing noted in comments; long-name/global-header state must stay consistent across error paths.
- **Study notes:** Good reading order: `read_and` → `read_header` state machine → `decode_header` → `from_header`; then inspect print path (`simple_print_header`) and skip path (`skim_member`).

## `sources/base-system/tar/src/map.c`
- **Purpose:** Implements UID/GID remapping from external map files for archive creation/extraction metadata rewriting.
- **Important symbols/configuration:** `struct mapentry`; parser `map_read`; ID parser `parse_id`; translation APIs `owner_map_translate`, `group_map_translate`; fallback options `owner_option/group_option` and `owner_name_option/group_name_option`.
- **Dependencies:** `wordsplit` for line tokenization, libc account DB (`getpwnam`, `getgrnam`), hash table lookups.
- **Integration role:** Optional policy layer applied when writing ownership fields, allowing deterministic ID/name rewrites across systems.
- **Risks:** Map grammar is compact but easy to misuse (`+id`, `name:id`, etc.); duplicate keys rely on hash behavior; parser accumulates non-fatal line errors then aborts overall with `paxfatal`.
- **Study notes:** Verify expected map syntax and precedence (map hit vs command-line override fallbacks) before modifying behavior.

## `sources/base-system/tar/src/misc.c`
- **Purpose:** Shared utility layer: string/path normalization, integer/time encode/decode, safe-ish file removal/backup helpers, virtual `-C` directory model, fd-base caching, and diagnostic wrappers.
- **Important symbols/configuration:** Path helpers (`normalize_filename_x`, `normalize_filename`, `replace_prefix`), integer conversion (`stoint`, `sysinttostr`), time conversion (`decode_timespec`, `code_timespec`), virtual cwd (`chdir_arg`, `chdir_do`, `tar_getcdpath`), fd resolution (`fdbase`, `fdbase1`, cache), recursive delete (`remove_any_file`), directory listing (`tar_savedir`).
- **Dependencies:** Many gnulib primitives, openat/fstatat-style APIs, global tar options (`ignore_failed_read_option`, `open_searchdir_how`, etc.).
- **Integration role:** Core substrate used by almost every other file for consistent path handling, diagnostics, filesystem ops, and relative-path safety.
- **Risks:** Not truly canonical path normalization (explicitly documented) can permit duplicate logical paths; cache invalidation (`fdbase_clear`) is correctness-critical after rename/remove; recursive delete and backup paths are high-impact failure points.
- **Study notes:** Treat virtual cwd + `fdbase` as foundational model for all path-based security/correctness work.

## `sources/base-system/tar/src/names.c`
- **Purpose:** Name/selection pipeline: parses file-selection options, ingests command-line and `-T` inputs, applies include/exclude semantics, tracks matches, expands directory hierarchies, and sorts/deduplicates for create/incremental modes.
- **Important symbols/configuration:** Option parser (`names_argp`, `names_parse_opt`), staged element queue (`struct name_elt` with `NELT_*`), wildcard/anchoring flags, `name_gather`, `name_match`, `collect_and_sort_names`, unmatched reporting (`names_notfound`), recursion/exclusion tag integration.
- **Dependencies:** `fnmatch`, exclusion engine (`add_exclude*`, `excluded_name` family), directory scanner (`scan_directory` from `incremen.c`), path normalization (`normalize_filename`), `wordsplit` for option lines from `-T`.
- **Integration role:** Governs what files are considered throughout tar operations; also orchestrates incremental pre-scan population of directory trees.
- **Risks:** Mixed positional options and names are complex (unconsumed-option warnings); same-order streaming mode changes semantics/state; matching has acknowledged O(N^2) behavior; recursive `-T` inclusion loop prevention depends on inode tracking.
- **Study notes:** Separate mental models for `same_order_option` vs normal mode; then map how option elements are consumed relative to name elements.

## `sources/base-system/tar/src/sparse.c`
- **Purpose:** Sparse file support across create/extract/compare, including sparse map detection and format-specific encoding/decoding (oldgnu, star, pax).
- **Important symbols/configuration:** `struct tar_sparse_file` + `tar_sparse_optab` virtual dispatch; scan methods (`sparse_scan_file_raw`, `..._seek`, whole-sparse fast path); format handlers (`oldgnu_*`, `star_*`, `pax_*`); public APIs `sparse_dump_file`, `sparse_extract_file`, `sparse_diff_file`, `sparse_skim_file`.
- **Dependencies:** Archive block reader/writer interfaces, `tar_stat_info` sparse map fields, global format selection and sparse version options.
- **Integration role:** Encapsulates sparse-specific data path so generic list/extract logic can delegate member-body handling.
- **Risks:** Format interoperability and malformed map handling are delicate; SEEK_HOLE behavior varies by FS and has fallback heuristics; overflow/size validation paths are critical for safety; non-seekable extraction relies on zero-dumping correctness.
- **Study notes:** Best traced by lifecycle: detect sparse → build/decode map → emit/read sparse header/map blocks → region dump/extract/diff loops.

## `sources/base-system/tar/src/suffix.c`
- **Purpose:** Maps archive filename suffixes to compression programs and supports stripping compression-related suffixes.
- **Important symbols/configuration:** `compression_suffixes[]` table (`.gz/.xz/.zst/...` plus tar variants), `set_compression_program_by_suffix`, `strip_compression_suffix`.
- **Dependencies:** Compile-time compressor program macros from `common.h`.
- **Integration role:** Convenience/auto-detection layer used when compression program is inferred from archive name.
- **Risks:** Pure suffix heuristic (no content sniffing); unknown suffix fallback may surprise users unless warnings are enabled.
- **Study notes:** Behavior intentionally simple and table-driven; extending support is low-risk if table and docs stay aligned.

## `sources/base-system/tar/src/system.c`
- **Purpose:** OS-dependent runtime layer: archive device/seeking checks, compression/decompression subprocess pipelines, child/wait management, shell/script execution, and environment export for hook scripts.
- **Important symbols/configuration:** `sys_child_open_for_compress`, `sys_child_open_for_uncompress`, `sys_wait_for_child`, `sys_exec_command`, `sys_exec_info_script`, `sys_exec_checkpoint_script`, `sys_exec_setmtime_script`; `mtioseek`/`mtioseekable_archive`; POSIX vs `!HAVE_WAITPID` split.
- **Dependencies:** rmt APIs, privilege helpers (`priv_set_restore_linkdir`), `wordsplit` for decompressor command parsing, `parse-datetime`, process/signals/pipes/poll.
- **Integration role:** Connects tar core logic to platform I/O/process primitives and external helper scripts/programs.
- **Risks:** Multi-process pipe choreography is complex; signal/EOF handling around compressors is subtle; remote archive + reblocking paths are failure-prone; `sys_exec_setmtime_script` output handling is sensitive (buffer/accounting path deserves close review).
- **Study notes:** Read as two layers: platform abstraction helpers first, then compress/decompress fork topology, then script-exec environment contracts.

