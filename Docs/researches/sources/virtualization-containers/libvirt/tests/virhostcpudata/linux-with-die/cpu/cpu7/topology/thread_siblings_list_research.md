# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/thread_siblings_list

Source group: `group-032196-0a518acf15b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/core_cpus`
- **Purpose:** Hex CPU mask fixture for CPUs in the same core as logical CPU 7.
- **Important value:** `080` (bitmask form of CPU set).
- **Dependencies/integration:** Should match `core_cpus_list` and `thread_siblings*`; consumed by libvirt host-CPU topology parsing tests.
- **Risks/study notes:** Mask parsing is endian/format sensitive; verify consistency with list form (`7`).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/core_cpus_list`
- **Purpose:** Human-readable CPU list for same-core membership of CPU 7.
- **Important value:** `7`.
- **Dependencies/integration:** Must be equivalent to `core_cpus` mask `080`; cross-checks parser behavior between list and mask sysfs styles.
- **Risks/study notes:** Single-entry core list implies no SMT sibling for this CPU fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/core_id`
- **Purpose:** Core index identifier for CPU 7.
- **Important value:** `1`.
- **Dependencies/integration:** Combined with package/die IDs to build full topology node identity.
- **Risks/study notes:** `core_id` is package-local in Linux semantics; don’t treat as globally unique.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/core_siblings`
- **Purpose:** Hex mask of CPUs sharing the same physical package as CPU 7.
- **Important value:** `fc0` (matches CPUs `6-11`).
- **Dependencies/integration:** Must align with `core_siblings_list` and `package_cpus*` in this fixture.
- **Risks/study notes:** Naming can confuse with core-level siblings; here it reflects package-level grouping.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/core_siblings_list`
- **Purpose:** List form of package siblings for CPU 7.
- **Important value:** `6-11`.
- **Dependencies/integration:** Expected textual equivalent of `core_siblings=fc0`; used to validate list parser path.
- **Risks/study notes:** Range compression (`6-11`) should round-trip to mask correctly.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/die_cpus`
- **Purpose:** Hex mask for CPUs in the same die as CPU 7.
- **Important value:** `0c0` (CPUs `6-7`).
- **Dependencies/integration:** Must match `die_cpus_list`; key datum for “linux-with-die” scenario coverage.
- **Risks/study notes:** Distinguishes die scope from full package scope (`fc0`), important for multi-die package handling.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/die_cpus_list`
- **Purpose:** List-form die membership for CPU 7.
- **Important value:** `6-7`.
- **Dependencies/integration:** Should be equivalent to `die_cpus=0c0`; validates die-level list parsing.
- **Risks/study notes:** Confirms die partitioning inside package CPUs `6-11`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/die_id`
- **Purpose:** Die index for CPU 7.
- **Important value:** `0`.
- **Dependencies/integration:** Interpreted alongside `physical_package_id=1` and `die_cpus*`.
- **Risks/study notes:** Like `core_id`, die IDs are typically package-relative, not system-global.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/package_cpus`
- **Purpose:** Hex mask of CPUs in CPU 7’s package.
- **Important value:** `fc0`.
- **Dependencies/integration:** Should match `package_cpus_list` and also `core_siblings*` in this dataset.
- **Risks/study notes:** Duplicate semantics across sysfs files are intentional; parser should tolerate redundancy.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/package_cpus_list`
- **Purpose:** List form of package CPU membership.
- **Important value:** `6-11`.
- **Dependencies/integration:** Must equal `package_cpus=fc0`; used for parser equivalence checks.
- **Risks/study notes:** Useful anchor when validating bitmask decoding logic.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 7.
- **Important value:** `1`.
- **Dependencies/integration:** Top-level package discriminator for joining core/die/thread attributes.
- **Risks/study notes:** Critical in NUMA/topology reporting; misread IDs can misgroup vCPU pinning decisions.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/thread_siblings`
- **Purpose:** Hex mask of SMT thread siblings for CPU 7.
- **Important value:** `080`.
- **Dependencies/integration:** Should match `thread_siblings_list=7` and `core_cpus=080` in this no-SMT-per-core fixture slice.
- **Risks/study notes:** Confirms singleton thread sibling set; tests should not assume sibling count > 1.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu7/topology/thread_siblings_list`
- **Purpose:** List form of thread siblings for CPU 7.
- **Important value:** `7`.
- **Dependencies/integration:** Equivalent to `thread_siblings=080`; validates list-form thread topology parsing.
- **Risks/study notes:** Serves as control case for single-thread core behavior in libvirt CPU data ingestion.

