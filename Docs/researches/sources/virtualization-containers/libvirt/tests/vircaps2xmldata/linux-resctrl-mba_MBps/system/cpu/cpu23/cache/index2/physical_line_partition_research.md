# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/physical_line_partition

Source group: `group-030643-0a616bb91575`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/coherency_line_size`
- **Purpose:** Captures sysfs cache coherency line size for CPU23 cache index2 in this libvirt test fixture.
- **Important symbol/config:** `64` bytes.
- **Dependencies:** Read alongside `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- **Integration role:** Input to capability parsing (`vircaps2xml`) so generated XML reflects host cache line granularity.
- **Risks:** Unit confusion (bytes vs bits) or parser assumptions about defaults.
- **Study notes:** With other fields, geometry checks out (`64 * 2048 * 16 = 2 MiB`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/id`
- **Purpose:** Encodes kernel-provided cache ID for this cache instance.
- **Important symbol/config:** `70`.
- **Dependencies:** Correlates with shared topology fields (`shared_cpu_list`, `shared_cpu_map`) and cache-level metadata.
- **Integration role:** Lets parser preserve/cache-identity semantics in generated capabilities.
- **Risks:** Treating ID as globally stable across machines can break portability of test assumptions.
- **Study notes:** Best interpreted as fixture-local topology identifier, not a universal constant.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/level`
- **Purpose:** Defines cache hierarchy level.
- **Important symbol/config:** `2` (L2).
- **Dependencies:** Should align with expected L2 attributes (`size`, `type`, sharing pattern).
- **Integration role:** Drives where this cache appears in capability XML hierarchy.
- **Risks:** Mis-parsing numeric level as string label could misclassify cache tier.
- **Study notes:** Combined with `Unified`, this models a unified L2 slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/number_of_sets`
- **Purpose:** Captures set count for the cache.
- **Important symbol/config:** `2048`.
- **Dependencies:** Used with line size, associativity, and partition count to validate total size.
- **Integration role:** Supports detailed cache geometry export in capabilities processing.
- **Risks:** If parser ignores this, it may lose fidelity or fail internal consistency checks.
- **Study notes:** Geometry is internally consistent with `size=2048K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/physical_line_partition`
- **Purpose:** Reports physical line partition factor from sysfs.
- **Important symbol/config:** `1`.
- **Dependencies:** Multiplies into cache size formula with line/set/ways fields.
- **Integration role:** Ensures parser can consume full Linux cacheinfo schema, even when value is trivial.
- **Risks:** Hardcoding assumption of `1` in code may fail on uncommon hardware.
- **Study notes:** Here it is neutral (no effective partition multiplier).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing list for this cache.
- **Important symbol/config:** `23,47`.
- **Dependencies:** Should match bitmask in `shared_cpu_map`.
- **Integration role:** Validates topology parsing for cache sharing (likely SMT siblings sharing L2 in this fixture).
- **Risks:** Parser bugs around list parsing (commas/ranges) can misrepresent topology.
- **Study notes:** Exactly two CPUs share this cache in fixture data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `8000,00800000`.
- **Dependencies:** Must correspond to `shared_cpu_list=23,47`.
- **Integration role:** Exercises parser handling of multi-word CPU masks from sysfs.
- **Risks:** Endianness/word-order parsing mistakes are a common topology bug source.
- **Study notes:** Nontrivial two-segment mask is useful as a regression target for mask decoding.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/size`
- **Purpose:** Declares total cache capacity.
- **Important symbol/config:** `2048K` (2 MiB).
- **Dependencies:** Should equal computed geometry from line/set/ways/partition fields.
- **Integration role:** Primary size field that appears in capabilities output and scheduling-related introspection.
- **Risks:** Suffix parsing (`K`) errors or KiB/KB ambiguity.
- **Study notes:** Matches computed 2 MiB exactly, indicating coherent fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/type`
- **Purpose:** Cache data/instruction type classification.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interpreted together with `level` and `size`.
- **Integration role:** Ensures generated XML marks unified cache rather than split I/D caches.
- **Risks:** Case-sensitive parsing or enum mapping mismatches.
- **Study notes:** For L2, unified is a common and expected topology characteristic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Important symbol/config:** Empty content.
- **Dependencies:** Optional in many sysfs snapshots; parser should tolerate absence/emptiness.
- **Integration role:** Confirms fixture includes file presence even when no payload exists.
- **Risks:** Code that assumes non-empty `uevent` may fail on valid empty files.
- **Study notes:** Good negative-case coverage for robust file-reading logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/cache/index2/ways_of_associativity`
- **Purpose:** Reports cache associativity.
- **Important symbol/config:** `16` ways.
- **Dependencies:** Critical with line size and sets for geometry validation.
- **Integration role:** Contributes to detailed cache characteristics in capability conversion tests.
- **Risks:** Misinterpreting special associativity sentinel values on other systems; this fixture uses a normal integer.
- **Study notes:** Completes a consistent L2 profile (`16-way`, `2048 sets`, `64B lines`, `2 MiB`).

