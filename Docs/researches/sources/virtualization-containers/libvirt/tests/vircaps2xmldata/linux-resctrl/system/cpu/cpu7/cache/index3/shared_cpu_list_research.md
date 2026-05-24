# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index3/shared_cpu_list

Source group: `group-030953-0774aedf5835`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index3/id`
- **Purpose:** Test fixture value for cache `id` in a mocked Linux sysfs tree used by libvirt capability parsing tests.
- **Important symbol/config:** `1` identifies this cache instance (typically shared cache domain identifier in sysfs-style data).
- **Dependencies:** Interpreted together with sibling files under `index3` (`level`, `type`, `size`, sharing fields).
- **Integration role:** Helps `vircaps2xml` tests verify stable XML generation from resctrl/cache topology input.
- **Risks:** If `id` is inconsistent with sharing masks/lists, tests may encode unrealistic topology assumptions.
- **Study notes:** Treat as opaque fixture data unless validating topology coherence across all cache entries.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this cache index in test input.
- **Important symbol/config:** `3` indicates L3 cache.
- **Dependencies:** Must align with `size`, `type`, and CPU sharing files for believable L3 behavior.
- **Integration role:** Drives parser logic that distinguishes per-level cache reporting in generated capabilities XML.
- **Risks:** Wrong level can misclassify cache in output and hide parser regressions.
- **Study notes:** In Linux cacheinfo fixtures, `index*` does not guarantee level; `level` is authoritative.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU set sharing this cache in fixture data.
- **Important symbol/config:** `6-11` means CPUs 6 through 11 share this cache.
- **Dependencies:** Should correspond to `shared_cpu_map` bitmask and cache `id`.
- **Integration role:** Used to validate that libvirt maps shared cache domains correctly.
- **Risks:** Divergence from map form can cause ambiguous fixture intent or parser edge-case behavior.
- **Study notes:** Useful for quick manual checks; compare with hex map for consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index3/shared_cpu_map`
- **Purpose:** Hex bitmask form of CPUs sharing this cache, mirroring Linux sysfs format.
- **Important symbol/config:** `fc0` corresponds to bits for CPUs 6–11 set.
- **Dependencies:** Must match `shared_cpu_list` and overall CPU topology fixture.
- **Integration role:** Exercises parser handling of mask-based CPU sharing data.
- **Risks:** Bit-order/width misunderstandings can produce silent topology misreads.
- **Study notes:** Keep list+map dual representation synchronized when editing fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index3/size`
- **Purpose:** Cache capacity input for this cache entry in tests.
- **Important symbol/config:** `15360K` (15 MiB) encoded in Linux-style unit suffix.
- **Dependencies:** Interacts with `level=3` and `type=Unified` to represent a shared L3 cache.
- **Integration role:** Validates size parsing/normalization in capabilities conversion.
- **Risks:** Unit parsing assumptions (`K`) may differ across code paths if not consistently handled.
- **Study notes:** Good candidate for boundary/unit-format regression tests (`K`, `M`, unusual values).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index3/type`
- **Purpose:** Defines cache type for this fixture node.
- **Important symbol/config:** `Unified` indicates combined instruction/data cache.
- **Dependencies:** Semantically tied to `level` and sharing information.
- **Integration role:** Ensures XML output reflects cache type classification from sysfs-like inputs.
- **Risks:** Type string mismatches/casing differences may break strict parsers or expected XML diffs.
- **Study notes:** Check whether parser normalizes known sysfs values (`Data`, `Instruction`, `Unified`).

