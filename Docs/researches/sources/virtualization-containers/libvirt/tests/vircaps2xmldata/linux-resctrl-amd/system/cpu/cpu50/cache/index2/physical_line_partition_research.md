# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/physical_line_partition

Source group: `group-030378-06e56ecf1c56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute `coherency_line_size` for `cpu50/cache/index2`.
- **Important config:** `64` bytes cache line.
- **Dependencies/integration:** Must align with cache geometry files (`size`, `number_of_sets`, `ways_of_associativity`) used by libvirt `vircaps2xml` test data parsing.
- **Risks/study notes:** If changed alone, derived cache size math can become inconsistent and produce test fixture drift.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/id`
- **Purpose:** Fixture cache identifier for this cache instance.
- **Important config:** `34` (kernel-exposed cache ID, not cache level).
- **Dependencies/integration:** Correlates with cache sharing/topology interpretation in capability generation tests.
- **Risks/study notes:** ID uniqueness and stability are fixture-dependent; mismatches across CPUs can invalidate topology expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config:** `2` (L2 cache).
- **Dependencies/integration:** Must be coherent with `type=Unified` and `size=1024K` for expected XML cache descriptors.
- **Risks/study notes:** Wrong level changes semantics of produced capabilities and may break comparison baselines.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/number_of_sets`
- **Purpose:** Provides cache set count.
- **Important config:** `2048`.
- **Dependencies/integration:** Combines with line size (`64`), associativity (`8`), and partition (`1`) to match `size=1024K`.
- **Risks/study notes:** Internal consistency check: `2048 * 64 * 8 * 1 = 1,048,576` bytes (`1024K`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/physical_line_partition`
- **Purpose:** Exposes physical partition factor per line.
- **Important config:** `1` (no extra partitioning factor).
- **Dependencies/integration:** Participates in cache capacity derivation in sysfs consumers.
- **Risks/study notes:** Non-`1` values are rarer; keeping this aligned with size math is important for realistic fixture behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important config:** `18,50` (cache shared by CPUs 18 and 50).
- **Dependencies/integration:** Must correspond to `shared_cpu_map`; used by topology/resctrl-related parsing paths.
- **Risks/study notes:** List/map mismatch is a common fixture bug that can cause incorrect cache-sharing groups in generated capabilities.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important config:** `00040000,00040000`.
- **Dependencies/integration:** Encodes same sharing relationship as `shared_cpu_list`; parser may prefer one representation depending on code path.
- **Risks/study notes:** Bit ordering/segment interpretation is kernel-format sensitive; verify map/list equivalence when editing fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/size`
- **Purpose:** Cache capacity string for this index.
- **Important config:** `1024K` (1 MiB).
- **Dependencies/integration:** Should match derived geometry from sets/ways/line/partition.
- **Risks/study notes:** String-format changes (`K` suffix) can affect parsers that expect kernel-like units.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/type`
- **Purpose:** Declares cache type classification.
- **Important config:** `Unified`.
- **Dependencies/integration:** Interpreted with `level=2` to produce L2 unified cache entries in capability XML.
- **Risks/study notes:** Type mismatches (`Data`/`Instruction` vs `Unified`) materially change topology semantics in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture tree.
- **Important config:** Empty content.
- **Dependencies/integration:** Presence of file may matter for filesystem-walk fidelity even when unused.
- **Risks/study notes:** Some consumers ignore this file; others may expect readability. Empty fixture is acceptable if parser doesn’t require key-value content.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu50/cache/index2/ways_of_associativity`
- **Purpose:** Provides cache associativity.
- **Important config:** `8` ways.
- **Dependencies/integration:** Together with sets and line size, defines computed cache size used for validation against `size`.
- **Risks/study notes:** Associativity errors can silently skew derived capacity and conflict with expected libvirt capability output.

