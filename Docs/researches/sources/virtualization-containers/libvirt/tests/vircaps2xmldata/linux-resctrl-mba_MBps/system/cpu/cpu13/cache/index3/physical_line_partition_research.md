# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/physical_line_partition

Source group: `group-030567-94dbd8947b22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for L3 cache line size in the fake sysfs tree used by `vircaps2xml` tests.
- **Important value:** `64` (bytes).
- **Dependencies / integration:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache geometry.
- **Risks / study notes:** If this diverges from sibling geometry fields, capacity math and emitted capabilities can become inconsistent.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/id`
- **Purpose:** Cache ID for this cache index entry.
- **Important value:** `1`.
- **Dependencies / integration:** Used with `level=3` and sharing fields to distinguish/cache-group this L3 instance.
- **Risks / study notes:** Ambiguous IDs across fixtures could confuse parser expectations when grouping caches.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `3` (L3).
- **Dependencies / integration:** Drives mapping into L3 capability XML nodes; interpreted alongside `type` and sharing masks.
- **Risks / study notes:** Wrong level would misclassify topology in generated host capabilities.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/number_of_sets`
- **Purpose:** Set count for this cache.
- **Important value:** `32768`.
- **Dependencies / integration:** Combined with line size and associativity for total size consistency checks.
- **Risks / study notes:** Geometry mismatch risk if not aligned with `size` (`30720K`).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/physical_line_partition`
- **Purpose:** Partition factor in cache-size geometry.
- **Important value:** `1`.
- **Dependencies / integration:** Multiplier in capacity formula with sets/ways/line size.
- **Risks / study notes:** Non-`1` values are easy to mishandle if parser assumes default behavior.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value:** `1,3,5,...,47` (odd CPUs).
- **Dependencies / integration:** Must align with `shared_cpu_map`; used for topology/share-domain export.
- **Risks / study notes:** List/map divergence is a key fixture integrity risk.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies / integration:** Binary-equivalent representation of `shared_cpu_list`; parser may prefer one form.
- **Risks / study notes:** Hex mask parsing/endian assumptions are a common source of topology bugs in tests.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/size`
- **Purpose:** Reported cache capacity string.
- **Important value:** `30720K`.
- **Dependencies / integration:** Should match derived geometry: `32768 * 15 * 64 * 1 = 31,457,280 bytes = 30 MiB`.
- **Risks / study notes:** Unit interpretation (`K` in sysfs context) must stay consistent with expected XML output.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies / integration:** Affects how capabilities describe instruction/data cache behavior at L3.
- **Risks / study notes:** Incorrect type can change semantic interpretation of the cache node.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs-like fixture.
- **Important value:** empty content.
- **Dependencies / integration:** Tests parser tolerance for absent/non-essential metadata.
- **Risks / study notes:** Empty file handling should remain non-fatal.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/cache/index3/ways_of_associativity`
- **Purpose:** Associativity of this cache.
- **Important value:** `15` ways.
- **Dependencies / integration:** Capacity geometry field with `line_size`, `sets`, and partition; informs realistic L3 modeling.
- **Risks / study notes:** Non-power-of-two associativity is valid but can expose assumptions in code/tests.

