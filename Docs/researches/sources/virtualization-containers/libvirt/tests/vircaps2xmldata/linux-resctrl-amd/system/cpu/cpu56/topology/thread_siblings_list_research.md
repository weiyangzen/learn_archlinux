# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu56/topology/thread_siblings_list

Source group: `group-030422-27ef0b3e9e81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose:** Sysfs topology fixture for CPUs in the same cluster as `cpu56`.
- **Key config/symbols:** `01000000,01000000` (cpumask form).
- **Dependencies/integration:** Should align with `cluster_cpus_list`; consumed by libvirt test parsing of Linux CPU topology.
- **Risks/study notes:** Here it matches a 2-CPU set (same as core/thread sibling set), suggesting cluster granularity is not distinct in this AMD sample.

### `cluster_cpus_list`
- **Purpose:** Human-readable CPU list for `cluster_cpus`.
- **Key config/symbols:** `24,56`.
- **Dependencies/integration:** Must remain consistent with `cluster_cpus` bitmask and related sibling files.
- **Risks/study notes:** Any mismatch with mask form can cause parser/test fixture inconsistencies.

### `cluster_id`
- **Purpose:** Cluster identifier for `cpu56`.
- **Key config/symbols:** `65535`.
- **Dependencies/integration:** Interpreted alongside `cluster_cpus*` by topology consumers.
- **Risks/study notes:** `65535` is typically a sentinel-style value (effectively “no meaningful cluster id”); tests may rely on this exact edge-case behavior.

### `core_cpus`
- **Purpose:** cpumask of CPUs in the same core as `cpu56`.
- **Key config/symbols:** `01000000,01000000`.
- **Dependencies/integration:** Should match `core_cpus_list` and `thread_siblings*` for SMT topology.
- **Risks/study notes:** Duplicate semantics with thread siblings are expected on SMT systems; divergence would indicate broken fixture data.

### `core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Key config/symbols:** `24,56`.
- **Dependencies/integration:** Cross-checked with `core_cpus` and `thread_siblings_list`.
- **Risks/study notes:** Encodes 2-thread core membership; important for guest pinning/topology tests.

### `core_id`
- **Purpose:** Core index for `cpu56`.
- **Key config/symbols:** `24`.
- **Dependencies/integration:** Used with sibling/package/die data to reconstruct full topology.
- **Risks/study notes:** Core IDs are not globally unique across all packages on many systems; interpretation depends on package context.

### `core_siblings`
- **Purpose:** cpumask of CPUs sharing the same physical package (socket) as `cpu56`.
- **Key config/symbols:** `ffff0000,ffff0000`.
- **Dependencies/integration:** Should match `core_siblings_list` and usually `package_cpus`.
- **Risks/study notes:** Broad mask (many CPUs) is key for validating socket-level placement logic.

### `core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Key config/symbols:** `16-31,48-63`.
- **Dependencies/integration:** Should align with `package_cpus_list` in this fixture.
- **Risks/study notes:** Non-contiguous ranges reflect numbering layout; parsers must handle split ranges correctly.

### `die_cpus`
- **Purpose:** cpumask of CPUs in the same die as `cpu56`.
- **Key config/symbols:** `0f000000,0f000000`.
- **Dependencies/integration:** Paired with `die_cpus_list` and `die_id`.
- **Risks/study notes:** Mid-level topology boundary (between core and package) is important for NUMA/cache-sensitive scheduling tests.

### `die_cpus_list`
- **Purpose:** List form of `die_cpus`.
- **Key config/symbols:** `24-27,56-59`.
- **Dependencies/integration:** Must match `die_cpus`; grouped CPUs should be a subset of package CPUs.
- **Risks/study notes:** Confirms die-local grouping spans both SMT threads for several adjacent cores.

### `die_id`
- **Purpose:** Die identifier for `cpu56`.
- **Key config/symbols:** `7`.
- **Dependencies/integration:** Interpreted with `die_cpus*` to model die boundaries.
- **Risks/study notes:** ID value is topology-local metadata; tests should verify mapping consistency, not semantic meaning of “7”.

### `package_cpus`
- **Purpose:** cpumask of CPUs in the same physical package as `cpu56`.
- **Key config/symbols:** `ffff0000,ffff0000`.
- **Dependencies/integration:** Should match `package_cpus_list`; often equals `core_siblings`.
- **Risks/study notes:** Equality with `core_siblings` is expected in Linux topology exports; inconsistency would be suspicious.

### `package_cpus_list`
- **Purpose:** List form of `package_cpus`.
- **Key config/symbols:** `16-31,48-63`.
- **Dependencies/integration:** Must align with `package_cpus` and `physical_package_id`.
- **Risks/study notes:** Encodes socket membership used by capability-to-XML conversion tests.

### `physical_package_id`
- **Purpose:** Socket/package ID for `cpu56`.
- **Key config/symbols:** `1`.
- **Dependencies/integration:** Combined with package masks to identify socket topology.
- **Risks/study notes:** Numeric ID is platform-assigned; relative grouping matters more than absolute value.

### `ppin`
- **Purpose:** Processor identifier value exposed via topology fixture.
- **Key config/symbols:** `0x2b63d75919c401b`.
- **Dependencies/integration:** May be read by discovery code; included for realism/completeness of sysfs snapshot.
- **Risks/study notes:** Hardware-unique-like value; brittle if tests accidentally depend on exact literal instead of presence/format.

### `thread_siblings`
- **Purpose:** cpumask of SMT thread siblings for `cpu56`.
- **Key config/symbols:** `01000000,01000000`.
- **Dependencies/integration:** Must match `thread_siblings_list`; expected to equal `core_cpus` on SMT.
- **Risks/study notes:** Critical for validating thread-level pinning and vCPU topology mapping.

### `thread_siblings_list`
- **Purpose:** List form of `thread_siblings`.
- **Key config/symbols:** `24,56`.
- **Dependencies/integration:** Cross-check point against `core_cpus_list`.
- **Risks/study notes:** Confirms `cpu56`’s sibling thread is `cpu24`; this relationship is central to SMT-aware test expectations.

