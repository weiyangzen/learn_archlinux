# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/physical_line_partition

Source group: `group-030840-9b72aa469b04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/coherency_line_size)
- **Purpose:** Fixture value for sysfs cache line size at `cpu6/cache/index3`.
- **Important value:** `64` (bytes).
- **Dependencies/Integration:** Must stay consistent with `number_of_sets`, `ways_of_associativity`, and `size` when tests validate cache geometry.
- **Risks:** Wrong line size skews computed cache capacity and parser expectations.
- **Study notes:** Typical x86 cache line; useful anchor for sanity checks in capability conversion tests.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/id)
- **Purpose:** Cache instance identifier in the sysfs fixture.
- **Important value:** `0`.
- **Dependencies/Integration:** Consumed with `level/type` to distinguish cache objects during capability enumeration.
- **Risks:** Changing ID without coordinated fixture updates can break deterministic comparisons.
- **Study notes:** `id` is not the same as `index3`; keep that distinction explicit in parser reasoning.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/level)
- **Purpose:** Declares cache hierarchy level for this entry.
- **Important value:** `3` (L3).
- **Dependencies/Integration:** Drives libvirt logic that maps host cache topology into capability XML.
- **Risks:** Incorrect level misclassifies cache sharing and may affect resctrl-related topology interpretation.
- **Study notes:** Aligns with broad shared CPU mask/list, which is expected for last-level cache.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/number_of_sets)
- **Purpose:** Set count for cache geometry.
- **Important value:** `32768`.
- **Dependencies/Integration:** Used with line size and associativity to validate or derive total cache size.
- **Risks:** Inconsistent geometry causes test fixture self-contradiction.
- **Study notes:** `32768 * 15 * 64 = 31,457,280` bytes, matching `30720K` in `size`.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/physical_line_partition)
- **Purpose:** Sysfs cache partitioning factor.
- **Important value:** `1`.
- **Dependencies/Integration:** Multiplier in cache size geometry checks.
- **Risks:** Non-1 values require parser/test awareness; silent assumption of `1` can hide bugs.
- **Study notes:** Here it is neutral, so capacity derives directly from sets × ways × line size.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/shared_cpu_list)
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `0,2,4,...,46` (even CPUs).
- **Dependencies/Integration:** Must correspond to `shared_cpu_map`; influences topology and NUMA/cache-sharing interpretation in capabilities.
- **Risks:** List/map divergence can produce flaky or misleading test outcomes.
- **Study notes:** Indicates large shared LLC domain; good fixture for parser handling of long CPU lists.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/shared_cpu_map)
- **Purpose:** Bitmap-form CPU-sharing mask.
- **Important value:** `5555,55555555` (hex mask format).
- **Dependencies/Integration:** Binary equivalent of `shared_cpu_list`; parser may prefer one representation.
- **Risks:** Formatting/endian/chunk parsing errors are common in bitmap handling.
- **Study notes:** Pattern suggests alternating CPUs set, matching the even-CPU list.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/size)
- **Purpose:** Reported cache capacity string.
- **Important value:** `30720K`.
- **Dependencies/Integration:** Cross-validated against geometry fields and emitted into capability data structures/XML.
- **Risks:** Unit parsing (`K` vs KiB assumptions) can introduce off-by-1024 errors.
- **Study notes:** Matches computed size from sets/ways/line/partition, so fixture is internally consistent.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/type)
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies/Integration:** Affects how libvirt models cache capabilities (instruction/data split vs unified).
- **Risks:** Mislabeling changes semantic meaning of topology even if size/level are unchanged.
- **Study notes:** Unified LLC is expected for many modern CPUs; good baseline fixture value.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/uevent)
- **Purpose:** Placeholder for sysfs uevent content in this fixture.
- **Important value:** Empty file.
- **Dependencies/Integration:** Verifies parser/test behavior when optional sysfs metadata is absent.
- **Risks:** Code paths that assume non-empty content may fail unexpectedly.
- **Study notes:** Useful negative-case fixture; preserve emptiness intentionally.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index3/ways_of_associativity)
- **Purpose:** Cache associativity width.
- **Important value:** `15`.
- **Dependencies/Integration:** Core input for cache geometry and consistency checks with `size`.
- **Risks:** Unusual non-power-of-two associativity can expose assumptions in parser/math logic.
- **Study notes:** With `32768` sets and `64`-byte lines, this exactly produces `30720K`, reinforcing fixture coherence.

