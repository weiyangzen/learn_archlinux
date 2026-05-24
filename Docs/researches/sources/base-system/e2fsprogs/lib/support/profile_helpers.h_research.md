# Research: sources/base-system/e2fsprogs/lib/support/profile_helpers.h

Source group: `group-001541-b4ffbd5b7938`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/lib/support/Android.bp`
- **Purpose:** Soong build definitions for support/quota/profile-related libraries in Android builds.
- **Important symbols/config:** `cc_library` `libext2_quota`, `cc_library_shared` `libext2_profile`, `cc_library` `libext2_support`; broad availability flags (`host_supported`, `vendor_available`, `recovery_available`, etc.); `unique_host_soname`; Windows target enabled for `libext2_quota`.
- **Dependencies:** Links to `libext2fs`, `libext2_blkid`, `libext2_com_err`; exports `libext2-headers`.
- **Integration role:** Android-specific split of support code into runtime-consumable shared/static units.
- **Risks/study notes:** Source lists differ from autotools Makefile (intentional packaging split); keep parity checks when adding new support sources.

## `sources/base-system/e2fsprogs/lib/support/Makefile.in`
- **Purpose:** Autotools build script for non-Android builds of `libsupport` and profile artifacts.
- **Important symbols/config:** `OBJS`, `SRCS`, `COMPILE_ET` rule (`prof_err.et` → `prof_err.c/.h`), debug test targets (`test_profile`, `test_cstring`, `test_thread`), generated dependency block.
- **Dependencies:** Pulls shared project config via `@MCONFIG@`, library macros via `@MAKEFILE_LIBRARY@` / `@MAKEFILE_PROFILE@`.
- **Integration role:** Canonical upstream build path; includes files not present in Android packaging (e.g., `argv_parse.c`, `print_fs_flags.c`, `thread.c`, `bthread.c`).
- **Risks/study notes:** Dual build systems can drift; dependency footer is large/manual-looking and easy to stale.

## `sources/base-system/e2fsprogs/lib/support/argv_parse.c`
- **Purpose:** Parses one input string into `argc/argv` with quote/backslash handling.
- **Important symbols/config:** FSM states `STATE_WHITESPACE`, `STATE_TOKEN`, `STATE_QUOTED`; APIs `argv_parse`, `argv_free`.
- **Dependencies:** libc (`ctype`, `string`, `malloc/realloc/free`), `argv_parse.h`.
- **Integration role:** Used by debug/profile tooling for command-style tokenization.
- **Risks/study notes:** Mutates escape sequences in a copied buffer only (safe for `in_buf`); if caller omits `ret_argv`, allocations are leaked; no single-quote semantics.

## `sources/base-system/e2fsprogs/lib/support/argv_parse.h`
- **Purpose:** Public API for argv parsing/freeing helpers.
- **Important symbols/config:** `argv_parse(char*, int*, char***)`, `argv_free(char**)`.
- **Dependencies:** None beyond C ABI.
- **Integration role:** Lightweight contract for consumers like profile debug program.
- **Risks/study notes:** Ownership model is implicit; caller must free with `argv_free`.

## `sources/base-system/e2fsprogs/lib/support/bthread.c`
- **Purpose:** Periodic background-thread utility (create/start/cancel/stop/destroy).
- **Important symbols/config:** `struct bthread`, states `BT_WAITING/RUNNING/CANCELLED`, callback type `bthread_fn_t`, `period` seconds.
- **Dependencies:** `pthread` APIs, `support/bthread.h`, guarded by `#ifdef HAVE_PTHREAD`.
- **Integration role:** Reusable periodic worker primitive in threaded builds.
- **Risks/study notes:** Uses `CLOCK_REALTIME` timed waits (clock-jump sensitive); callback runs unlocked (good for avoiding lock inversion), but shared `data` must be externally synchronized.

## `sources/base-system/e2fsprogs/lib/support/bthread.h`
- **Purpose:** Interface for background thread manager.
- **Important symbols/config:** Opaque `struct bthread`; lifecycle/control APIs.
- **Dependencies:** None explicit; relies on pthread-enabled implementation.
- **Integration role:** Encapsulates periodic thread scheduling behind stable API.
- **Risks/study notes:** Header offers no thread-safety guarantees for `data`; caller must design safe ownership.

## `sources/base-system/e2fsprogs/lib/support/common.h`
- **Purpose:** Shared quota-support utility macros/types.
- **Important symbols/config:** `log_err`, `log_debug` (gated by `DEBUG_QUOTA`), compatibility fallback for `__attribute__`.
- **Dependencies:** `ext2_types.h` via flat or namespaced include mode.
- **Integration role:** Centralizes lightweight logging/debug behavior across quota files.
- **Risks/study notes:** Logging macros write to `stderr` directly; no rate limiting or structured context beyond file/line/function.

## `sources/base-system/e2fsprogs/lib/support/cstring.c`
- **Purpose:** Parse C-style escape sequences and print strings with C escaping.
- **Important symbols/config:** `parse_c_string`, `print_c_string`; supports octal and `\xNN`.
- **Dependencies:** libc stdio/ctype/string; `cstring.h`.
- **Integration role:** Utility for profile/debug text handling.
- **Risks/study notes:** In-place parse stops at first `"`; invalid/partial hex escapes degrade to literal-ish behavior (`x` path), which is permissive not strict.

## `sources/base-system/e2fsprogs/lib/support/cstring.h`
- **Purpose:** Declarations for C-string parse/print utilities.
- **Important symbols/config:** `parse_c_string`, `print_c_string`.
- **Dependencies:** `FILE*` type expectation from stdio in includers.
- **Integration role:** Small helper API used by support/debug code.
- **Risks/study notes:** No explicit const/size contract docs in header comments.

## `sources/base-system/e2fsprogs/lib/support/devname.c`
- **Purpose:** Resolve user token/path into actual device path using blkid semantics.
- **Important symbols/config:** `get_devname(cache, token, value)`, collision warning path.
- **Dependencies:** `blkid_get_devname`, `access`, `strdup`, i18n macro `_()`.
- **Integration role:** Safer device-name resolution for CLI tooling.
- **Risks/study notes:** Collision logic prefers blkid tag match over existing file path by design; callers must free returned string.

## `sources/base-system/e2fsprogs/lib/support/devname.h`
- **Purpose:** Public declaration for device-name resolver.
- **Important symbols/config:** `get_devname`.
- **Dependencies:** `blkid/blkid.h`.
- **Integration role:** Bridges support code with blkid cache-based lookup.
- **Risks/study notes:** API returns heap string or NULL; ownership is caller-side.

## `sources/base-system/e2fsprogs/lib/support/dict.c`
- **Purpose:** Modified Kazlib red-black-tree dictionary implementation.
- **Important symbols/config:** Core ops `dict_init`, `dict_lookup`, `dict_insert`, traversal (`dict_first/next/prev`), allocator hooks; many optional features under `E2FSCK_NOTUSED`.
- **Dependencies:** `dict.h`, libc allocation/assert; compile-time debug toggles (`DICT_NODEBUG`).
- **Integration role:** In-memory indexed container used by quota accounting (ID → `dquot`).
- **Risks/study notes:** Manual memory lifecycle with customizable allocators; many API declarations exist but large subsets may be compiled out (`E2FSCK_NOTUSED`), so linkage expectations must match build flags.

## `sources/base-system/e2fsprogs/lib/support/dict.h`
- **Purpose:** Public dictionary ADT API and structures/macros.
- **Important symbols/config:** `dict_t`, `dnode_t`, comparator signature with `cmp_ctx`, macro fast-paths (`dict_count`, etc.) when implementation-visible.
- **Dependencies:** `limits.h`; optional `KAZLIB_*` debug controls.
- **Integration role:** ABI contract for red-black-tree container used across support code.
- **Risks/study notes:** Header exposes many functions that may be conditionally absent in `dict.c`; consumers should use only supported subset in this repo build.

## `sources/base-system/e2fsprogs/lib/support/dqblk_v2.h`
- **Purpose:** V2 quota-format in-memory metadata declarations.
- **Important symbols/config:** `v2_mem_dqinfo`, `v2_mem_dqblk`, extern `quotafile_ops_2`.
- **Dependencies:** `quotaio_tree.h`.
- **Integration role:** Shared type glue between generic quota layer and V2 backend.
- **Risks/study notes:** Forward declaration reliance (`struct quotafile_ops`) means include ordering matters.

## `sources/base-system/e2fsprogs/lib/support/mkquota.c`
- **Purpose:** High-level quota context, usage computation, quota-file write/read/compare helpers.
- **Important symbols/config:** `quota_init_context`, `quota_compute_usage`, `quota_write_inode`, `quota_compare_and_update`, `parse_quota_opts`; dictionary keyed by qid.
- **Dependencies:** ext2fs inode/bitmap APIs, quotaio/quota-tree backends, `dict`, logging in `common.h`.
- **Integration role:** Main orchestration layer connecting filesystem scan results to on-disk quota inode updates.
- **Risks/study notes:** Mixed allocation paths (`ext2fs_get_mem` + `malloc/free`) require careful pairing; consistency warnings are best-effort and not transactional.

## `sources/base-system/e2fsprogs/lib/support/nls-enable.h`
- **Purpose:** i18n macro shim enabling/disabling gettext usage.
- **Important symbols/config:** `_`, `N_`, `P_`, `LOCALEDIR`, `NLS_CAT_NAME`.
- **Dependencies:** `libintl.h`/`locale.h` when `ENABLE_NLS && !DEBUGFS`.
- **Integration role:** Uniform translation macro layer across support utilities.
- **Risks/study notes:** Build-time flags materially change runtime message paths; ensure consistent NLS config across targets.

## `sources/base-system/e2fsprogs/lib/support/parse_qtype.c`
- **Purpose:** Parse textual quota type list into bitmask.
- **Important symbols/config:** `parse_quota_types`; accepts `usr/grp/prj` and `*quota` aliases; supports negation with `^`; delimiters `:` and `,`.
- **Dependencies:** `quotaio.h`, libc tokenization (`strtok_r`).
- **Integration role:** CLI/options parsing entry point for selecting quota domains.
- **Risks/study notes:** Allocates `err_token` on invalid input (caller must free); parser is destructive over internal copy only.

## `sources/base-system/e2fsprogs/lib/support/plausible.c`
- **Purpose:** Heuristic safety check for target device/file before mkfs/tune operations.
- **Important symbols/config:** `check_plausibility` with flags (`CHECK_BLOCK_DEV`, `CREATE_FILE`, `CHECK_FS_EXIST`, etc.); optional `libmagic` and blkid probing.
- **Dependencies:** ext2fs open/stat wrappers, blkid old/new APIs, optional `dlopen`/`magic`.
- **Integration role:** Frontline guard against accidentally formatting wrong targets.
- **Risks/study notes:** Contains `exit(1)` on several errors (library-like code with process-terminating behavior); heuristics depend on optional libs and may vary per platform.

## `sources/base-system/e2fsprogs/lib/support/plausible.h`
- **Purpose:** Public flag/API definitions for plausibility checks.
- **Important symbols/config:** flag constants and `check_plausibility`.
- **Dependencies:** None heavy.
- **Integration role:** Used by mkfs/tune callers to gate destructive actions.
- **Risks/study notes:** `QUIET_CHECK` is defined but not used in shown implementation, suggesting potential stale API surface.

## `sources/base-system/e2fsprogs/lib/support/print_fs_flags.c`
- **Purpose:** Pretty-printer for `ext2_filsys` flag bitmask.
- **Important symbols/config:** `flags_array` mapping known `EXT2_FLAG_*` bits to names; wraps output width.
- **Dependencies:** `ext2fs/ext2fs.h`, stdio/string.
- **Integration role:** Diagnostics/debug visibility for filesystem state flags.
- **Risks/study notes:** Unknown/new bits are silently omitted; list must be maintained as ext2 flags evolve.

## `sources/base-system/e2fsprogs/lib/support/print_fs_flags.h`
- **Purpose:** Declaration for filesystem-flag printer.
- **Important symbols/config:** `print_fs_flags(FILE*, unsigned long)`.
- **Dependencies:** Requires `FILE` in includer context.
- **Integration role:** Tiny diagnostic API.
- **Risks/study notes:** No include guard shown; relies on include discipline.

## `sources/base-system/e2fsprogs/lib/support/prof_err.et`
- **Purpose:** Error table source for profile library error codes/messages.
- **Important symbols/config:** `error_table prof`, symbolic codes like `PROF_NO_SECTION`, `PROF_RELATION_SYNTAX`, `PROF_BAD_INTEGER`.
- **Dependencies:** Generated via `compile_et` into `prof_err.c/h`.
- **Integration role:** Typed error reporting throughout profile parser/query code.
- **Risks/study notes:** Changes require regeneration step; mismatch between `.et` and generated files can break builds/diagnostics.

## `sources/base-system/e2fsprogs/lib/support/profile.c`
- **Purpose:** Embedded configuration profile parser/query engine (derived from Kerberos profile lib, simplified).
- **Important symbols/config:** `profile_t`, `_prf_file_t`, parse FSM (`STATE_*`), iterators (`profile_iterator_create`, `profile_node_iterator`), typed getters.
- **Dependencies:** `profile.h`, `prof_err.h`, `com_err`, libc fs/dir/stat APIs.
- **Integration role:** Reusable hierarchical config reader with multi-file layering and “final” markers.
- **Risks/study notes:** Large monolithic file mixes parser/tree/query logic; some comments indicate intentionally removed mutating/thread-safe features; strict syntax errors but limited escaping model.

## `sources/base-system/e2fsprogs/lib/support/profile.h`
- **Purpose:** Public API for profile configuration subsystem.
- **Important symbols/config:** init/release, typed getters, iterator API, syntax callback.
- **Dependencies:** C ABI only.
- **Integration role:** Stable consumer-facing contract used by helpers/tools.
- **Risks/study notes:** Footer comment ends `#endif /* _KRB5_H */` (name mismatch); cosmetic but indicates historical carryover.

## `sources/base-system/e2fsprogs/lib/support/profile_helpers.c`
- **Purpose:** Convenience wrappers around core profile iterator (multi-value queries, subsection/relation name lists, path splitting).
- **Important symbols/config:** `profile_get_values`, `profile_get_subsection_names`, `profile_get_relation_names`, `profile_init_path`.
- **Dependencies:** `profile.h`, `profile_helpers.h`, `prof_err.h`, `com_err`.
- **Integration role:** Reduces boilerplate for common higher-level profile access patterns.
- **Risks/study notes:** Dedup logic only in relation-name helper; list-building uses repeated realloc growth (+10), fine for small sets but not optimized.

## `sources/base-system/e2fsprogs/lib/support/profile_helpers.h`
- **Purpose:** Declarations for helper utilities built on profile core.
- **Important symbols/config:** getters for values/names, free/release helpers, `profile_init_path`.
- **Dependencies:** `profile_t` definition from `profile.h`.
- **Integration role:** Secondary API surface for consumer ergonomics.
- **Risks/study notes:** No include guard shown; include order matters in some compilers/settings.

## `sources/base-system/e2fsprogs/lib/support/quotaio.c`
- **Purpose:** Generic quota-file I/O and lifecycle management atop ext2fs inode/file APIs.
- **Important symbols/config:** type/name mapping (`quota_type2name`, `quota_get_qf_name`), open/create/close (`quota_file_open/create/close`), `update_grace_times`, `quota_inode_truncate`.
- **Dependencies:** `quotaio.h`, `common.h`, ext2fs file/inode primitives.
- **Integration role:** Backend-agnostic orchestration that binds a quota handle to specific format ops (`quotafile_ops_2` currently).
- **Risks/study notes:** Error handling sometimes logs and continues; `quota_file_open` caches handles in context with flag-dependent reuse, so caller expectations about write/read mode upgrades matter.

## `sources/base-system/e2fsprogs/lib/support/quotaio.h`
- **Purpose:** Core quota subsystem types, constants, and API declarations.
- **Important symbols/config:** `enum quota_type`, bitmasks, `quota_ctx`, `dquot`, `util_dqblk`, `quotafile_ops` vtable, read/update flags, superblock inode accessor `quota_sb_inump`.
- **Dependencies:** ext2fs headers, `dqblk_v2.h`.
- **Integration role:** Central contract tying `mkquota.c`, generic I/O, and format-specific modules.
- **Risks/study notes:** Mixed ownership across APIs (some allocate handles internally, some caller-owned) requires careful call discipline.

## `sources/base-system/e2fsprogs/lib/support/quotaio_tree.c`
- **Purpose:** Tree/block allocator and scanner for V2 quota-file on-disk structure.
- **Important symbols/config:** block-level free lists, trie traversal (`do_insert_tree`, `remove_tree`, `find_tree_dqentry`), scan/report paths.
- **Dependencies:** `quotaio_tree.h`, `quotaio.h`, `common.h`, ext2fs mem helpers and read/write callbacks from `quota_handle`.
- **Integration role:** Low-level storage engine used by V2 format adapter for per-ID dquot records.
- **Risks/study notes:** Many operations log on structural inconsistency but continue; partial-write/error paths can leave on-disk metadata damaged without transactional recovery.

## `sources/base-system/e2fsprogs/lib/support/quotaio_tree.h`
- **Purpose:** Data structures/constants for quota tree format and tree ops API.
- **Important symbols/config:** `QT_TREEOFF`, `QT_TREEDEPTH`, `QT_BLKSIZE`, `qt_disk_dqdbheader`, `qtree_fmt_operations`.
- **Dependencies:** kernel-style integer types (`__u32`, etc.) via broader include chain.
- **Integration role:** Shared structural definition for V2 implementation and generic code.
- **Risks/study notes:** Hard-coded tree depth/block size are format-defining; incompatible changes would require version bump and migration logic.

## `sources/base-system/e2fsprogs/lib/support/quotaio_v2.c`
- **Purpose:** VFS_V1 quota format adapter implementing `quotafile_ops_2`.
- **Important symbols/config:** R0/R1 disk<->mem converters, file header/info validation, `v2_new_io`, `v2_commit_dquot`, scan passthrough.
- **Dependencies:** `quotaio_v2.h`, `quotaio_tree.h`, `quotaio.h`, `common.h`.
- **Integration role:** Concrete format backend selected by generic quota layer.
- **Risks/study notes:** Endianness/version checks are strict; `v2_report` is stubbed (`Not Implemented`), limiting introspection tooling.

## `sources/base-system/e2fsprogs/lib/support/quotaio_v2.h`
- **Purpose:** On-disk V2 quota format structures and constants.
- **Important symbols/config:** `v2_disk_dqheader`, `v2_disk_dqinfo`, `v2r0_disk_dqblk`, `v2r1_disk_dqblk`, `V2_DQINFOOFF`, version constants.
- **Dependencies:** `quotaio.h` for shared types.
- **Integration role:** Schema contract for serialization/deserialization in `quotaio_v2.c`.
- **Risks/study notes:** Packed structs and fixed endianness conversions are correctness-critical across architectures.

## `sources/base-system/e2fsprogs/lib/support/sort_r.h`
- **Purpose:** Portable `sort_r` wrapper/fallback implementation across GNU/BSD/Windows/other libc variants.
- **Important symbols/config:** platform detection macros (`_SORT_R_GNU/_BSD/_WINDOWS`), fallback `sort_r_simple` quicksort/insertion sort.
- **Dependencies:** libc `qsort_r`/`qsort_s` where available; otherwise internal algorithm.
- **Integration role:** Utility header enabling comparator-with-context sorting portability.
- **Risks/study notes:** Header-only implementation can bloat compile units; fallback quicksort is unstable and recursive.

## `sources/base-system/e2fsprogs/lib/support/thread.c`
- **Purpose:** Small helper to obtain current thread ID in a portable way.
- **Important symbols/config:** `get_thread_id` with selection order: `gettid` → `pthread_threadid_np` → `pthread_self` cast → `getpid`.
- **Dependencies:** pthread conditionally, `support/thread.h`.
- **Integration role:** Diagnostic/trace utility for threaded code.
- **Risks/study notes:** Fallback to process ID may not uniquely identify thread when thread APIs unavailable.

## `sources/base-system/e2fsprogs/lib/support/thread.h`
- **Purpose:** Declaration for thread ID utility.
- **Important symbols/config:** `uint64_t get_thread_id(void);`
- **Dependencies:** Requires `uint64_t` type visibility from includer context.
- **Integration role:** Minimal utility API.
- **Risks/study notes:** Header itself does not include `<stdint.h>`, so include-order dependency exists.

