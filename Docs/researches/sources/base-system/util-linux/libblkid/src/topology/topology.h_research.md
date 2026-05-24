# Research: sources/base-system/util-linux/libblkid/src/topology/topology.h

Source group: `group-009248-cf4dca86b0ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/libblkid/src/topology/dm.c`
- Purpose: Fallback topology probe for device-mapper devices on older systems lacking usable sysfs topology.
- Important symbols/configuration: `is_dm_device()`, `probe_dm_tp()`, `dm_tp_idinfo`; scans fixed `dmsetup` paths and runs `dmsetup table -j <maj> -m <min>`.
- Dependencies: `blkid_driver_has_major`, `blkid_probe_get_devno`, `drop_permissions`, topology setters; process APIs (`pipe/fork/execv/fdopen/fscanf`).
- Integration role: One of the topology chain probers; sets `MINIMUM_IO_SIZE` and `OPTIMAL_IO_SIZE` when DM target is `striped`.
- Risks: Parser is format-specific (`"%lld %lld striped %d %d"`), so non-striped or changed output yields no data; no `wait()` for child; error path does not explicitly close `dmpipe[1]`.
- Study notes: Units are 512-byte sectors from `dmsetup`, converted via `<< 9`.

### FILE: `sources/base-system/util-linux/libblkid/src/topology/evms.c`
- Purpose: Fallback topology probe for EVMS devices via EVMS-specific ioctl.
- Important symbols/configuration: `EVMS_MAJOR` (`117`), `EVMS_GET_STRIPE_INFO`, `struct evms_stripe_info { size, width }`, `probe_evms_tp()`.
- Dependencies: Kernel ioctl interface on `pr->fd`, blkid topology setters, major-device detection.
- Integration role: Supplies min/optimal I/O for EVMS-backed block devices when sysfs path is unavailable.
- Risks: EVMS is legacy; ioctl may not exist/return data; strict major matching can miss unusual mappings.
- Study notes: `size` is in 512-byte blocks, converted with `<< 9`; optimal size = `size * width`.

### FILE: `sources/base-system/util-linux/libblkid/src/topology/ioctl.c`
- Purpose: Generic topology probe using block-device ioctls.
- Important symbols/configuration: `probe_ioctl_tp()` calls `BLKALIGNOFF`, `BLKIOMIN`, `BLKIOOPT`, `BLKPBSZGET`, `BLKGETDISKSEQ`.
- Dependencies: Linux block ioctl ABI and topology setters (`alignment/min/optimal/physical/diskseq`).
- Integration role: Second probe after sysfs in the chain; broad fallback path.
- Risks: Probe exits on first ioctl failure (`return 1`), so partial data is not kept from this prober.
- Study notes: Any setter error returns `-1` (hard error) versus `1` for “no topology from this backend”.

### FILE: `sources/base-system/util-linux/libblkid/src/topology/lvm.c`
- Purpose: Fallback topology probe for classic LVM devices by parsing `lvdisplay` output.
- Important symbols/configuration: `LVM_BLK_MAJOR` (`58` default), `is_lvm_device()`, `probe_lvm_tp()`, fixed `lvdisplay` search paths.
- Dependencies: `blkid_devno_to_devname`, `drop_permissions`, `fork/exec`, line parsing of `lvdisplay`.
- Integration role: Adds stripe-derived min/optimal I/O when LVM metadata is not otherwise exported.
- Risks: Output parsing is locale/format fragile (`"Stripes"` and `"Stripe size (KByte)"` literals); relies on external binary presence.
- Study notes: Stripe size is parsed in KiB and converted with `<< 10`; requires `stripes != 0` to accept result.

### FILE: `sources/base-system/util-linux/libblkid/src/topology/md.c`
- Purpose: Fallback topology probe for Linux MD RAID arrays via `GET_ARRAY_INFO` ioctl.
- Important symbols/configuration: `MD_MAJOR` (`9`), `struct md_array_info` (notably `level`, `raid_disks`, `chunk_size`), `probe_md_tp()`.
- Dependencies: Device resolution (`blkid_devno_to_wholedisk`, `blkid_devno_to_devname`), ioctl ABI, topology setters.
- Integration role: Computes RAID-aware min/optimal I/O for md devices, including partition-to-whole-disk handling.
- Risks: Supports only selected levels (`0/1/4/5/6/10`); linear/others are ignored; correctness depends on `raid_disks` adjustment logic.
- Study notes: For RAID5/6 it subtracts parity disks from width before optimal-size calculation.

### FILE: `sources/base-system/util-linux/libblkid/src/topology/sysfs.c`
- Purpose: Primary Linux topology probe reading sysfs attributes.
- Important symbols/configuration: `topology_vals[]` maps sysfs attrs to setters (`alignment_offset`, `minimum_io_size`, `optimal_io_size`, `physical_block_size`, `dax`, `diskseq`).
- Dependencies: util-linux sysfs/path APIs (`ul_new_sysfs_path`, `ul_path_access`, `ul_path_read_u64/s64`, `sysfs_blkdev_set_parent`), blkid setters.
- Integration role: First prober in chain; can fall back to parent whole-disk attributes for partitions.
- Risks: Missing attributes are silently skipped; success requires at least one value set; parent redirection is attempted once.
- Study notes: `count` tracks successful set operations; return `0` only if at least one topology field was set.

### FILE: `sources/base-system/util-linux/libblkid/src/topology/topology.c`
- Purpose: Topology subsystem core: probe orchestration, value storage/export, and public getters/setters.
- Important symbols/configuration: `struct blkid_struct_topology`, `idinfos[]` probe order (`sysfs`, `ioctl`, `md`, `dm`, `lvm`, `evms`), `topology_drv`.
- Dependencies: blkid chain framework (`blkid_probe_get_chain`, `blkid_probe_sprintf_value`, `blkid_probe_get_binary_data`, etc.).
- Integration role: Runs probe loop, resets chain state, accepts first “complete” result, then always sets logical sector size via `BLKSSZGET` path.
- Risks: “Complete” means only `MINIMUM_IO_SIZE` present, so other fields may remain unset; zero values are intentionally dropped; negative alignment offset from kernel is masked to zero.
- Study notes: Dual interface design:
  - Binary mode writes into `struct blkid_struct_topology`.
  - Text mode emits NAME=value tags.
  - `DISKSEQ` and `DAX` are newer fields.

### FILE: `sources/base-system/util-linux/libblkid/src/topology/topology.h`
- Purpose: Internal header exposing topology setter APIs and Linux prober `idinfo` symbols.
- Important symbols/configuration: declarations for `blkid_topology_set_*` and externs for `ioctl/md/evms/sysfs/dm/lvm` probers under `__linux__`.
- Dependencies: `blkidP.h` for core blkid internal types/macros.
- Integration role: Shared contract between topology core and individual probe backends.
- Risks: Linux-guarded externs mean non-Linux builds must not reference these symbols.
- Study notes: Minimal surface area; mostly linkage glue for modular probe backends.

