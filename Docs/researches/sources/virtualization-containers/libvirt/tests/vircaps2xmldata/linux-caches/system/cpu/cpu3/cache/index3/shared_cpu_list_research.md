# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index3/shared_cpu_list

Source group: `group-029880-cfcf68006379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index3/id`

- **Purpose:** Fixture value for cache `id` in a Linux sysfs-style CPU cache tree used by `vircaps2xml` tests.
- **Important symbol/config:** `0` (cache identifier as exposed by kernel/sysfs for this cache entry).
- **Dependencies:** Interpreted together with sibling files under `index3` (`level`, `type`, `size`, sharing fields).
- **Integration role:** Helps libvirt test logic build a stable cache-topology model for CPU3.
- **Risks:** If parser assumes nonzero/unique IDs globally, `0` may be mishandled; fixture must match parser expectations.
- **Study notes:** Check how libvirt maps `id` when multiple caches share the same LLC domain.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index3/level`

- **Purpose:** Declares cache hierarchy level for this cache fixture entry.
- **Important symbol/config:** `3` (L3 cache).
- **Dependencies:** Semantically tied to `type=Unified`, `size=8192K`, and sharing files.
- **Integration role:** Drives capability XML generation for cache level classification.
- **Risks:** Incorrect level would misrepresent topology (e.g., L2 vs L3) and break expected XML comparisons.
- **Study notes:** Verify test coverage for mixed per-core lower caches plus shared L3 behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index3/shared_cpu_list`

- **Purpose:** Human-readable CPU set sharing this cache.
- **Important symbol/config:** `0-7` (cache shared across CPUs 0 through 7).
- **Dependencies:** Should be consistent with `shared_cpu_map` (`ff`) and CPU count assumptions in fixture set.
- **Integration role:** Supplies topology-sharing domain for capabilities output.
- **Risks:** Range parsing edge cases (`0-7`, commas, holes) can cause incorrect sibling mapping.
- **Study notes:** Compare parser handling of list format vs bitmap format precedence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index3/shared_cpu_map`

- **Purpose:** Bitmap form of cache-sharing CPUs.
- **Important symbol/config:** `ff` (8 low-order bits set => CPUs 0–7).
- **Dependencies:** Must align with `shared_cpu_list=0-7`; both represent the same domain.
- **Integration role:** Alternate/companion source for CPU sharing in cache topology extraction.
- **Risks:** Hex bitmap parsing (endianness/width/chunking) is a common source of subtle bugs.
- **Study notes:** Confirm tests assert equivalence between decoded map and list.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index3/size`

- **Purpose:** Cache capacity fixture for this cache index.
- **Important symbol/config:** `8192K` (8 MiB-style kernel string form).
- **Dependencies:** Parsed with unit suffix logic; meaningful when combined with `level=3`.
- **Integration role:** Feeds numeric cache size fields in generated capabilities XML.
- **Risks:** Unit parsing (`K` suffix) and integer conversion can drift from kernel conventions.
- **Study notes:** Check whether libvirt normalizes to KiB/bytes and how expected XML encodes size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu3/cache/index3/type`

- **Purpose:** Cache type descriptor fixture.
- **Important symbol/config:** `Unified` (combined instruction/data cache).
- **Dependencies:** Interacts with `level` and sharing metadata to define cache semantics.
- **Integration role:** Influences emitted cache type/classification in capabilities output.
- **Risks:** Case-sensitive string matching or enum mapping mismatches can cause incorrect type emission.
- **Study notes:** Validate parser behavior for other kernel strings (`Data`, `Instruction`) against this `Unified` baseline.

