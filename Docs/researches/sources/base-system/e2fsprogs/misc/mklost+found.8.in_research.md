# Research: sources/base-system/e2fsprogs/misc/mklost+found.8.in

Source group: `group-001546-2f7fd2b97ddc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/misc/mke2fs.c`
- **Purpose:** Main formatter for ext2/ext3/ext4 (`mke2fs`, `mke3fs`, `mke4fs` aliases); parses CLI/profile config, validates geometry/features, initializes superblock/metadata, optional journal/quota/orphan file, and optional population from directory/tarball.
- **Important symbols/config:**
  - Global knobs: `fs_param`, `journal_size/journal_flags/journal_fc_size`, `lazy_itable_init`, `discard`, `packed_meta_blocks`, `quotatype_bits`, `offset`, `fs_types`.
  - Core flows: `PRS()` (argument+profile resolution), `parse_extended_opts()`, `parse_fs_type()`, `show_stats()`, `create_journal_dev()`, `write_inode_tables()`, `create_root_dir()`, `create_lost_and_found()`.
  - Feature policy masks: `ok_features[]`.
- **Dependencies:** Heavy `libext2fs` + `e2p`, `blkid` topology, `profile` parser, quota helpers, util helpers (`parse_journal_opts`, `figure_journal_size`, `check_mount`, prompts), UUID library.
- **Integration role:** Central producer of on-disk filesystem layout; consumes `mke2fs.conf` defaults and shared utilities; interoperates with `tune2fs` assumptions (feature semantics, journal/quota/orphan handling).
- **Risks:** Large option surface and many feature interlocks (64bit/extents, metadata_csum/csum_seed, orphan_file/journal, bigalloc/extents); destructive operations (discard/zeroing/zap sectors); old-kernel compatibility branches; complex error exits.
- **Study notes:** Trace order in `main()` after `PRS()`; most behavior is “resolve defaults -> override by profile/CLI -> enforce invariants -> initialize -> optional post-creation objects”.

---

### `sources/base-system/e2fsprogs/misc/mke2fs.conf.5.in`
- **Purpose:** Man page source describing `mke2fs.conf` schema and semantics.
- **Important symbols/config:** Stanzas `[options]`, `[defaults]`, `[fs_types]`, `[devices]`; precedence rules (`fs_types` list ordering, cumulative `features` vs overriding scalar keys).
- **Dependencies:** Documents behavior implemented in `mke2fs.c` profile lookup helpers.
- **Integration role:** Contract between admins/distributions and formatter behavior.
- **Risks:** Documentation drift versus code (new feature flags/options may lag or naming may differ).
- **Study notes:** Compare this spec against `parse_fs_type()`, `get_*_from_profile()`, and `parse_extended_opts()` for exact behavior.

---

### `sources/base-system/e2fsprogs/misc/mke2fs.conf.in`
- **Purpose:** Default runtime profile template bundled into e2fsprogs.
- **Important symbols/config:** Default `base_features`, `default_mntopts`, ext3/ext4 feature sets, usage classes (`small`, `floppy`, `big`, `huge`, `largefile*`, `hurd`) affecting inode ratio/blocksize/inode size.
- **Dependencies:** Loaded by profile system in `mke2fs.c`.
- **Integration role:** Baseline policy when `/etc/mke2fs.conf` absent or uncustomized.
- **Risks:** Default feature string quality directly impacts created filesystem compatibility/perf; typo/mismatch here changes fleet defaults.
- **Study notes:** Especially note `ext4` defaults include modern checksumming and 64bit-related features.

---

### `sources/base-system/e2fsprogs/misc/mke2fs.h`
- **Purpose:** Shared declarations for `mke2fs`-adjacent modules.
- **Important symbols/config:** Exports `program_name`, verbosity flags, `fs_types`, profile accessor helpers, `mk_hugefiles()` prototype.
- **Dependencies:** Included by helper modules (e.g., hugefile creation code).
- **Integration role:** Thin API surface between monolithic `mke2fs.c` and satellite implementation files.
- **Risks:** Global mutable state coupling.
- **Study notes:** Signals that feature logic in helpers often depends on globals resolved in `PRS()`.

---

### `sources/base-system/e2fsprogs/misc/mklost+found.8.in`
- **Purpose:** Man page for standalone `mklost+found`.
- **Important symbols/config:** Documents pre-allocation rationale for `lost+found` to aid `e2fsck`.
- **Dependencies:** References e2fsck/mke2fs ecosystem behavior.
- **Integration role:** User-facing explanation of a utility whose functionality is also embedded in `mke2fs` (`create_lost_and_found`).
- **Risks:** Minor: stale availability URL/wording.
- **Study notes:** Useful historical context for why pre-expansion exists.

---

### `sources/base-system/e2fsprogs/misc/mklost+found.c`
- **Purpose:** Creates and pre-expands `lost+found` in current directory by creating/unlinking temporary long-name files.
- **Important symbols/config:** `LPF` name; loop grows directory until size exceeds `(EXT2_NDIR_BLOCKS - 1) * st_blksize`.
- **Dependencies:** libc/fs syscalls; ext2 constants for name length and direct block count.
- **Integration role:** Legacy standalone utility; overlaps with `mke2fs` root setup behavior.
- **Risks:** Assumes writable mounted fs and relies on directory size semantics; no options; simplistic error handling.
- **Study notes:** Contrast with `mke2fs.c:create_lost_and_found()` which uses libext2fs internals instead of host VFS operations.

---

### `sources/base-system/e2fsprogs/misc/partinfo.c`
- **Purpose:** Linux utility to print partition geometry and block size info via ioctls.
- **Important symbols/config:** `HDIO_GETGEO`, `BLKGETSIZE`.
- **Dependencies:** Linux-specific headers/ioctls.
- **Integration role:** Diagnostic helper, not in main mkfs/tune path.
- **Risks:** Legacy ioctl interfaces; geometry semantics are often virtualized/obsolete on modern storage.
- **Study notes:** Treat output as advisory only.

---

### `sources/base-system/e2fsprogs/misc/profile-to-c.awk`
- **Purpose:** Converts profile text into C string literal (`mke2fs_default_profile`) for embedded fallback defaults.
- **Important symbols/config:** Escapes quotes and appends `\n` per input line.
- **Dependencies:** awk in build pipeline.
- **Integration role:** Connects `mke2fs.conf.in`-style content to compiled fallback used when config file missing.
- **Risks:** Minimal transform; malformed input may still embed unintended content.
- **Study notes:** Explains `mke2fs.c` path where `profile_set_default(...mke2fs_default_profile)` is used.

---

### `sources/base-system/e2fsprogs/misc/tune2fs.8.in`
- **Purpose:** Man page source for `tune2fs` superblock/feature tuning utility.
- **Important symbols/config:** Comprehensive CLI semantics: mount/error/check intervals, feature toggles, journal options, quota, encoding/casefold, UUID/undo, etc.
- **Dependencies:** Mirrors logic in `tune2fs.c`.
- **Integration role:** Operational contract for post-format mutations.
- **Risks:** Drift from implementation (especially for newly added features and safety constraints).
- **Study notes:** Cross-check with `update_feature_set()` and `parse_extended_opts()` for enforcement details.

---

### `sources/base-system/e2fsprogs/misc/tune2fs.c`
- **Purpose:** Mutates ext* filesystem metadata/features on existing filesystems, with many safety gates.
- **Important symbols/config:**
  - Option parsing: `parse_tune2fs_options()`, `parse_extended_opts()`.
  - Feature mutation engine: `update_feature_set()` with `ok_features[]` / `clear_ok_features[]`.
  - High-impact routines: `remove_journal_inode/device`, checksum rewrites (`rewrite_metadata_checksums`, `rewrite_inodes*`), inode resize path (`resize_inode`).
  - Undo integration: `tune2fs_setup_tdb()`.
- **Dependencies:** `libext2fs`, `e2p`, quota helpers, `blkid`, util helpers, Linux ioctls for fs label/UUID where available.
- **Integration role:** Post-deployment control plane complementing `mke2fs`; also multi-call behavior (`e2label`, optionally `findfs`) by argv name.
- **Risks:** Very high complexity and destructive potential; many operations require unmounted/fsck-clean state; mixed online/offline paths; checksum and UUID transitions are subtle.
- **Study notes:** For correctness analysis, focus on state preconditions (`mount_flags`, `check_fsck_needed`) and paths that force `request_fsck_afterwards()`.

---

### `sources/base-system/e2fsprogs/misc/tune2fs.h`
- **Purpose:** Public header for library entrypoint wrapping tune2fs CLI behavior.
- **Important symbols/config:** `int tune2fs_main(int argc, char **argv);`
- **Dependencies:** Used when building as library (`BUILD_AS_LIB` path in `tune2fs.c`).
- **Integration role:** Enables embedding tune2fs functionality in other binaries.
- **Risks:** Thin wrapper only; callers still inherit CLI-style semantics/side effects.
- **Study notes:** No separate stable API beyond argv contract.

---

### `sources/base-system/e2fsprogs/misc/util.c`
- **Purpose:** Shared helper implementation for `mke2fs` and `tune2fs`.
- **Important symbols/config:**
  - Prompt/safety: `proceed_question()`, `check_mount()`.
  - Journal option parsing/sizing: `parse_journal_opts()`, `figure_journal_size()`.
  - Misc: `get_progname()`, `print_check_message()`, `dump_mmp_msg()`.
  - Shared global: `journal_location_string`.
- **Dependencies:** ext2fs/jbd constants, blkid/devname, com_err, libc signals.
- **Integration role:** Centralizes common CLI behavior and journal parameter normalization.
- **Risks:** Global mutable journal option state shared across tools; prompt logic uses signals/alarm; exits directly on parse errors.
- **Study notes:** Many fatal behaviors happen here (not only in top-level tools), so include in failure-path analysis.

---

### `sources/base-system/e2fsprogs/misc/util.h`
- **Purpose:** Declarations/shared globals for `util.c`.
- **Important symbols/config:** Externs for journal knobs and helper prototypes used by both main tools.
- **Dependencies:** Included by `mke2fs.c` and `tune2fs.c`.
- **Integration role:** Shared interface boundary for common functionality.
- **Risks:** Exposed global state encourages tight coupling/order dependence.
- **Study notes:** Useful map of cross-file helper usage points.

