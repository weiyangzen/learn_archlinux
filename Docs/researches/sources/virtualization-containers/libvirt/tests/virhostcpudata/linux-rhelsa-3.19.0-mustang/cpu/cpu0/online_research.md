# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu0/online

Source group: `group-031230-575f04db3e9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu0/online`

**Purpose**
- Fixture for Linux sysfs CPU state, mirroring `/sys/devices/system/cpu/cpu0/online` in a libvirt host CPU test dataset.
- Content is `1`, meaning logical CPU0 is marked online/enabled in this captured host profile.

**Important symbols/configuration**
- Effective value: `1` (online).
- Located under dataset root used by `virhostcputest` sysfs-prefix setup (`virhostcpudata/linux-<...>`).
- Must remain consistent with aggregate CPU maps in sibling fixture files (observed `cpu/online = 0-7`, `cpu/present = 0-7`).

**Dependencies**
- Parsed via libvirt test/mocking paths that read sysfs-like CPU state (notably code paths around `virFileReadValueBitmap(... "%s/cpu/online" ...)` in `virhostcputest.c`).
- Semantically coupled with per-CPU topology files (`topology/core_id`, sibling lists) and global CPU range files in the same fixture tree.

**Integration role**
- Contributes per-CPU truth for host capability/NUMA/CPU enumeration tests that emulate a specific kernel+platform snapshot (`linux-rhelsa-3.19.0-mustang`).
- Helps ensure test behavior matches real sysfs expectations for online CPU handling.

**Risks**
- If changed to `0` (or malformed), fixture consistency may break versus `cpu/online` bitmap and expected signatures.
- Whitespace/format drift (non-numeric content) could trigger parser failures in strict sysfs-value readers.

**Study notes**
- This file is intentionally minimal: a scalar status flag, not a range bitmap.
- In this dataset, CPU0 is online and also its own thread sibling (`thread_siblings_list` shows `0`), consistent with a non-SMT core or fixture simplification for that logical CPU.

