# Research: sources/base-system/util-linux/libfdisk/src/version.c

Source group: `group-009254-b7ffc368580b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/libfdisk/src/sgi.c`
- **Purpose:** Implements the SGI disklabel backend for libfdisk: probe/create/verify/read/write partitions, plus SGI-specific metadata (boot file, volume header conventions, whole-disk entry).
- **Important symbols/config:** `struct fdisk_sgi_label`, `self_disklabel()`, `sgi_operations`, `sgi_parttypes`, `sgi_fields`, SGI constants (`SGI_LABEL_MAGIC`, `SGI_TYPE_*`, `SGI_MAXPARTITIONS`), checksum path via `sgi_pt_checksum()`.
- **Dependencies:** Core libfdisk context/ask APIs from `fdiskP.h`; on-disk SGI structs from `pt-sgi.h`; Linux/MBR type bridging via `pt-mbr.h`; device I/O via `all-io.h`; geometry via `blkdev.h`; endianness helpers.
- **Integration role:** Registered by `fdisk_new_sgi_label()`, then used through `fdisk_label_operations` callbacks (`probe`, `get_part`, `add_part`, `set_part`, `write`, etc.) by generic libfdisk flows.
- **Risks/edge cases:** Heavy reliance on geometry/cylinder assumptions; several paths mix inclusive/exclusive sector semantics (`first`, `last`, `length`) and free-list boundaries, making off-by-one regressions plausible; verifier tolerates invalid checksum with warning, so caller may continue with inconsistent labels.
- **Study notes:** Focus on `verify_disklabel()` + freelist rebuilding, `sgi_add_partition()` flow (interactive vs scripted), and SGI conventions (partition 9 volhdr, 11 whole-disk) because those drive most policy behavior.

### `sources/base-system/util-linux/libfdisk/src/sun.c`
- **Purpose:** Implements Sun disklabel support (VTOC + partition map): detect/fix labels, create defaults, validate layout, add/delete/set partitions, toggle Sun flags.
- **Important symbols/config:** `struct fdisk_sun_label`, `sun_operations`, `sun_parttypes`, `SUN_TAG_*`, `SUN_FLAG_*`, `SUN_MAXPARTITIONS`, `SUN_VTOC_VERSION`, `SUN_VTOC_SANITY`; geometry bounds configured in `fdisk_new_sun_label()`.
- **Dependencies:** `pt-sun.h` on-disk layout/checksum helpers, libfdisk ask/partition APIs, block geometry via `blkdev_get_sectors()`, endian helpers and low-level write helpers.
- **Integration role:** Acts as label driver for SPARC/Solaris-style partition tables, including default layout generation and compatibility warnings (notably “partition 3 whole disk” expectations).
- **Risks/edge cases:** `fdisk_sun_set_pcylcount()` appears logically wrong (`if (!rc) return rc;` prevents setting on success); `sun_write_disklabel()` mixes endian-converted value in arithmetic (`int a = cpu_to_be16(...)`) which looks error-prone; free-space/overlap validation logic is complex and partly conditional on `HAVE_QSORT_R`.
- **Study notes:** Trace `fetch_sun()` + `sun_add_partition()` together to understand placement decisions; compare `set_partition()` sector math with how `sun_get_partition()` reconstructs start from cylinder fields.

### `sources/base-system/util-linux/libfdisk/src/table.c`
- **Purpose:** Generic in-memory container for `fdisk_partition` objects, independent from on-disk labels; supports iteration, sorting, diffing, and synthetic freespace entries.
- **Important symbols/config:** `fdisk_new_table()/ref/unref/reset`, `fdisk_table_add/remove_partition`, iter APIs (`fdisk_table_next_partition`), `fdisk_get_partitions`, `fdisk_get_freespaces`, `fdisk_diff_tables`.
- **Dependencies:** libfdisk list/iterator macros, partition getters/flags, alignment helpers (`fdisk_align_lba*`), context geometry limits (`first_lba`, `last_lba`, `grain`).
- **Integration role:** Common abstraction layer between label-specific backends and higher-level consumers (UI/script logic, change tracking, allocation/free-space planning).
- **Risks/edge cases:** `fdisk_table_remove_partition()` assumes `pa` is linked to the target table (no membership guard); free-space insertion/order correctness depends on sorting and container/nested flags being consistent.
- **Study notes:** Key paths for behavior are `fdisk_get_freespaces()` and `check_container_freespace()`; they encode alignment policy and “ignore tiny gaps” logic that directly affects partition placement UX.

### `sources/base-system/util-linux/libfdisk/src/test.c`
- **Purpose:** Minimal shared harness for libfdisk test programs compiled with `TEST_PROGRAM`.
- **Important symbols/config:** `fdisk_run_test(struct fdisk_test *tests, int argc, char *argv[])`; expects CLI subcommand in `argv[1]`.
- **Dependencies:** `fdiskP.h` for test struct/debug init; libc `strcmp/printf/EXIT_*`.
- **Integration role:** Reused by per-file test mains (for example in `utils.c` and `version.c`) to dispatch named test handlers and standardize usage output.
- **Risks/edge cases:** Prints `"FAILED [rc=%d]"` without newline; usage path depends on `program_invocation_short_name` availability.
- **Study notes:** Simple dispatcher; useful mainly for understanding local self-test entry conventions.

### `sources/base-system/util-linux/libfdisk/src/utils.c`
- **Purpose:** Misc low-level helpers for device reads, first-sector buffer lifecycle, and partition device-name generation.
- **Important symbols/config:** `read_from_device()`, `fdisk_init_firstsector_buffer()`, `fdisk_read_firstsector()`, `fdisk_partname()`.
- **Dependencies:** Context/device fd from `fdisk_context`; path constants from `pathnames.h`; dm-name canonicalization; OS-dependent naming rules (`__GNU__` affects separator).
- **Integration role:** Core utility layer used by label drivers before probing/creating labels and when presenting partition node paths.
- **Risks/edge cases:** In `fdisk_init_firstsector_buffer()`, protected-region re-read return value is ignored, so read failures can be silently dropped; `fdisk_partname()` probes filesystem (`access`) and can race with dynamic device-node changes.
- **Study notes:** Review shared-buffer ownership logic (`parent` vs child context) to avoid double-free assumptions when contexts are nested.

### `sources/base-system/util-linux/libfdisk/src/version.c`
- **Purpose:** Exposes library version/features and converts dotted version strings to numeric code.
- **Important symbols/config:** `fdisk_parse_version_string()`, `fdisk_get_library_version()`, `fdisk_get_library_features()`, static `lib_version`/`lib_features`.
- **Dependencies:** `LIBFDISK_VERSION` macro and `ARRAY_SIZE`/`EINVAL` from libfdisk headers; `isdigit`.
- **Integration role:** Public metadata API for consumers/tests to detect runtime library version and compile-time feature flags.
- **Risks/edge cases:** Numeric parser is lossy (`"2.10.3"` -> `2103`) and stops at first non-digit; suitable for coarse comparisons, not semantic-version ordering semantics.
- **Study notes:** Straightforward file; main interest is API contract and feature list stability.

### `sources/base-system/util-linux/libfdisk/src/wipe.c`
- **Purpose:** Tracks requested wipe regions and performs signature wiping/collision detection (via libblkid when enabled).
- **Important symbols/config:** `struct fdisk_wipe`, `fdisk_set_wipe_area()`, `fdisk_do_wipe()`, `fdisk_check_collisions()`, `cxt->wipes`, `cxt->collision`, `cxt->pt_collision`.
- **Dependencies:** linked-list utilities, libfdisk context state, optional `libblkid` APIs (`blkid_probe_*`, `blkid_wipe_all`), string parsing for offsets.
- **Integration role:** Safety/cleanup layer used when rewriting labels: detect existing FS/PT signatures and optionally wipe target regions to reduce ambiguity.
- **Risks/edge cases:** Some error exits return before `blkid_free_probe()` (resource leak paths in both wipe and collision functions); wipe list matching is exact `(start,size)` only (no overlap coalescing).
- **Study notes:** Behavior is compile-time feature gated: with no `HAVE_LIBBLKID`, APIs become no-op/success stubs, which changes safety characteristics significantly.

