# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index0/shared_cpu_list

Source group: `group-030920-adc39b724797`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index0/id`
- **Purpose:** Fixture value for cache instance ID in a mocked Linux sysfs cache tree (`cpu2/cache/index0`).
- **Important symbol/value:** `2` (cache identifier as exposed by kernel sysfs).
- **Dependencies:** Consumed with sibling cache attributes (`level`, `type`, `size`, sharing files) by libvirt test logic that parses host cache topology.
- **Integration role:** Helps validate that `vircaps2xml` handling preserves per-cache identity when building capabilities/resctrl-related XML data.
- **Risks:** If IDs are inconsistent with expected topology in the fixture set, tests can pass/fail for the wrong reason (topology mismatch vs parser bug).
- **Study notes:** In Linux cache sysfs, `id` is topology metadata, not size/type; interpret only in combination with the rest of `index0/*`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index0/level`
- **Purpose:** Encodes cache hierarchy level for this mocked cache entry.
- **Important symbol/value:** `1` (L1 cache).
- **Dependencies:** Interpreted together with `type` (`Data`) to classify this as L1D.
- **Integration role:** Drives capability generation logic that groups/labels caches by level.
- **Risks:** Wrong level value would distort hierarchy in generated XML and could hide regressions in cache-level mapping code.
- **Study notes:** `index0` is commonly L1 data on Linux, but tests should rely on file content (`level` + `type`), not index naming assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache in the fixture.
- **Important symbol/value:** `2` (only CPU 2 shares this cache).
- **Dependencies:** Should align with `shared_cpu_map` (`004`) for the same cache object.
- **Integration role:** Validates parser behavior for cache-sharing topology, relevant for resctrl/capability placement decisions.
- **Risks:** Divergence between list and bitmap representations can cause ambiguous expected behavior in tests.
- **Study notes:** Single-CPU sharing implies private cache at this topology level in the mocked environment.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index0/shared_cpu_map`
- **Purpose:** Bitmap-form CPU sharing mask for the mocked cache.
- **Important symbol/value:** `004` (bitmask indicating CPU 2).
- **Dependencies:** Must be semantically consistent with `shared_cpu_list` value `2`.
- **Integration role:** Exercises parser support for kernel-style hexadecimal CPU maps in sysfs.
- **Risks:** Parsing bugs around leading zeros/hex interpretation are easy to miss with small fixtures.
- **Study notes:** This is a compact topology encoding; useful for testing conversion paths that prefer bitmasks over lists.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index0/size`
- **Purpose:** Provides cache capacity for the mocked cache entry.
- **Important symbol/value:** `32K`.
- **Dependencies:** Parsed with `level/type` to represent L1D cache characteristics in capabilities output.
- **Integration role:** Confirms unit-suffixed size parsing/normalization in libvirt test coverage.
- **Risks:** Unit parsing (`K`, `M`) can be error-prone; malformed handling could silently alter reported cache sizes.
- **Study notes:** Keep fixture units consistent with Linux sysfs conventions to avoid parser branch ambiguity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu2/cache/index0/type`
- **Purpose:** Declares cache functional type in fixture data.
- **Important symbol/value:** `Data`.
- **Dependencies:** Combined with `level=1` identifies this cache as L1 data cache (L1D).
- **Integration role:** Supports validation of type-specific cache modeling in `vircaps2xml` output.
- **Risks:** Type token casing/string matching can break parsing if code expects exact kernel text.
- **Study notes:** Distinguish from `Instruction`/`Unified` cache types when reasoning about topology and sharing behavior.

