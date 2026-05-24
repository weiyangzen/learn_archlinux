# Research: sources/base-system/exfatprogs/fsck/Makefile.am

Source group: `group-002021-3e7ab93a919e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/exfatprogs/fsck/Android.bp`
- **Purpose**: Soong build definition for Android; produces `fsck.exfat`.
- **Important config/symbols**: `cc_binary { name: "fsck.exfat" }`, sources `fsck.c` + `repair.c`, `defaults: ["exfatprogs-defaults"]`, `static_libs: ["libexfat"]`.
- **Dependencies**: Android Soong toolchain, shared defaults from the project, static `libexfat`.
- **Integration role**: Android-specific packaging path for the fsck binary, parallel to autotools build metadata.
- **Risks**: Source list drift vs `Makefile.am`; if one adds/removes files and the other is not updated, platform builds diverge.
- **Study notes**: Compare compile flags inherited from `exfatprogs-defaults` with autotools `AM_CFLAGS` when debugging behavior differences.

### `sources/base-system/exfatprogs/fsck/Makefile.am`
- **Purpose**: Autotools build recipe for non-Android builds of `fsck.exfat`.
- **Important config/symbols**: `AM_CFLAGS` includes `config.h`, include path, warnings, `-fno-common`; static link via `fsck_exfat_LDADD = .../libexfat.a`; `sbin_PROGRAMS = fsck.exfat`; sources include headers for dependency tracking.
- **Dependencies**: Autoconf/automake, project top-level `libexfat.a`.
- **Integration role**: Primary Linux/Unix build entry for installing under `sbin`.
- **Risks**: Different warning/optimization behavior from Android build can hide/introduce issues.
- **Study notes**: `-fno-common` is intentional for catching duplicate global definitions.

### `sources/base-system/exfatprogs/fsck/fsck.c`
- **Purpose**: Main exFAT consistency checker/repair engine and CLI entrypoint.
- **Important symbols/configuration**:
  - Global state: `exfat_fsck`, `exfat_stat`, `path_resolve_ctx`.
  - CLI flags: repair modes (`-n/-r/-y/-p/-a`), rescue (`-s`), ignore bad fs name (`-b`), progress (`-P`), verbosity.
  - Exit codes: `FSCK_EXIT_*` mapping operational vs corrected vs unresolved errors.
  - Core validators/repair paths: `exfat_boot_region_check`, `exfat_root_dir_check`, `exfat_filesystem_check`, `check_clus_chain`, `read_file_dentry_set`, `read_upcase_table`, `write_bitmap`, `rescue_orphan_clusters`.
- **Dependencies**: Heavily relies on `libexfat` APIs (I/O, FAT walking, bitmap ops, dentry iterators, inode alloc, name/hash conversion, metadata writes) and repair prompt layer in `repair.c`.
- **Integration role**: Orchestrates full fsck lifecycle:
  1. Parse mode and open block device.
  2. Validate/restore boot region.
  3. Mark volume dirty if writing.
  4. Validate root, bitmap, upcase table.
  5. Traverse directories/files, repair metadata/chain issues.
  6. Optionally rescue orphan clusters into `LOST+FOUND`.
  7. Flush bitmap and clear dirty flag.
- **Risks**:
  - Broad mutable global state makes reasoning/testing harder.
  - Interactive and auto-repair paths can diverge subtly.
  - Writes occur to boot sector, FAT chain ends, dentries, bitmap; failures mid-run can leave partial repairs.
  - `-V` path exits with `FSCK_EXIT_SYNTAX_ERROR` after printing version (nonstandard behavior, possibly intentional but surprising for scripts).
- **Study notes**:
  - Most correctness logic hinges on `alloc_bitmap` vs on-disk bitmap reconciliation.
  - Dentry-set parsing is strict but includes salvage paths (truncate/delete/rename/copy-up vendor entries).
  - Upcase handling has layered fallback: validate -> repair entry/table -> default table decompression.

### `sources/base-system/exfatprogs/fsck/fsck.h`
- **Purpose**: Shared fsck runtime definitions and options bitmask.
- **Important symbols/configuration**:
  - `enum fsck_ui_options` including repair modes, rescue, progress.
  - `FSCK_OPTS_REPAIR_WRITE = 0x0b` and `FSCK_OPTS_REPAIR_ALL = 0x0f` encode mode groups.
  - `struct exfat_fsck` central runtime context (`exfat`, iterator, buffers, dirty flags, name-hash bitmap, progress bar).
- **Dependencies**: `list.h`, `utils.h`, iterator/buffer types from lib headers.
- **Integration role**: Contract between `fsck.c` and `repair.c`.
- **Risks**: Bitmask semantics are non-obvious; misuse of combined flags could create accidental write mode checks.
- **Study notes**: Track all `options & ...` uses in `fsck.c` to understand effective mode matrix.

### `sources/base-system/exfatprogs/fsck/repair.c`
- **Purpose**: Centralized repair decision/prompt policy and rename remediation.
- **Important symbols/configuration**:
  - `struct exfat_repair_problem` table maps `ER_*` code -> prompt type + default behavior.
  - Flags: `ERF_PREEN_YES`, `ERF_DEFAULT_YES/NO`.
  - Prompt kinds: fix/truncate/delete/rename.
  - APIs: `exfat_repair_ask`, `exfat_repair_rename_ask`.
- **Dependencies**: `fsck.h` for mode flags/state; libexfat for UTF conversion/name checks/lookup/hash and dentry mutation.
- **Integration role**: Policy gate used everywhere fsck detects corruption; also sets `dirty`/`dirty_fat` side effects consistently.
- **Risks**:
  - User-input parsing is minimal (`atoi`, fixed small buffers); invalid/empty input loops are possible in interactive mode.
  - Rename flow mutates name entries directly; correctness depends on caller recomputing higher-level checksums later.
- **Study notes**:
  - `problems[]` is the behavior matrix; changing defaults here shifts tool behavior globally.
  - Auto-generated names (`FILE%07d.CHK`) and duplicate checks prevent obvious collisions within a directory.

### `sources/base-system/exfatprogs/fsck/repair.h`
- **Purpose**: Error/problem code taxonomy and repair API declarations.
- **Important symbols/configuration**:
  - Defines `ER_*` code ranges for boot sector, directory entries, file cluster/size issues, vendor GUID.
  - Declares `exfat_repair_ask` and `exfat_repair_rename_ask`.
- **Dependencies**: `exfat_dir.h` for iterator/name types; forward `struct exfat_fsck`.
- **Integration role**: Shared error vocabulary between detector logic (`fsck.c`) and prompt engine (`repair.c`).
- **Risks**: Numeric code collisions or unregistered codes in `repair.c` table lead to “unknown problem code” fallback.
- **Study notes**: Treat this header + `repair.c::problems[]` as a pair; adding a new `ER_*` requires both declaration and policy mapping.

