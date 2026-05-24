# Research: sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-discard

Source group: `group-009346-3839ad97b5a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-basic`
- Purpose: Golden output for `lsblk` default/basic columns in a mixed-device setup that includes a multi-device bcachefs mount.
- Important symbols/configuration: Columns `NAME KNAME MAJ:MIN RM SIZE TYPE MOUNTPOINT`; `sdc1` and `sdc2` both mounted at `/mnt/test`, showing shared mountpoint behavior.
- Dependencies: Test fixture must provide SATA (`sda/sdb`), NVMe (`nvme0n1`), optical (`sr0`), and `scsi_debug`-like disk (`sdc`) with fixed partitioning.
- Integration role: Baseline for regression checks of device tree rendering and mountpoint reporting.
- Risks: Brittle against device renumbering, size formatting changes, or mount layout drift.
- Study notes: Compare with `...-mnt` to see how `MOUNTPOINT` vs `MOUNTPOINTS` expands shared mounts.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-discard`
- Purpose: Validates discard/trim capability reporting in the same bcachefs multi-device topology.
- Important symbols/configuration: `DISC-ALN DISC-GRAN DISC-MAX DISC-ZERO`; `sda` shows `512B/2G`, `sdb/sdc/sr0` show `0B`, `nvme0n1` shows larger `2T`.
- Dependencies: Kernel/sysfs discard attributes per block device.
- Integration role: Guards lsblk column plumbing for discard fields.
- Risks: Kernel/device-driver changes can alter discard maxima/granularity.
- Study notes: Useful to distinguish “supports discard but small max” vs “no discard (`0B`)”.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-mnt`
- Purpose: Checks filesystem type and mountpoint columns for multi-device bcachefs.
- Important symbols/configuration: `FSTYPE MOUNTPOINT MOUNTPOINTS`; both `sdc1` and `sdc2` are `bcachefs` on `/mnt/test`.
- Dependencies: Mounted filesystems (`vfat`, `ext4`, `xfs`, `bcachefs`) must exist in fixture.
- Integration role: Verifies lsblk mount aggregation and FSTYPE detection.
- Risks: Changes in mount namespace or probing order can alter displayed mountpoint fields.
- Study notes: This file is the clearest assertion that lsblk should repeat shared mount targets per member device.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-rw`
- Purpose: Validates read-ahead and write-same reporting.
- Important symbols/configuration: `RA WSAME`; notable variance (`sdb` `RA=8192`, `sdc` `RA=1024`, others `128`), all `WSAME=0B`.
- Dependencies: Queue attributes from `/sys/block/*/queue`.
- Integration role: Regression coverage for queue tunable columns.
- Risks: RA defaults are environment-specific and can shift with kernel tuning.
- Study notes: High-value for catching accidental unit/format regressions in queue output.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-state`
- Purpose: Captures runtime/device-state attributes across device classes.
- Important symbols/configuration: `RO RM HOTPLUG RAND STATE ROTA TYPE PKNAME SCHED`; NVMe state `live` with scheduler `none`, others mostly `running`/`bfq`.
- Dependencies: Scheduler/state exposure from kernel block layer.
- Integration role: Ensures lsblk maps kernel state and ancestry (`PKNAME`) correctly.
- Risks: Scheduler names and state strings are kernel-version dependent.
- Study notes: Good reference for rotational vs non-rotational behavior (`ROTA`).

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-topo`
- Purpose: Verifies topology/alignment related columns.
- Important symbols/configuration: `ALIGNMENT MIN-IO OPT-IO PHY-SEC LOG-SEC RQ-SIZE`; `sdc*` has `OPT-IO=524288`, NVMe has `RQ-SIZE=1023`.
- Dependencies: Sysfs queue topology attributes.
- Integration role: Protects formatting and propagation of topology values from parent to partitions.
- Risks: Queue values vary by driver/emulation and kernel.
- Study notes: Distinguish `MIN-IO` vs `OPT-IO`; this file tests both non-zero and zero cases.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-vendor`
- Purpose: Tests hardware identity columns.
- Important symbols/configuration: `MODEL VENDOR REV`; leaf partitions intentionally blank for identity fields.
- Dependencies: Device identification from ATA/SCSI/NVMe layers.
- Integration role: Confirms lsblk prints model/vendor only where expected.
- Risks: Model/revision strings are highly fixture-specific and can differ with emulators.
- Study notes: Useful for understanding normalization differences between ATA/SCSI and NVMe identity strings.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-multi-devs-bcachefs-zone`
- Purpose: Validates zoned-block-device classification output.
- Important symbols/configuration: Single `ZONED` column, all entries `none`.
- Dependencies: Kernel zoned reporting support.
- Integration role: Baseline for non-zoned environments.
- Risks: Running on zoned-capable fixtures would change expected values.
- Study notes: Acts as a negative-control test for zoned output path.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-lvm-basic`
- Purpose: Golden basic output for an LVM stack over multiple loop devices plus physical disks.
- Important symbols/configuration: Repeated mapping of `vg_foo.4059-lv_foo.4059` under `loop0..loop3`; `TYPE=lvm`.
- Dependencies: Device-mapper/LVM fixture with shared LV visibility through multiple PV loops.
- Integration role: Verifies tree rendering for DM/LVM relationships in default view.
- Risks: LVM naming or dm node numbering (`dm-0`) can be unstable across setups.
- Study notes: Key case for N:1 parent-child representation in lsblk output.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-lvm-discard`
- Purpose: Discard-capability expectations for LVM/loop plus disk/NVMe devices.
- Important symbols/configuration: Loop/LVM path shows `4K` granularity and `4G` max; SATA/NVMe retain prior device-specific values.
- Dependencies: Loop + dm discard forwarding behavior.
- Integration role: Confirms discard columns remain coherent through dm layers.
- Risks: dm/loop discard propagation can vary by kernel and LVM config.
- Study notes: Compare LV discard values with underlying loop devices for pass-through behavior.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-lvm-rw`
- Purpose: Read/write queue attribute snapshot for simple LVM scenario.
- Important symbols/configuration: Uniform `RA=128`, `WSAME=0B` across loop, LVM, and block devices.
- Dependencies: Queue attribute defaults in fixture.
- Integration role: Sanity baseline for `-o RA,WSAME` under dm layering.
- Risks: Small config changes can alter RA and break strict textual comparisons.
- Study notes: Less about diversity, more about stable formatting across types.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-lvm-state`
- Purpose: Captures state/scheduler metadata when LVM-on-loop is present.
- Important symbols/configuration: Loop devices `mq-deadline`, SATA `cfq`, NVMe `none`; LV rows show `TYPE=lvm`, `PKNAME=loopX`.
- Dependencies: Block scheduler availability and dm stacking.
- Integration role: Tests correct inheritance/association for dm nodes and parent names.
- Risks: Scheduler defaults changed across kernel generations; high fragility.
- Study notes: Strong example of mixed scheduler ecosystems in one output.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-lvm-topo`
- Purpose: Topology snapshot for loop+LVM+disk tree.
- Important symbols/configuration: Loop `RQ-SIZE=256`, LV `RQ-SIZE=128`, NVMe `RQ-SIZE=1023`.
- Dependencies: Queue topology values from loop, dm, and native devices.
- Integration role: Ensures lsblk reads topology per layer, not only physical parent.
- Risks: dm topology computation and queue defaults can differ by kernel.
- Study notes: Good case for observing topology transformation through virtual block layers.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-lvm-vendor`
- Purpose: Vendor/model field expectations with virtual and physical devices mixed.
- Important symbols/configuration: Loop/LVM entries blank for identity; physical disks populated.
- Dependencies: Model/vendor retrieval path per device type.
- Integration role: Guards against printing bogus identity for synthetic block devices.
- Risks: Minor formatting differences (spaces/truncation) can be version-sensitive.
- Study notes: Highlights that partitions intentionally inherit no separate model/vendor text.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-lvm-zone`
- Purpose: Zoned status baseline in LVM scenario.
- Important symbols/configuration: All `ZONED=none`, including loop and dm nodes.
- Dependencies: Zoned capability reporting for base devices and dm.
- Integration role: Confirms zoned column emission across virtual stacks.
- Risks: Zoned-aware dm support or fixture changes could invalidate all-`none` expectation.
- Study notes: Negative-control matrix entry for zoned output with virtual devices.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-nvme-basic`
- Purpose: Baseline basic listing for a simpler SATA+NVMe host without LVM complexity.
- Important symbols/configuration: Standard partition tree; NVMe has `p1/p2/p3` with `/home` and `/home/test` mounts.
- Dependencies: Stable partition table and mount setup.
- Integration role: Core non-LVM, non-bcachefs comparison point.
- Risks: Mountpoint and size changes are common break causes.
- Study notes: Use this as the control case when diagnosing failures in more complex fixtures.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-nvme-discard`
- Purpose: Discard reporting for simple NVMe topology.
- Important symbols/configuration: SATA `2G` max discard, NVMe `2T`, secondary disk no discard (`0B`).
- Dependencies: Device queue discard attributes.
- Integration role: Confirms per-device discard differences in basic topology.
- Risks: Driver updates may alter reported `DISC-MAX`.
- Study notes: Mirrors patterns seen in other scenarios, so useful for cross-fixture consistency checks.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-nvme-rw`
- Purpose: Read-ahead/write-same output in simple NVMe scenario.
- Important symbols/configuration: Uniform `RA=128`, all `WSAME=0B`.
- Dependencies: Queue defaults and lsblk formatting.
- Integration role: Minimal sanity test for `RA/WSAME` without virtual devices.
- Risks: Environment tuning can drift RA from expected static value.
- Study notes: Good “low-noise” baseline to isolate formatting regressions.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-nvme-state`
- Purpose: Runtime state and scheduler view for simple NVMe setup.
- Important symbols/configuration: SATA `cfq`, NVMe `none`, `STATE` shows `running` vs `live`.
- Dependencies: Kernel block state/scheduler exposure.
- Integration role: Regression guard for `STATE`, `SCHED`, `ROTA`, and `PKNAME`.
- Risks: Scheduler naming/default policy changes are a common portability issue.
- Study notes: Compare against LVM/`bfq` variants to understand fixture-dependent scheduler outputs.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-nvme-topo`
- Purpose: Topology column expectations for simple NVMe fixture.
- Important symbols/configuration: NVMe `RQ-SIZE=1023` vs SATA `128`; all sectors `512`.
- Dependencies: Queue topology sysfs values.
- Integration role: Validates consistent topology rendering for both SATA and NVMe partitions.
- Risks: Kernel/firmware can change queue-size/topology exposure.
- Study notes: Helpful for verifying partition rows inherit same topology metrics as parent device in this fixture.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-nvme-vendor`
- Purpose: Identity string expectations in simple NVMe scenario.
- Important symbols/configuration: `MODEL VENDOR REV` populated for disks, blank for partitions.
- Dependencies: ATA/NVMe identify data path.
- Integration role: Ensures stable vendor/model formatting for a common non-virtual setup.
- Risks: Firmware/model string differences across hardware/emulation.
- Study notes: Validate spacing/truncation behavior if parser changes around fixed-width columns.

### `sources/base-system/util-linux/tests/expected/lsblk/lsblk-simple-nvme-zone`
- Purpose: Zoned status baseline for simple NVMe scenario.
- Important symbols/configuration: All rows `ZONED=none`.
- Dependencies: Zoned attribute availability from kernel.
- Integration role: Confirms zoned output path remains stable in basic environment.
- Risks: Zoned hardware or kernel config changes can flip values.
- Study notes: Serves as a straightforward non-zoned reference across SATA and NVMe.

