# Research: sources/base-system/util-linux/lsblk-cmd/Makemodule.am

Source group: `group-009276-0cd5890e7ad0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/lsblk-cmd/Makemodule.am`

- **Purpose**: Autotools build wiring for `lsblk` when `BUILD_LSBLK` is enabled.
- **Important symbols/config**:
  - `bin_PROGRAMS += lsblk`
  - `lsblk_SOURCES`: `lsblk.c`, `mnt.c`, `properties.c`, `devtree.c`, `lsblk.h`
  - `lsblk_LDADD`: `libblkid`, `libmount`, `libcommon`, `libsmartcols`, `libtcolors`, plus `$(UDEV_LIBS)` if `HAVE_UDEV`
  - `lsblk_CFLAGS`: include dirs for blkid/mount/smartcols
- **Dependencies**: util-linux internal libs + optional udev linkage.
- **Integration role**: Defines the executable composition and manpage packaging in autotools pipeline.
- **Risks**: Feature skew if Meson/autotools lists diverge; optional udev changes behavior and runtime data fidelity.
- **Study notes**: Cross-check with `meson.build` during maintenance to avoid missing source additions.

---

## FILE: `sources/base-system/util-linux/lsblk-cmd/devtree.c`

- **Purpose**: Core in-memory graph/tree management for block devices and dependencies (parents/children, roots, dedup, pktcdvd mapping).
- **Important symbols/config**:
  - Lifecycle: `lsblk_new_device`, `lsblk_ref_device`, `lsblk_unref_device`; `lsblk_new_devtree`, `lsblk_unref_devtree`
  - Relationship APIs: `lsblk_device_new_dependence`, `lsblk_device_next_child/parent`, root/device add/remove/iterate
  - Dedup: `lsblk_devtree_deduplicate_devices()` using per-device `dedupkey`
  - pktcdvd special case: `/sys/class/pktcdvd/device_map` parsing and mate lookup
- **Dependencies**:
  - list macros (`list.h`), iterator macros from `lsblk.h`
  - sysfs/path helpers (`sysfs.h`, `pathnames.h`)
  - property/filesystem cleanup hooks from other modules
- **Integration role**: Shared structural backbone between probing (`lsblk.c`) and output traversal; enables N:M device relationships and merge/dedup behavior.
- **Risks**:
  - Recursive traversal in dedup/child walking may deepen on complex stacks.
  - Roots list intentionally not refcounted; correctness depends on devices list ownership discipline.
  - Duplicate checks are linear scans; large topologies may incur overhead.
- **Study notes**:
  - Understand `lsblk_devdep` dual-link design (`parent->childs` and `child->parents`).
  - Dedup semantics intentionally keep partition entries when key equals whole-disk key.

---

## FILE: `sources/base-system/util-linux/lsblk-cmd/lsblk.8.adoc`

- **Purpose**: AsciiDoc source of `lsblk(8)` manual, documenting behavior, options, output contracts, and exit codes.
- **Important symbols/config**:
  - Stability warning: default columns/output may change; scripts should use explicit `--output` (+ `--list`).
  - Tree/JSON rule: `children[]` only with `NAME` column or `--tree`.
  - Experimental features: `--filter`, `--highlight`, `--ct`, `--ct-filter`.
  - `--properties-by` order and semantics (`file,udev,blkid` default).
- **Dependencies**: Includes shared man fragments (`man-common/*.adoc`) and release substitution.
- **Integration role**: User-facing contract for options implemented in `lsblk.c`, `mnt.c`, `properties.c`, `devtree.c`.
- **Risks**: Documentation drift vs implementation (especially experimental/filter/counter behavior).
- **Study notes**: Treat as authoritative for CLI semantics and backward-compat expectations.

---

## FILE: `sources/base-system/util-linux/lsblk-cmd/lsblk.c`

- **Purpose**: Main program logic: parse CLI, discover devices via sysfs, assemble dependency tree, fetch per-column data, filter/sort/format via libsmartcols, print output.
- **Important symbols/config**:
  - Column model: `enum COL_*`, `infos[]` metadata (name/help/type/format flags).
  - Output mode flags: `LSBLK_*` (`TREE`, `RAW`, `JSON`, `EXPORT`, etc.).
  - Global state: `struct lsblk *lsblk`.
  - Discovery flow:
    - `process_all_devices()` (`/sys/block`) and inverse variant (`/sys/dev/block`)
    - `process_dependencies()`, `process_partitions()`
  - Data extraction: `device_get_data()` maps each `COL_*` to sysfs/properties/mount data.
  - Advanced features: dedup (`-E`), filter/highlight (`-Q`, `--highlight`), counters (`--ct*`), tree merge (`-M`), sortable raw numeric userdata.
- **Dependencies**:
  - `libblkid`, `libmount`, `libsmartcols`, util-linux helpers (`sysfs`, path, colors, buffer, optutils, etc.)
  - Internal modules: `devtree`, `mnt`, `properties`
- **Integration role**: Orchestrator tying probing, enrichment, topology modeling, and presentation.
- **Risks**:
  - Very large switch and mixed concerns increase regression risk on new columns/options.
  - Sysfs/runtime state races (device churn) can yield partial data.
  - Hidden columns auto-added for sort/dedup/filter can surprise maintainers if not tracked.
  - Recursive dependency walk may be costly on dense mapper/RAID graphs.
- **Study notes**:
  - Start debugging from `main()` option handling, then `process_*`, then `devtree_to_scols()`.
  - `force_tree_order` behavior is key for `--list` with parsable outputs (`--raw/--pairs`) and inverse mode.

---

## FILE: `sources/base-system/util-linux/lsblk-cmd/lsblk.h`

- **Purpose**: Shared types, flags, iterators, and cross-module function contracts for `lsblk`.
- **Important symbols/config**:
  - Debug mask macros (`LSBLK_DEBUG_*`, `DBG*`)
  - `struct lsblk` runtime context (modes, filters, counters, table, probing methods)
  - Core models: `lsblk_device`, `lsblk_devdep`, `lsblk_devtree`, `lsblk_devprop`
  - Probing method enum: `LSBLK_METHOD_{NONE,UDEV,BLKID,FILE}`
  - Iterator API/macros: `lsblk_iter`, `LSBLK_ITER_*`
- **Dependencies**: libsmartcols/libmount headers + util-linux infrastructure headers.
- **Integration role**: ABI-like internal contract between `lsblk.c`, `devtree.c`, `mnt.c`, `properties.c`.
- **Risks**:
  - Bitfield/state flags are dense; subtle interactions possible.
  - Comment typo (`sunknown`) hints at minor maintenance debt.
- **Study notes**: Read this first to map ownership/refcount expectations before tracing C files.

---

## FILE: `sources/base-system/util-linux/lsblk-cmd/meson.build`

- **Purpose**: Meson-side source/manpage list declarations for `lsblk`.
- **Important symbols/config**:
  - `lsblk_sources` mirrors key C/H files.
  - `lsblk_manadocs` includes `lsblk.8.adoc`.
- **Dependencies**: Meson top-level build scripts consume these variables.
- **Integration role**: Parallel build-system definition to `Makemodule.am`.
- **Risks**: Drift from autotools lists can produce inconsistent builds/docs across build systems.
- **Study notes**: Keep synchronized with `Makemodule.am` when adding/removing files.

---

## FILE: `sources/base-system/util-linux/lsblk-cmd/mnt.c`

- **Purpose**: Mount/swap association layer for devices, including multi-device filesystem handling.
- **Important symbols/config**:
  - Core APIs: `lsblk_device_get_filesystems()`, `lsblk_device_get_mountpoint()`, init/deinit.
  - Caches: global `mtab`, `swaps`, `mntcache`.
  - Multi-device grouping (`fs_devs_*`) for:
    - Btrfs (`/sys/fs/btrfs/<uuid>/devices`)
    - ZFS (pool inference from mountinfo source)
    - Bcachefs (`/sys/fs/bcachefs/<uuid>/dev-*/block`)
  - Propagates mount entries to all group members when mountinfo lists only subset devices.
- **Dependencies**:
  - libmount table/iter/fs APIs
  - fs properties from `properties.c` (notably ZFS member detection)
- **Integration role**: Supplies `MOUNTPOINT`/`MOUNTPOINTS`/`FSROOTS` data consumed by `lsblk.c`.
- **Risks**:
  - Global mutable caches are not thread-safe (acceptable for single-process CLI).
  - Multi-device heuristics rely on sysfs/mountinfo conventions; corner cases possible.
  - Potential duplication if group cache logic or mount matching rules evolve.
- **Study notes**:
  - Key fallback chain: direct devno/srcpath match → swap/srcpath lookup → multi-device group propagation.

---

## FILE: `sources/base-system/util-linux/lsblk-cmd/properties.c`

- **Purpose**: Device metadata probing (filesystem, partition, identity, ownership in sysroot mode) via configurable methods.
- **Important symbols/config**:
  - Method pipeline: `lsblk_set_properties_method()` + `lsblk_device_get_properties()`
  - Probers:
    - udev (`get_properties_by_udev`) when built with `HAVE_LIBUDEV`
    - blkid (`get_properties_by_blkid`) root-only direct probing fallback
    - fake file (`get_properties_by_file`) for `--sysroot`
  - Request flags in `lsblk_device` prevent repeated probing (`*_requested`).
  - Partition-type translation: `lsblk_parttype_code_to_string()` with MBR/GPT tables.
- **Dependencies**:
  - `libudev` (optional), `libblkid`
  - util-linux helpers (`mangle`, `strutils`, path helpers)
  - generated/include tables `pt-mbr-partnames.h`, `pt-gpt-partnames.h`
- **Integration role**: Feeds many `lsblk` columns (`FSTYPE`, `UUID`, `PTTYPE`, `WWN`, `MODEL`, etc.) and supports offline sysroot inspection.
- **Risks**:
  - If probing order is changed, output fidelity/perf/permission behavior changes.
  - blkid probing skipped for non-root or zero-size devices, creating environment-dependent blanks.
  - udev availability/build-time toggles alter behavior significantly.
- **Study notes**:
  - Understand precedence and stop conditions in `properties_by[]`; `file` in `--sysroot` is special and short-circuits.

