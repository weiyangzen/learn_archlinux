# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/thread_siblings_list

Source group: `group-030233-df48cfc6e398`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/cluster_cpus`
- **Purpose:** Sysfs fixture for CPU31 cluster membership mask in libvirt capability-conversion tests.
- **Important data:** `80000000,80000000` (hex cpumask; two 32-bit chunks).
- **Dependencies/consumers:** Parsed with sibling `*_list` files by topology readers in test input emulation.
- **Integration role:** Helps validate how libvirt interprets cluster-level CPU masks on AMD-like topology snapshots.
- **Risks:** Mask/list mismatch would silently skew expected topology graph.
- **Study notes:** Here it aligns with a 2-thread set (CPUs 31 and 63).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster CPU list for same topology dimension.
- **Important data:** `31,63`.
- **Dependencies/consumers:** Cross-check companion `cluster_cpus` bitmask decoding.
- **Integration role:** Stabilizes test readability and parser validation paths.
- **Risks:** If list diverges from mask, parser behavior under inconsistency may be untested/ambiguous.
- **Study notes:** Indicates CPU31’s cluster includes SMT sibling CPU63.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/cluster_id`
- **Purpose:** Cluster identifier fixture for CPU31.
- **Important data:** `65535` (sentinel-like value in Linux topology contexts).
- **Dependencies/consumers:** Consumers expecting numeric ID fields.
- **Integration role:** Exercises handling of non-standard/max cluster IDs.
- **Risks:** Code may incorrectly treat this as valid dense cluster index instead of special value.
- **Study notes:** Worth checking whether libvirt normalizes/ignores this value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/core_cpus`
- **Purpose:** Core-level cpumask fixture for CPU31.
- **Important data:** `80000000,80000000`.
- **Dependencies/consumers:** Paired with `core_cpus_list` and `thread_siblings*`.
- **Integration role:** Verifies core/thread mapping extraction.
- **Risks:** Duplicate semantics with thread siblings can hide parser bugs if code conflates fields.
- **Study notes:** On this data, core membership equals thread sibling pair.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/core_cpus_list`
- **Purpose:** Readable core membership list.
- **Important data:** `31,63`.
- **Dependencies/consumers:** Decoder validation against `core_cpus` bitmask.
- **Integration role:** Ensures conversion output preserves core-level sibling relationships.
- **Risks:** Inconsistent ordering/format assumptions in parsers.
- **Study notes:** Confirms 2-way SMT for this core fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/core_id`
- **Purpose:** Core index for CPU31.
- **Important data:** `11`.
- **Dependencies/consumers:** Used with package/die IDs to build hierarchical topology.
- **Integration role:** Enables libvirt test coverage for CPU-to-core attribution.
- **Risks:** Off-by-one interpretation (logical vs physical numbering) in consumers.
- **Study notes:** Distinct from CPU number, as expected in multi-package systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/core_siblings`
- **Purpose:** Cpumask of CPUs sharing higher-level core sibling domain (often package-level on some kernels).
- **Important data:** `ffff0000,ffff0000`.
- **Dependencies/consumers:** Should match `core_siblings_list`; compared with `package_cpus`.
- **Integration role:** Tests broader affinity domain parsing.
- **Risks:** Field meaning varies by kernel/arch; misinterpretation can corrupt topology XML.
- **Study notes:** Mask spans CPUs `16-31,48-63`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/core_siblings_list`
- **Purpose:** List-form sibling domain for `core_siblings`.
- **Important data:** `16-31,48-63`.
- **Dependencies/consumers:** Consistency check for hexadecimal mask parsing.
- **Integration role:** Makes expected sibling domain explicit in fixture.
- **Risks:** Range parsing edge cases (`-` spans, comma groups).
- **Study notes:** Same set appears in `package_cpus_list`, indicating alignment in this snapshot.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/die_cpus`
- **Purpose:** Cpumask of CPUs in the same die as CPU31.
- **Important data:** `f0000000,f0000000`.
- **Dependencies/consumers:** Paired with `die_cpus_list` and `die_id`.
- **Integration role:** Validates die-level grouping extraction for capability XML generation.
- **Risks:** Incorrect bit ordering assumptions across 32-bit mask chunks.
- **Study notes:** Encodes a 4-CPU group per chunk.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/die_cpus_list`
- **Purpose:** Human-readable die membership.
- **Important data:** `28-31,60-63`.
- **Dependencies/consumers:** Must agree with `die_cpus`.
- **Integration role:** Tests die granularity, relevant for NUMA/cache/resource controls.
- **Risks:** Parser may merge non-contiguous ranges incorrectly.
- **Study notes:** CPU31 shares die with its SMT partner and adjacent cores.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/die_id`
- **Purpose:** Die identifier for CPU31.
- **Important data:** `5`.
- **Dependencies/consumers:** Combined with package/core IDs in topology tree building.
- **Integration role:** Ensures die IDs survive conversion without flattening.
- **Risks:** Consumer code that assumes die IDs start at 0 per package may fail.
- **Study notes:** Nontrivial ID supports testing realistic multi-die enumeration.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/package_cpus`
- **Purpose:** Cpumask of CPUs in same physical package/socket.
- **Important data:** `ffff0000,ffff0000`.
- **Dependencies/consumers:** Should match `package_cpus_list`; compared with `physical_package_id`.
- **Integration role:** Core input for socket-level topology in libvirt capabilities.
- **Risks:** Socket boundaries are critical for pinning and resource partitioning; bad parsing is high-impact.
- **Study notes:** Same set as `core_siblings` in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/package_cpus_list`
- **Purpose:** List representation of package membership.
- **Important data:** `16-31,48-63`.
- **Dependencies/consumers:** Mirrors `package_cpus` mask parsing expectations.
- **Integration role:** Readable oracle for socket membership assertions in tests.
- **Risks:** Any drift from mask causes brittle/unclear failures.
- **Study notes:** Suggests this package has 32 logical CPUs in two disjoint ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU31.
- **Important data:** `1`.
- **Dependencies/consumers:** Used with package masks for physical socket mapping.
- **Integration role:** Verifies libvirt captures non-zero package IDs.
- **Risks:** Incorrect type coercion/string handling could mislabel sockets.
- **Study notes:** Indicates at least a second package exists in fixture topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/ppin`
- **Purpose:** Processor PPIN (hardware identifier) fixture.
- **Important data:** `0x2b63d75919c401b`.
- **Dependencies/consumers:** Optional/arch-dependent field; consumers may ignore for portability.
- **Integration role:** Exercises parser tolerance for large hex identifiers in topology tree.
- **Risks:** Privacy/sensitivity in real systems; in tests, risk is format parsing (hex prefix, width).
- **Study notes:** Useful to confirm whether libvirt test path preserves or discards PPIN.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/thread_siblings`
- **Purpose:** Cpumask of hardware threads in same core as CPU31.
- **Important data:** `80000000,80000000`.
- **Dependencies/consumers:** Should align with `thread_siblings_list` and `core_cpus`.
- **Integration role:** Validates SMT sibling discovery in capability conversion.
- **Risks:** Mask decoding bugs directly affect vCPU pinning/topology exposure.
- **Study notes:** Two-thread SMT relation only (31 <-> 63).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu31/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set.
- **Important data:** `31,63`.
- **Dependencies/consumers:** Companion verification for `thread_siblings`.
- **Integration role:** Readable expected value for parser and XML assertion tests.
- **Risks:** If parser depends on list format specifics, alternative kernel formatting might break.
- **Study notes:** Confirms consistent topology story across cluster/core/thread files for CPU31.

