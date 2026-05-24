# Research: sources/base-system/util-linux/libfdisk/src/Makemodule.am

Source group: `group-009252-17f511fe49df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/libfdisk/src/.gitignore`
- Purpose: Ignores generated `libfdisk.h` in source tree.
- Important config: `libfdisk.h` is treated as build output, not a tracked source file.
- Integration role: Matches build logic in `Makemodule.am` (`nodist_*_HEADERS`).
- Risk: If generation step fails, missing header errors appear even though git state looks clean.
- Study note: This file confirms header generation is part of the build pipeline.

### `sources/base-system/util-linux/libfdisk/src/Makemodule.am`
- Purpose: Automake module definition for building/installing `libfdisk` and its tests.
- Important symbols/configuration:
- `nodist_fdiskinc_HEADERS = libfdisk/src/libfdisk.h` (generated header in builddir).
- `libfdisk_la_SOURCES` includes core modules (`context.c`, `alignment.c`, label drivers `dos.c`, `gpt.c`, `bsd.c`, etc.).
- `libfdisk_la_LIBADD = libcommon.la libuuid.la` with optional `libblkid.la`.
- `HAVE_VSCRIPT` gates symbol version script usage (`libfdisk.sym`).
- `BUILD_LIBFDISK_TESTS` and `FUZZING_ENGINE` add test/fuzz binaries.
- Dependencies: internal `libcommon`, `libuuid`, optional `libblkid`, pthread/fuzzing libs.
- Integration role: Central build wiring for library, exports, tests, and install hooks.
- Risks:
- Conditional feature matrix can hide build/link issues until specific configs are enabled.
- Custom install hook rewrites `.so` symlink paths; packaging/layout mismatches can break runtime linking.
- Study note: Test binaries compile directly from source files with `-DTEST_PROGRAM`, useful for file-scoped behavior checks.

### `sources/base-system/util-linux/libfdisk/src/alignment.c`
- Purpose: Device topology/geometry discovery and partition LBA alignment policy.
- Important symbols/configuration:
- Core APIs: `fdisk_align_lba()`, `fdisk_align_lba_in_range()`, `fdisk_reset_alignment()`.
- Topology discovery: `fdisk_discover_topology()` (libblkid-backed when available).
- User overrides: `fdisk_save_user_*`, `fdisk_apply_user_device_properties()`, `fdisk_override_geometry()`.
- Alignment model uses `grain`, `first_lba`, `last_lba`, `alignment_offset`.
- Dependencies: `blkdev.h` ioctls/helpers, optional `blkid.h`, `fdisk_context` internals.
- Integration role: Supplies alignment/device-property state consumed by all label drivers during partition placement.
- Risks:
- Sector-size override rescales `total_sectors`; incorrect assumptions can shift boundaries.
- Alignment math mixes bytes/sectors; misuse in callers can cause off-by-one boundary errors.
- Typo field `user_pyh_sector` is used consistently but is easy to misread/patch incorrectly.
- Study note: Default policy prefers portable 1MiB-style granularity over strict minimum physical sector alignment.

### `sources/base-system/util-linux/libfdisk/src/ask.c`
- Purpose: Dialog abstraction layer for prompts, menus, numeric/string/yes-no input, and info/warn messaging.
- Important symbols/configuration:
- Lifecycle: `fdisk_new_ask()`, `fdisk_reset_ask()`, `fdisk_ref/unref_ask()`.
- Dispatcher: `fdisk_do_ask()` invokes `cxt->ask_cb`.
- High-level helpers: `fdisk_ask_partnum()`, `fdisk_ask_number()`, `fdisk_ask_string()`, `fdisk_ask_yesno()`, `fdisk_ask_menu()`.
- Print channel wrappers: `fdisk_info()`, `fdisk_warn()`, `fdisk_warnx()`.
- Dependencies: `fdisk_context` callback registration from `context.c`, string helpers from `strutils.h`.
- Integration role: UI-agnostic interaction backend used by label drivers (`dos.c`, `bsd.c`, etc.).
- Risks:
- `fdisk_ask_menu()` uses `if (~rc)` before reading result; this condition is true for most non-`-1` errors and looks like a bug-prone check.
- Menu item names/descriptions are not duplicated; ownership/lifetime must outlive ask object usage.
- Study note: `mk_string_list()` compacts available partition indices into ranges (numeric or BSD-style letter form).

### `sources/base-system/util-linux/libfdisk/src/bsd.c`
- Purpose: BSD disklabel driver implementation, including nested-in-DOS handling and bootstrap writing.
- Important symbols/configuration:
- Driver state: `struct fdisk_bsd_label` (`bsd_disklabel`, optional parent DOS partition, boot block buffer).
- Probe/create/write path: `bsd_probe_label()`, `bsd_create_disklabel()`, `bsd_write_disklabel()`.
- Partition ops: `bsd_add_partition()`, `bsd_set_partition()`, `bsd_delete_part()`, `bsd_get_partition()`.
- DOS nesting helper: `bsd_assign_dos_partition()` and `fdisk_bsd_link_partition()`.
- Dependencies: MBR/DOS helpers (`pt-mbr.h`, `fdisk_dos_get_partition`), BSD structs/constants (`pt-bsd.h`), generic ask/label APIs.
- Integration role: Registered via `fdisk_new_bsd_label()` into context label set; can run as primary or nested label.
- Risks:
- Direct raw I/O and boot block manipulation (`lseek`, `write_all`) are high-impact on corruption if offsets/sizes are wrong.
- Mixed sector-size assumptions (`DEFAULT_SECTOR_SIZE` vs device logical size) require careful auditing on non-512 environments.
- Nested mode depends on valid parent DOS slice; state coupling can fail if parent changes unexpectedly.
- Study note: BSD partitions are letter-addressable (`FDISK_LABEL_FL_INCHARS_PARTNO`) and geometry-sensitive.

### `sources/base-system/util-linux/libfdisk/src/context.c`
- Purpose: Core context lifecycle/device assignment layer, label registration, and global operating modes.
- Important symbols/configuration:
- Construction: `fdisk_new_context()` pre-registers GPT/DOS/BSD/SGI/SUN labels.
- Nested contexts: `fdisk_new_nested_context()`, `init_nested_from_parent()`.
- Device flow: `fdisk_assign_device()`, `fdisk_assign_device_by_fd()`, `fdisk_deassign_device()`, `fdisk_reassign_device()`.
- Kernel sync: `fdisk_reread_partition_table()`, Linux `fdisk_reread_changes()` via BLKPG.
- Mode/config APIs: dialogs/list-only/details/units/wipe/collision getters.
- Dependencies: topology/geometry/alignment functions, label probe/switch APIs, Linux `partx`/sysfs helpers.
- Integration role: Orchestrates end-to-end state from open device through probing, editing, writing, and kernel refresh.
- Risks:
- Parent/child shared fd and copied state can desynchronize if parent is reassigned unexpectedly.
- Several identifiers have typos (`no_disalogs`), increasing maintenance error risk.
- `fdisk_set_first_lba`/`fdisk_set_last_lba` alter runtime bounds only, not on-disk metadata; misuse can create inconsistent tables.
- Study note: Collision suppression logic intentionally clears PT-collision warnings when a valid label is already detected.

### `sources/base-system/util-linux/libfdisk/src/dos.c`
- Purpose: DOS/MBR(+EBR) label driver for probing, creating, verifying, modifying, and writing MBR partition layouts.
- Important symbols/configuration:
- Driver state: `struct fdisk_dos_label` with `pte` array (`MAXIMUM_PARTS=60`) and extended-chain metadata.
- Probe/create/write ops: `dos_probe_label()`, `dos_create_disklabel()`, `dos_write_disklabel()`.
- Partition operations: `dos_add_partition()`, `dos_set_partition()`, `dos_delete_partition()`, logical-chain maintenance.
- Validation/repair: `dos_verify_disklabel()`, CHS/LBA checks, `dos_reorder()`, `fix_chain_of_logicals()`, `fdisk_dos_fix_chs()`.
- Optional compatibility mode: `fdisk_dos_enable_compatible()`.
- Dependencies: MBR helpers (`pt-mbr.h`), util helpers (`randutils`, `sysfs`, `strutils`), global ask/alignment/context APIs.
- Integration role: Main legacy label backend; also serves nested interactions (e.g., BSD-in-DOS).
- Risks:
- Complex EBR chain rewriting and move/delete logic is fragile; off-by-one errors can orphan logical partitions.
- Hard cap (`MAXIMUM_PARTS`) can truncate parsing and implicitly schedule data loss on write if not handled by user.
- CHS compatibility paths are deprecated but still active when enabled; adds branch complexity and legacy edge cases.
- Study note: Code explicitly optimizes interactive/scripted flows differently and has many safety warnings around extended/logical constraints.

### `sources/base-system/util-linux/libfdisk/src/fdiskP.h`
- Purpose: Internal libfdisk private header defining core structs, flags, internals, and cross-module prototypes.
- Important symbols/configuration:
- Core objects: `fdisk_context`, `fdisk_label`, `fdisk_partition`, `fdisk_table`, `fdisk_ask`.
- Extension points: `struct fdisk_label_operations` function table.
- Debug mask system (`LIBFDISK_DEBUG_*`, `DBG` macros), iterator macros, field flags.
- Internal APIs exposed across compilation units (`alignment.c`, `context.c`, `dos.c`, etc.).
- Dependencies: util-linux core headers (`c.h`, `debug.h`, `nls.h`, `list.h`), public `libfdisk.h`, `uuid`.
- Integration role: Contract surface for all libfdisk internals; effectively private ABI within the library build.
- Risks:
- Typoed members (`user_pyh_sector`, `no_disalogs`) propagate across modules and can cause subtle mistakes in new code.
- Fixed-size label array `labels[8]` is a hard structural limit for registered drivers.
- Study note: Useful map for understanding ownership/refcount expectations and where runtime behavior is controlled.

### `sources/base-system/util-linux/libfdisk/src/field.c`
- Purpose: Simple accessors for static field metadata (`id`, `name`, `width`, numeric flag).
- Important symbols/configuration:
- APIs: `fdisk_field_get_id`, `fdisk_field_get_name`, `fdisk_field_get_width`, `fdisk_field_is_number`.
- Uses `FDISK_FIELDFL_NUMBER` to classify numeric display columns.
- Dependencies: `fdiskP.h` (`struct fdisk_field`, field flags).
- Integration role: Thin utility layer used by partition-list formatting paths.
- Risks:
- `fdisk_field_is_number()` dereferences `field` without null check (`field->flags`), unlike other accessors that guard null.
- Study note: This file is intentionally minimal; behavior is entirely data-driven by label-defined `fdisk_field` arrays.

