# Research: sources/base-system/util-linux/libmount/src/tab_listmount.c

Source group: `group-009265-0ebef237b9e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/libmount/src/optlist.c`
- **Purpose**: Core container (`libmnt_optlist`) for parsed mount options with dual representations (string options and flag-derived options), plus filtering, merging, and cached materializations (flags/optstr).
- **Important symbols/config**:
  - `struct libmnt_optlist`, `struct libmnt_opt`, `struct optlist_cache`
  - `MNT_OL_MAXMAPS`, `MNT_OL_FLTR_*`, `MNT_OPTSRC_*`
  - State shortcuts: `is_remount`, `is_bind`, `is_rbind`, `is_rdonly`, `is_move`, `is_silent`, `propagation`
  - `USE_LIBMOUNT_MOUNTFD_SUPPORT` path for `mnt_optlist_get_attrs()`
- **Dependencies**: `mountP.h` types/macros, intrusive list API (`list.h`), option parsing helpers (`ul_optstr_next`, buffers), optmap lookup (`mnt_optmap_get_entry`), Linux `MS_*` and `MOUNT_ATTR_*`.
- **Integration role**: Bridges high-level mount option handling and low-level kernel flag/attribute generation; heavily reused by fs/context/table code to set, query, serialize, and deduplicate options.
- **Risks**:
  - Cache invalidation correctness relies on all mutators calling `optlist_cleanup_cache()`.
  - Merge/dedup/invert semantics are order-sensitive (“last wins”); behavior changes if insertion order differs.
  - Mixed VFS/FS `ro` handling (`ro=fs` vs `ro=vfs`) is subtle and easy to regress.
- **Study notes**: Trace mutator flows (`set/append/prepend/remove/merge`) and then inspect `get_flags`, `get_optstr`, `get_attrs` to understand how internal state projects to syscall-facing data.

### `sources/base-system/util-linux/libmount/src/optmap.c`
- **Purpose**: Defines built-in option maps and lookup logic mapping textual options to IDs/flags and behavior masks.
- **Important symbols/config**:
  - Built-ins: `linux_flags_map` (`MNT_LINUX_MAP`), `userspace_opts_map` (`MNT_USERSPACE_MAP`)
  - `mnt_get_builtin_optmap()`, `mnt_optmap_get_entry()`
  - Entry masks: `MNT_INVERT`, `MNT_NOMTAB`, `MNT_NOHLPS`, `MNT_PREFIX`, etc.
- **Dependencies**: Kernel flag macros (`MS_*`), `mountP.h` map struct/contracts, `ul_startswith`.
- **Integration role**: Canonical dictionary used by option parsing/serialization code (`optlist.c`, `optstr.c`) and by higher-level mount semantics.
- **Risks**:
  - Incorrect map entries can globally alter mount behavior.
  - Prefix handling (`x-`, `X-`) can unintentionally overmatch if entries are changed.
- **Study notes**: Compare map `name` syntax (`name`, `name=`, `name[=]`, prefix) with parser behavior in `optstr.c` and `optlist.c`.

### `sources/base-system/util-linux/libmount/src/optstr.c`
- **Purpose**: Low-level string API for mount option manipulation (parse/get/set/remove/dedup/split/match/flag conversion).
- **Important symbols/config**:
  - `mnt_optstr_next_option`, `mnt_optstr_get_option`, `mnt_optstr_set_option`, `mnt_optstr_remove_option`
  - `mnt_split_optstr`, `mnt_optstr_get_options`, `mnt_optstr_get_flags`
  - Deprecated `mnt_optstr_apply_flags` (since v2.39)
  - `mnt_match_options` pattern semantics (`no` and `+no` behavior)
- **Dependencies**: `ul_optstr_next`, `ul_buffer`, optmap matching (`mnt_optmap_get_entry`), builtin maps from `optmap.c`.
- **Integration role**: Shared utility layer used by table/update/fs code and by option container code for string-side transforms.
- **Risks**:
  - In-place edits (`memmove`, realloc insertion) are pointer-sensitive.
  - Pattern semantics in `mnt_match_options` are nontrivial and can surprise callers.
  - `mnt_optstr_get_flags` mutates caller-provided bitmask incrementally (not zeroing).
- **Study notes**: Validate expected behavior with edge cases: empty value (`name=`), duplicate options, inverted options, and `user` special flag translation.

### `sources/base-system/util-linux/libmount/src/tab.c`
- **Purpose**: Main filesystem table container and lookup/manipulation engine for fstab/mtab/mountinfo-like entries.
- **Important symbols/config**:
  - Lifecycle: `mnt_new_table`, `mnt_reset_table`, refcount APIs
  - CRUD/iteration: `mnt_table_add_fs`, `insert/move/remove`, `mnt_table_next_fs`
  - Search APIs: `find_target/srcpath/source/tag/pair/devno/id/uniq_id/mountpoint`
  - Mountinfo-aware helpers: root/child/overmount traversal; `mnt_table_is_fs_mounted`
- **Dependencies**: `libmnt_fs` APIs, cache/canonicalization/tag resolution, blkid tag parse, optional btrfs support, loop device checks, optional statmount/listmount interaction.
- **Integration role**: Central in-memory model consumed by parser (`tab_parse.c`), diff (`tab_diff.c`), update (`tab_update.c`), and higher-level context operations.
- **Risks**:
  - Matching behavior is intentionally multi-pass and order-sensitive for compatibility.
  - Canonicalization may trigger filesystem activity (documented automount caveat).
  - Complex special cases (btrfs subvol, CIFS UNC subdir, loop backing files) are regression-prone.
- **Study notes**: Read lookup functions alongside comments; they encode compatibility policy as much as pure data matching.

### `sources/base-system/util-linux/libmount/src/tab_diff.c`
- **Purpose**: Computes mount table deltas (mount/umount/remount/move) between old/new snapshots.
- **Important symbols/config**:
  - `struct libmnt_tabdiff`, `struct tabdiff_entry`
  - `mnt_diff_tables()`, `mnt_tabdiff_next_change()`
  - Operation flags: `MNT_TABDIFF_*`
- **Dependencies**: `mnt_table_find_pair`, fs option getters (`vfs`/`fs` option strings), list/iter infrastructure.
- **Integration role**: Change detector for monitoring/sync workflows that need semantic mount transitions.
- **Risks**:
  - Move detection uses source + mount ID linkage; correctness depends on stable IDs/representation.
  - Remount detection compares option strings; normalized-equivalent strings may still appear “changed.”
- **Study notes**: Understand two-phase logic: detect new/modified first, then reconcile old-only entries into move vs umount.

### `sources/base-system/util-linux/libmount/src/tab_listmount.c`
- **Purpose**: Optional integration with kernel `listmount()`/`statmount` APIs for scalable mount table population and on-demand iteration.
- **Important symbols/config**:
  - Build gate: `HAVE_STATMOUNT_API` (stubbed `-ENOSYS` otherwise)
  - `struct libmnt_listmnt` state (`id`, `ns`, `last`, `stepsiz`, `enabled`, `done`, `reverse`)
  - `mnt_table_fetch_listmount`, `mnt_table_next_lsmnt`, enable/setters
- **Dependencies**: kernel listmount wrapper (`ul_listmount`), table insert APIs, optional statmnt fetch toggling.
- **Integration role**: Alternative backend to populate `libmnt_table` from kernel mount IDs, integrated into `mnt_table_next_fs`.
- **Risks**:
  - Direction reversal requires careful handling to avoid mixed ordering.
  - Partial fetch state (`last`, `done`) correctness is critical for iteration completeness.
- **Study notes**: Track interactions with `mnt_table_next_fs` in `tab.c` to see when on-demand fetch is triggered.

### `sources/base-system/util-linux/libmount/src/tab_parse.c`
- **Purpose**: Parsing engine for fstab/mountinfo/utab/swaps and directory-based fstab fragments, with comment and error-callback handling.
- **Important symbols/config**:
  - `libmnt_parser` transient state
  - Format parsers: `mnt_parse_table_line`, `mnt_parse_mountinfo_line`, `mnt_parse_utab_line`, `mnt_parse_swaps_line`
  - Public entry points: `mnt_table_parse_file/stream/dir`, `mnt_table_parse_fstab/swaps/mtab`
  - Merge path: mountinfo + utab (`__mnt_table_parse_mountinfo`)
- **Dependencies**: `unmangle/mangle`, fs setters, cache-assisted root resolution, scandir(+at variants), env-derived paths.
- **Integration role**: Converts textual/system mount sources into normalized `libmnt_table` used across library logic.
- **Risks**:
  - Tolerates recoverable parse errors by design; caller must configure callbacks if strictness needed.
  - Format guessing can misclassify malformed input.
  - `/dev/root` post-processing and namespace TID extraction are environment-sensitive.
- **Study notes**: Key flow is parse-line -> optional filter/noautofs -> add fs -> kernel postparse; then optional utab merge for mountinfo.

### `sources/base-system/util-linux/libmount/src/tab_update.c`
- **Purpose**: Userspace mount metadata update manager (`utab`), including add/remove/modify flows and atomic file replacement with locking.
- **Important symbols/config**:
  - `struct libmnt_update`
  - Setup: `mnt_update_set_fs`, `utab_new_entry`, `set_fs_root`
  - Commit paths: `mnt_update_table` -> add/remove/move/remount/options-add
  - Event coordination: `.act` and `.event` files (`mnt_update_start/end`, `mnt_update_emit_event`)
- **Dependencies**: table read/write helpers, lock API (`libmnt_lock`), option filtering (`mnt_optstr_get_options/get_missing`), mountinfo root resolution.
- **Integration role**: Keeps `/run/mount/utab` consistent with mount operations and helper-driven updates.
- **Risks**:
  - Concurrency correctness depends on lock discipline and atomic rename flow.
  - Move/remount option merge logic may miss edge cases when table entries diverge unexpectedly.
  - `.act` marker protocol requires cooperating processes; partial failures can leave stale state.
- **Study notes**: Follow decision tree in `mnt_update_table()`; each branch maps directly to mount syscall class (mount/umount/move/remount/helper).

### `sources/base-system/util-linux/libmount/src/test.c`
- **Purpose**: Shared minimal test harness for `TEST_PROGRAM` binaries in libmount sources.
- **Important symbols/config**:
  - `mnt_run_test(struct libmnt_test *tests, int argc, char **argv)`
  - Handles `--help`, test dispatch, return code normalization, usage print.
- **Dependencies**: `mountP.h` test struct, debug init.
- **Integration role**: Unifies CLI behavior for per-file self-test programs under `#ifdef TEST_PROGRAM`.
- **Risks**: Minimal; mainly dispatch/UX concerns.
- **Study notes**: Useful for quickly understanding how local test stubs in other files are invoked.

### `sources/base-system/util-linux/libmount/src/utils.c`
- **Purpose**: Misc shared utilities for path/device/tag/fs-type handling, safe stat behavior, identity parsing, and environment-derived paths.
- **Important symbols/config**:
  - Safety/path: `mnt_safe_stat/lstat`, `mnt_is_path`, `mnt_chdir_to_parent`, `mnt_is_readonly`
  - Mount IDs: `mnt_id_from_path/fd` (statx-based when available)
  - FS classification: `mnt_fstype_is_pseudofs`, `mnt_fstype_is_netfs`, `mnt_statfs_get_fstype`
  - Tag and root helpers: `mnt_tag_is_valid`, `mnt_guess_system_root`, kernel cmdline parser
  - File locations: `mnt_get_*_path`, `mnt_has_regular_utab`
- **Dependencies**: blkid, sysfs helpers, canonicalization, environment, statfs magic constants, namespace utilities.
- **Integration role**: Foundational helper layer used by parser, table lookup, update logic, and higher-level context operations.
- **Risks**:
  - Behavior varies with kernel features (`statx`, mount ID support).
  - Pseudofs list is static/sorted; maintenance errors can break bsearch-based classification.
  - Path checks are intentionally “safe” but still platform/kernel dependent.
- **Study notes**: Distinguish policy helpers (e.g., pseudofs/netfs classification) from syscall-safety helpers (`safe_stat`) when tracing behavior.

### `sources/base-system/util-linux/libmount/src/version.c`
- **Purpose**: Exposes library version parsing/reporting and compile-time feature list.
- **Important symbols/config**:
  - `mnt_parse_version_string`, `mnt_get_library_version`, `mnt_get_library_features`
  - `lib_features[]` assembled from build-time macros (`HAVE_*`, `USE_*`)
- **Dependencies**: compile-time config from build system and `mountP.h` macros.
- **Integration role**: Runtime capability introspection for consumers and diagnostics.
- **Risks**:
  - Feature list correctness depends on synchronized build macros.
  - Numeric parser strips non-digits/dots; unusual version formats may map unexpectedly.
- **Study notes**: Use feature list as authoritative runtime signal for conditional behaviors (e.g., `statmount`, `fd-based-mount`).

