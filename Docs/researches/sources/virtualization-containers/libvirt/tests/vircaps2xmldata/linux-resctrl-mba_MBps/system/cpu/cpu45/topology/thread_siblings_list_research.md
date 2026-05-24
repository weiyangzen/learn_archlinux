# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu45/topology/thread_siblings_list

Source group: `group-030813-8c97950e7b3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu45/topology/cluster_cpus`
- **Purpose**: CPU mask for CPUs in the same cluster as logical CPU 45 (sysfs-style bitmap fixture).
- **Important symbols/config**: `2000,00200000` encodes CPUs `21` and `45` (matches paired `*_list` file).
- **Dependencies/integration**: Consumed with `cluster_cpus_list` by libvirt `vircaps2xml` topology parsing tests.
- **Risks/study notes**: Bitmap parsing must preserve word order/comma-group semantics; easy to misread bit-to-CPU mapping across 32-bit boundaries.

### FILE: `.../cpu45/topology/cluster_cpus_list`
- **Purpose**: Human-readable CPU list for cluster peers of CPU 45.
- **Important symbols/config**: `21,45`.
- **Dependencies/integration**: Cross-check target for `cluster_cpus` bitmap decode in test logic.
- **Risks/study notes**: Parser must support comma-separated discrete CPUs (not only ranges).

### FILE: `.../cpu45/topology/cluster_id`
- **Purpose**: Numeric cluster identifier for CPU 45.
- **Important symbols/config**: `138`.
- **Dependencies/integration**: Used with cluster CPU masks/lists to build hierarchical topology in capabilities XML.
- **Risks/study notes**: IDs are platform-specific labels, not guaranteed contiguous or globally meaningful.

### FILE: `.../cpu45/topology/core_cpus`
- **Purpose**: CPU mask for CPUs in the same core as CPU 45.
- **Important symbols/config**: `2000,00200000` (same pair as thread siblings here).
- **Dependencies/integration**: Should align with `core_cpus_list` and thread-sibling data in this fixture.
- **Risks/study notes**: Assumptions that `core_cpus == thread_siblings` may fail on other architectures/topologies.

### FILE: `.../cpu45/topology/core_cpus_list`
- **Purpose**: Readable same-core CPU list for CPU 45.
- **Important symbols/config**: `21,45`.
- **Dependencies/integration**: Validation peer for bitmap decode from `core_cpus`.
- **Risks/study notes**: Keep list/bitmap consistency; drift causes false negatives/positives in tests.

### FILE: `.../cpu45/topology/core_id`
- **Purpose**: Core identifier (within package/die context) for CPU 45.
- **Important symbols/config**: `5`.
- **Dependencies/integration**: Combined with package/die IDs to reconstruct topology layers.
- **Risks/study notes**: `core_id` alone is not unique system-wide; consumers must scope by package/die.

### FILE: `.../cpu45/topology/core_siblings`
- **Purpose**: CPU mask for broader core sibling domain (here equal to all odd CPUs in package/die).
- **Important symbols/config**: `aaaa,aaaaaaaa` (repeating `1010` bit pattern).
- **Dependencies/integration**: Should match `core_siblings_list`.
- **Risks/study notes**: Hex-pattern fixtures are concise but opaque; decoding mistakes are common without list counterpart.

### FILE: `.../cpu45/topology/core_siblings_list`
- **Purpose**: Expanded sibling list corresponding to `core_siblings`.
- **Important symbols/config**: `1,3,5,...,47` (all odd logical CPUs 1–47).
- **Dependencies/integration**: Ground truth for validating `aaaa,aaaaaaaa` bitmap interpretation.
- **Risks/study notes**: Large explicit lists help catch parser bugs with alternating-bit masks.

### FILE: `.../cpu45/topology/die_cpus`
- **Purpose**: CPU mask for CPUs in same die as CPU 45.
- **Important symbols/config**: `aaaa,aaaaaaaa`.
- **Dependencies/integration**: Matched against `die_cpus_list`; participates in die/package topology assertions.
- **Risks/study notes**: Same bitmap reused across topology levels; tests should verify semantic label, not just value equality.

### FILE: `.../cpu45/topology/die_cpus_list`
- **Purpose**: Readable CPU list for same die membership.
- **Important symbols/config**: Odd CPUs `1..47`.
- **Dependencies/integration**: Companion to `die_cpus`; compared during fixture-driven parsing.
- **Risks/study notes**: Equality with package/core-sibling lists in this fixture may hide layer-specific bugs.

### FILE: `.../cpu45/topology/die_id`
- **Purpose**: Die identifier for CPU 45.
- **Important symbols/config**: `1`.
- **Dependencies/integration**: Scoped with package ID to form die-level topology node.
- **Risks/study notes**: Some systems omit/normalize die IDs; parser must handle presence/absence across kernels.

### FILE: `.../cpu45/topology/package_cpus`
- **Purpose**: CPU mask for CPUs in same physical package/socket.
- **Important symbols/config**: `aaaa,aaaaaaaa`.
- **Dependencies/integration**: Paired with `package_cpus_list` and `physical_package_id`.
- **Risks/study notes**: Identical values across die/package in this dataset likely intentional but not universal.

### FILE: `.../cpu45/topology/package_cpus_list`
- **Purpose**: Readable package membership list.
- **Important symbols/config**: Odd CPUs `1..47`.
- **Dependencies/integration**: Confirms decode of `package_cpus` mask for test assertions.
- **Risks/study notes**: Test readers should not infer system-wide CPU inventory from one CPU directory slice alone.

### FILE: `.../cpu45/topology/physical_package_id`
- **Purpose**: Physical socket/package ID for CPU 45.
- **Important symbols/config**: `1`.
- **Dependencies/integration**: Key for grouping CPUs into socket-level capability topology.
- **Risks/study notes**: Package numbering is host-specific and may start at non-zero.

### FILE: `.../cpu45/topology/thread_siblings`
- **Purpose**: CPU mask for SMT thread siblings of CPU 45.
- **Important symbols/config**: `2000,00200000` (CPUs `21` and `45`).
- **Dependencies/integration**: Must align with `thread_siblings_list`; often compared with core-level sibling data.
- **Risks/study notes**: Bitmask endianness/word-order bugs here can misreport SMT topology in generated capabilities.

### FILE: `.../cpu45/topology/thread_siblings_list`
- **Purpose**: Readable SMT sibling set for CPU 45.
- **Important symbols/config**: `21,45`.
- **Dependencies/integration**: Canonical list counterpart for `thread_siblings` bitmap parsing.
- **Risks/study notes**: Good fixture for validating cross-32-bit CPU index handling (CPU 45 requires upper word bit).

