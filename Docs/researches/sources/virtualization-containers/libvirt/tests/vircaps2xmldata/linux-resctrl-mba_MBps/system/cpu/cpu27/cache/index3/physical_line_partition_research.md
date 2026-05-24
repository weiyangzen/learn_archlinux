# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/physical_line_partition

Source group: `group-030672-89e9502542a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/coherency_line_size`
- **Purpose:** Fixture value mirroring Linux sysfs cache metadata for CPU27 `index3`.
- **Important symbol/config:** `64` bytes cache coherency line size.
- **Dependencies:** Consumed with other `index3/*` cache files by libvirt test parsing logic.
- **Integration role:** Helps `vircaps2xml` tests validate emitted cache line-size fields in capabilities XML.
- **Risks:** If inconsistent with other cache geometry fields, test realism drops and parser regressions may hide.
- **Study notes:** 64B is a common x86 cache-line size; treat as data fixture, not computed logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/id`
- **Purpose:** Captures cache ID exposed by sysfs for this cache index.
- **Important symbol/config:** `1` (cache identifier, typically shared among a cache domain).
- **Dependencies:** Interpreted alongside `shared_cpu_list`/`shared_cpu_map`.
- **Integration role:** Supports capability generation that groups CPUs by shared cache instance.
- **Risks:** ID semantics are kernel/platform-dependent; wrong fixture can mislead cache-topology assertions.
- **Study notes:** In sysfs, cache `id` is not the same as `index3`; it identifies the underlying shared cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this entry.
- **Important symbol/config:** `3` => L3 cache.
- **Dependencies:** Must align with `size`, `type`, and sharing masks for realistic topology.
- **Integration role:** Drives XML fields that distinguish L1/L2/L3 in host capabilities.
- **Risks:** Level mismatch could produce valid-looking but semantically wrong test outputs.
- **Study notes:** `index3` naming in sysfs does not guarantee level; this file is authoritative.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/number_of_sets`
- **Purpose:** Provides cache geometry parameter from sysfs.
- **Important symbol/config:** `32768` sets.
- **Dependencies:** Interacts with line size, partitioning, associativity for implied capacity checks.
- **Integration role:** Used by parsers that may export detailed cache descriptors.
- **Risks:** Geometry inconsistencies can indicate a corrupted fixture or platform mismatch.
- **Study notes:** With other geometry fields, this can be used to sanity-check reported `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/physical_line_partition`
- **Purpose:** Captures physical line partition value.
- **Important symbol/config:** `1` (no additional line partitioning).
- **Dependencies:** Part of Linux cache geometry tuple.
- **Integration role:** Completes low-level cache metadata coverage in the fixture corpus.
- **Risks:** Rarely discussed field; easy to ignore in parser changes, causing silent behavior drift.
- **Study notes:** Usually multiplied in cache-size formulas; here neutral (`1`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important symbol/config:** `1,3,5,...,47` (odd CPUs in a 48-CPU space).
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Validates CPU-to-cache-domain mapping in capability extraction.
- **Risks:** List/map divergence can break topology assumptions or cause flaky expectations.
- **Study notes:** Pattern suggests SMT/NUMA or package-level partitioning; exact hardware context is not included.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `aaaa,aaaaaaaa` (hex mask pattern).
- **Dependencies:** Alternate representation of `shared_cpu_list`; both should encode same set.
- **Integration role:** Exercises parser handling of kernel cpumap formatting.
- **Risks:** Cpumap parsing bugs are common (endianness/chunk ordering/comma groups).
- **Study notes:** `a` nibble (`1010b`) matches odd/even alternation, consistent with odd-CPU list.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/size`
- **Purpose:** Exposes total cache size for this cache object.
- **Important symbol/config:** `30720K` (30 MiB-class L3).
- **Dependencies:** Should be coherent with geometry (`sets`, `ways`, `line size`, partition).
- **Integration role:** Feeds capability XML cache-size fields and cache-domain characterization.
- **Risks:** Unit parsing (`K`) differences can cause off-by-1024 errors in consumers.
- **Study notes:** Useful cross-check target when validating parser normalization.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/type`
- **Purpose:** Declares cache content type.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interpreted with `level=3`; common for shared last-level cache.
- **Integration role:** Influences emitted cache type tags in capabilities output.
- **Risks:** Wrong type affects scheduling/tuning logic that depends on data/instruction/unified distinctions.
- **Study notes:** Confirms this fixture models a unified LLC, not split I/D cache.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs tree.
- **Important symbol/config:** Empty content.
- **Dependencies:** Presence may matter more than content for directory completeness.
- **Integration role:** Ensures fixture resembles real sysfs layout expected by traversal code.
- **Risks:** If parser assumes non-empty `uevent`, empty fixture could miss that edge case unless explicitly tested.
- **Study notes:** Empty here is plausible for tests focused on cache attributes, not device events.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/cache/index3/ways_of_associativity`
- **Purpose:** Records cache associativity.
- **Important symbol/config:** `15` ways.
- **Dependencies:** Combined with sets/line/partition for implied capacity.
- **Integration role:** Part of detailed cache descriptor validation in capabilities conversion tests.
- **Risks:** Non-power-of-two associativity can expose parser assumptions; good for robustness.
- **Study notes:** Field is valuable for checking whether consumers preserve raw kernel-reported values.

