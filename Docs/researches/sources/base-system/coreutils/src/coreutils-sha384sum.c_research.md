# Research: sources/base-system/coreutils/src/coreutils-sha384sum.c

Source group: `group-001157-fa7bce01062d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/src/comm.c`
- **Purpose:** Implements `comm`, a two-way merge/compare of *sorted* inputs with 3 output classes (only file1, only file2, both).
- **Important symbols/configuration:** `only_file_1/only_file_2/both` (column suppression), `check_input_order` (`--check-order`/`--nocheck-order`), `delim` (`-z`), `col_sep` (`--output-delimiter`), `total_option` (`--total`), `hard_LC_COLLATE`.
- **Dependencies:** `linebuffer` for streaming lines, `xmemcoll`/`memcmp2` for locale-aware vs bytewise ordering, `fadvise`, gnulib diagnostics/i18n helpers.
- **Integration role:** Standalone CLI main; central flow is `compare_files` with rotating 4-buffer history per input to support late order checks near EOF.
- **Risks:** Correctness depends on sorted input and locale collation behavior; order-check defaults are conditional (warn/fail only after unpairable lines unless forced), which can surprise users.
- **Study notes:** Good reference implementation of merge-join style streaming with minimal memory and deferred validation semantics.

## `sources/base-system/coreutils/src/copy-file-data.c`
- **Purpose:** Low-level byte/extents copy engine used by higher-level copy logic; handles sparse files, offloaded copy (`copy_file_range`), and hole preservation/creation.
- **Important symbols/configuration:** `sparse_copy`, `lseek_copy` (`SEEK_HOLE`/`SEEK_DATA` path), `infer_scantype` (`PLAIN/ZERO/LSEEK`), `punch_hole`, `create_hole`, `write_zeros`.
- **Dependencies:** `copy.h` types/options (`Sparse_type`, reflink mode, `copy_debug`), `full_write`, `ioblksize`, `buffer_lcm`, `fadvise`, kernel/file-system syscalls (`copy_file_range`, `fallocate`, `lseek`).
- **Integration role:** Exported `copy_file_data(...)` is called from `copy.c::copy_reg`; encapsulates performance heuristics and filesystem quirks.
- **Risks:** Subtle FS/kernel edge cases (unsupported offload, compressed files, procfs oddities, shrinking/growing files, `EFBIG` anomalies); sparse correctness depends on scan strategy and block-size heuristics.
- **Study notes:** Coreutils explicitly documents known kernel bugs in-code and downgrades to safe fallbacks aggressively.

## `sources/base-system/coreutils/src/copy.c`
- **Purpose:** Main library implementation for copying/moving/linking filesystem objects (regular files, dirs, symlinks, special files), with metadata/security preservation.
- **Important symbols/configuration:** `copy_internal` (central state machine), `copy_reg`, `same_file_ok`, `set_owner`, `set_process_security_ctx`/`set_file_security_ctx`, `copy_attr`, debug emitters.
- **Dependencies:** `copy.h` option matrix, `cp-hash` inode tracking, ACL/xattr/SELinux helpers, rename/link/symlink wrappers, time/perm ownership helpers, optional platform features (`fclonefileat`, `FICLONE`).
- **Integration role:** Shared backend for `cp`, `mv` fallback paths, and `install`; orchestrates rename-first semantics, backups, interactive behavior, link preservation, and recursive traversal.
- **Risks:** Very high branching complexity; many race windows are mitigated but not fully eliminable; behavior differs by platform capabilities and privilege model; preserving attributes can partially succeed by design.
- **Study notes:** Read `copy_internal` as phases: preflight/stat/safety checks → destination conflict resolution/backup → data/object creation → metadata/security finalization → rollback (`un_backup`) path.

## `sources/base-system/coreutils/src/copy.h`
- **Purpose:** Public interface and option schema for copy subsystem.
- **Important symbols/configuration:** Enums `Sparse_type`, `Reflink_type`, `Update_type`, `Interactive`, `Dereference_symlink`; large `struct cp_options`; `struct copy_debug`; `count_t`.
- **Dependencies:** `hash.h` (tracking tables), platform `struct stat`/`mode_t` usage through function signatures.
- **Integration role:** Contract between frontends (`cp.c`, `mv.c`, `install.c`) and backend (`copy.c`, `copy-file-data.c`).
- **Risks:** Option interactions are numerous; callers must initialize all fields consistently (comments explicitly warn this).
- **Study notes:** Best entry for understanding semantic knobs before diving into implementation.

## `sources/base-system/coreutils/src/coreutils-arch.c`
- **Purpose:** Single-binary wrapper mapping `arch` to `uname` implementation mode.
- **Important symbols/configuration:** Sets global `uname_mode = UNAME_ARCH`, then calls `single_binary_main_uname`.
- **Dependencies:** `uname.h` globals and single-binary dispatch convention.
- **Integration role:** Thin adapter used only in `--enable-single-binary` builds.
- **Risks:** Relies on shared mutable global mode; correctness depends on wrapper being invoked before target main.
- **Study notes:** Pattern repeated across other wrapper files.

## `sources/base-system/coreutils/src/coreutils-chgrp.c`
- **Purpose:** Single-binary wrapper mapping `chgrp` to `chown` engine mode.
- **Important symbols/configuration:** Sets `chown_mode = CHOWN_CHGRP`; calls `single_binary_main_chown`.
- **Dependencies:** `chown.h` global mode contract.
- **Integration role:** Reuses one implementation for multiple tool personalities.
- **Risks:** Same global-mode coupling as other wrappers.
- **Study notes:** Minimal glue; behavior lives in `chown` implementation.

## `sources/base-system/coreutils/src/coreutils-dir.c`
- **Purpose:** Single-binary wrapper mapping `dir` to `ls` mode.
- **Important symbols/configuration:** Sets `ls_mode = LS_MULTI_COL`; dispatches to `single_binary_main_ls`.
- **Dependencies:** `ls.h` mode globals.
- **Integration role:** Exposes traditional alias behavior (`dir`) inside multicall binary.
- **Risks:** Shared global mode assumptions.
- **Study notes:** Wrapper-only; no independent logic.

## `sources/base-system/coreutils/src/coreutils-md5sum.c`
- **Purpose:** Wrapper mapping `md5sum` to generic `cksum` frontend.
- **Important symbols/configuration:** Sets `cksum_algorithm = md5`; calls `single_binary_main_cksum`.
- **Dependencies:** `cksum.h` algorithm selector.
- **Integration role:** Consolidates checksum tools behind one engine in single-binary mode.
- **Risks:** Algorithm selection is global mutable state.
- **Study notes:** Same pattern used for SHA variants.

## `sources/base-system/coreutils/src/coreutils-sha1sum.c`
- **Purpose:** Wrapper for `sha1sum` via `cksum`.
- **Important symbols/configuration:** `cksum_algorithm = sha1`.
- **Dependencies:** `cksum.h`.
- **Integration role:** Single-binary dispatch alias.
- **Risks:** Global selector coupling.
- **Study notes:** No additional logic beyond mode switch.

## `sources/base-system/coreutils/src/coreutils-sha224sum.c`
- **Purpose:** Wrapper for `sha224sum` via `cksum`.
- **Important symbols/configuration:** `cksum_algorithm = sha224`.
- **Dependencies:** `cksum.h`.
- **Integration role:** Single-binary checksum alias.
- **Risks:** Same as other wrappers.
- **Study notes:** Trivial dispatcher.

## `sources/base-system/coreutils/src/coreutils-sha256sum.c`
- **Purpose:** Wrapper for `sha256sum` via `cksum`.
- **Important symbols/configuration:** `cksum_algorithm = sha256`.
- **Dependencies:** `cksum.h`.
- **Integration role:** Single-binary checksum alias.
- **Risks:** Same global-state pattern.
- **Study notes:** Trivial dispatcher.

## `sources/base-system/coreutils/src/coreutils-sha384sum.c`
- **Purpose:** Wrapper for `sha384sum` via `cksum`.
- **Important symbols/configuration:** `cksum_algorithm = sha384`.
- **Dependencies:** `cksum.h`.
- **Integration role:** Single-binary checksum alias.
- **Risks:** Same as peers.
- **Study notes:** Minimal file.

## `sources/base-system/coreutils/src/coreutils-sha512sum.c`
- **Purpose:** Wrapper for `sha512sum` via `cksum`.
- **Important symbols/configuration:** `cksum_algorithm = sha512`.
- **Dependencies:** `cksum.h`.
- **Integration role:** Single-binary checksum alias.
- **Risks:** Global algorithm mode reliance.
- **Study notes:** Minimal wrapper.

## `sources/base-system/coreutils/src/coreutils-vdir.c`
- **Purpose:** Wrapper mapping `vdir` to `ls` long-format mode.
- **Important symbols/configuration:** Sets `ls_mode = LS_LONG_FORMAT`.
- **Dependencies:** `ls.h`.
- **Integration role:** Exposes `vdir` personality in multicall binary.
- **Risks:** Shared global mode state.
- **Study notes:** Symmetric with `coreutils-dir.c`.

## `sources/base-system/coreutils/src/coreutils.c`
- **Purpose:** Multicall entrypoint (`coreutils`) that dispatches to tool-specific mains by `argv[0]` or `--coreutils-prog=*`.
- **Important symbols/configuration:** `launch_program`, macro-expanded tool map from `coreutils.h`, special handling for `install`→`ginstall`, `--coreutils-prog` and `--coreutils-prog-shebang`.
- **Dependencies:** Generated `coreutils.h` program table, optional `prctl` (`PR_SET_NAME`, `PR_SET_MM_ARG_START`), coreutils i18n/help framework.
- **Integration role:** Runtime mux for single-binary builds; fallback help/version behavior when called as `coreutils`.
- **Risks:** Dispatch depends on exact program-name strings; shebang mode rewrites `argv`; unknown-program path intentionally errors when not invoked as bare `coreutils`.
- **Study notes:** Key file for understanding single-binary UX and alias mapping.

## `sources/base-system/coreutils/src/cp-hash.c`
- **Purpose:** Tracks source `(dev,ino)` to destination name mappings for link-preservation and self-clobber protection during copy/move.
- **Important symbols/configuration:** `Src_to_dest`, global `src_to_dest` hash table, API `hash_init`, `remember_copied`, `src_to_dest_lookup`, `forget_created`.
- **Dependencies:** gnulib hash table, inode comparison macros (`PSAME_INODE`), memory alloc helpers.
- **Integration role:** Used by `copy.c` for hard-link reconstruction and cycle/self-copy safeguards.
- **Risks:** Global mutable table state; correctness tied to lifecycle management and consistent `forget_created` on failures.
- **Study notes:** Simple key-value layer but operationally critical for correctness in recursive/link-preserving paths.

## `sources/base-system/coreutils/src/cp-hash.h`
- **Purpose:** Public declarations for `cp-hash.c`.
- **Important symbols/configuration:** Function prototypes for init/lookup/remember/forget.
- **Dependencies:** Uses `ino_t`/`dev_t` types from includers.
- **Integration role:** Shared contract with `copy.c`/`cp.c`.
- **Risks:** Minimal; thin header only.
- **Study notes:** No policy here, only API surface.

## `sources/base-system/coreutils/src/cp.c`
- **Purpose:** CLI frontend for `cp`; parses options, builds `cp_options`, orchestrates per-operand copy flow and `--parents` path handling.
- **Important symbols/configuration:** `cp_option_init`, `decode_preserve_arg`, `do_copy`, `make_dir_parents_private`, `re_protect`; long options include sparse/reflink/update/security-context modes.
- **Dependencies:** Backend `copy(...)`, hash trackers (`cp-hash`), backup/version parsing, SELinux label APIs, ACL/time helpers, target-directory helpers.
- **Integration role:** Converts user intent into backend-neutral option matrix; handles command-line compatibility details and diagnostics.
- **Risks:** Complex option interaction matrix (`-a`, `-Z`, `--preserve*`, `--update`, `--backup`, reflink/sparse constraints); behavior changes by SELinux/xattr build/runtime support.
- **Study notes:** Start from `main` option processing, then inspect post-parse normalization before `do_copy`; many semantics are enforced here before backend runs.

## `sources/base-system/coreutils/src/csplit.c`
- **Purpose:** Implements `csplit`: split input by line-number and regex patterns, with optional repetition and output file formatting controls.
- **Important symbols/configuration:** `control` pattern records (regex/offset/repeat/ignore), buffered line store (`buffer_record` + linked `line` nodes), pattern parser (`parse_patterns`), split engine (`process_regexp`, `process_line_count`, `split_file`).
- **Dependencies:** regex engine (`re_compile_pattern`, `re_search`), safe I/O (`safe_read`, `fd_reopen`), signal handling (`term-sig`) for cleanup, numeric parsers (`xstrto*`, `xdectoint`).
- **Integration role:** Standalone utility with robust cleanup semantics (delete outputs on failure unless `--keep-files`), supports stdin and many naming/count controls.
- **Risks:** Memory growth for very long/no-newline inputs; regex/offset edge cases can trigger fatal cleanup; async-signal-safety is noted as best-effort for filename generation/delete paths.
- **Study notes:** Internals prioritize incremental reading and line-addressability across buffers, enabling forward/backward pattern offsets without loading whole file.

