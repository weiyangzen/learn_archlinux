# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/thread_siblings_list

Source group: `group-030471-6a54b7ae6ca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/cluster_cpus`
- **Purpose:** Sysfs-style hex CPU mask for CPUs in the same cluster as `cpu62` in this test fixture.
- **Important value:** `40000000,40000000` (matches CPUs `30` and `62`).
- **Dependencies:** Must stay consistent with `cluster_cpus_list`, and with kernel cpumask formatting expected by libvirt test parsers.
- **Integration role:** Input to `vircaps2xml` topology detection in AMD resctrl test data.
- **Risks/study notes:** Hex mask ordering/word-splitting is easy to misread; validate mask↔list round-trip.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/cluster_cpus_list`
- **Purpose:** Human-readable sibling list for cluster membership.
- **Important value:** `30,62`.
- **Dependencies:** Should be semantically identical to `cluster_cpus`.
- **Integration role:** Cross-check path for parsers preferring `_list` files.
- **Risks/study notes:** Any drift from mask file can create false topology behavior in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu62`.
- **Important value:** `65535` (commonly a sentinel/invalid-like value in Linux topology exports).
- **Dependencies:** Kernel topology semantics for cluster support.
- **Integration role:** Lets tests cover “cluster not meaningfully provided” behavior.
- **Risks/study notes:** Sentinel interpretation can vary across codepaths; ensure parser handles large unsigned IDs safely.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/core_cpus`
- **Purpose:** Hex mask of CPUs in the same core.
- **Important value:** `40000000,40000000` (same pair as thread siblings here).
- **Dependencies:** Must align with `core_cpus_list`, `thread_siblings*`, and SMT expectations.
- **Integration role:** Drives core/thread topology inference.
- **Risks/study notes:** On SMT systems, core/thread fields may coincide; parser should not assume they differ.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/core_cpus_list`
- **Purpose:** List form of same-core CPUs.
- **Important value:** `30,62`.
- **Dependencies:** Mirrors `core_cpus`.
- **Integration role:** Alternate parsing surface for libvirt test logic.
- **Risks/study notes:** Comma-list parsing edge cases (ordering, spacing) should stay normalized.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/core_id`
- **Purpose:** Logical core index of `cpu62`.
- **Important value:** `10`.
- **Dependencies:** Interpreted relative to package/die numbering, not globally unique by itself.
- **Integration role:** Used when composing topology hierarchy in capabilities XML.
- **Risks/study notes:** Core ID reuse across dies/packages is normal; consumers must scope correctly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/core_siblings`
- **Purpose:** Hex mask for CPUs sharing the same package-level sibling domain.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies:** Must match `core_siblings_list` and likely `package_cpus*` in this fixture.
- **Integration role:** Captures larger scheduling/topology domain than per-core.
- **Risks/study notes:** Name “core_siblings” can be confused with SMT siblings; keep domain distinctions clear.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/core_siblings_list`
- **Purpose:** List representation of core sibling domain.
- **Important value:** `16-31,48-63`.
- **Dependencies:** Equivalent to `core_siblings` bitmask.
- **Integration role:** Improves readability and parser coverage for range syntax.
- **Risks/study notes:** Range parsing correctness is critical (`a-b,c-d` semantics).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/die_cpus`
- **Purpose:** Hex mask of CPUs in same die as `cpu62`.
- **Important value:** `f0000000,f0000000`.
- **Dependencies:** Must match `die_cpus_list` and `die_id`.
- **Integration role:** Enables die-aware topology in generated capabilities.
- **Risks/study notes:** Die boundaries are architecture-specific; tests should avoid over-generalizing to other vendors.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/die_cpus_list`
- **Purpose:** List form of same-die CPUs.
- **Important value:** `28-31,60-63`.
- **Dependencies:** Must align with `die_cpus` mask.
- **Integration role:** Verifies libvirt handling of die-level subsets inside package.
- **Risks/study notes:** Overlap relations (die subset of package) should remain internally consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/die_id`
- **Purpose:** Die identifier for `cpu62`.
- **Important value:** `5`.
- **Dependencies:** Scoped under package; interpreted with `physical_package_id`.
- **Integration role:** Forms hierarchy node between package and core.
- **Risks/study notes:** Consumer assumptions about contiguous die IDs may break on real hardware.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/package_cpus`
- **Purpose:** Hex mask for CPUs in same physical package/socket.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies:** Consistent with `package_cpus_list` and `physical_package_id`.
- **Integration role:** Socket-level boundary for capability topology.
- **Risks/study notes:** Here equals `core_siblings`; parsers must not force different values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/package_cpus_list`
- **Purpose:** List representation of package membership.
- **Important value:** `16-31,48-63`.
- **Dependencies:** Mirrors `package_cpus`.
- **Integration role:** Test input for list-based package parsing.
- **Risks/study notes:** If edited, update both list/mask and sibling-domain files together.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/physical_package_id`
- **Purpose:** Physical socket/package index.
- **Important value:** `1`.
- **Dependencies:** Interacts with `package_cpus*` and die/core IDs for full hierarchy.
- **Integration role:** Distinguishes socket-local IDs from machine-global CPU IDs.
- **Risks/study notes:** Zero/one-based assumptions in downstream code can cause off-by-one logic errors.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/ppin`
- **Purpose:** Processor PPIN field exported by kernel (platform identity token).
- **Important value:** `0x2b63d75919c401b`.
- **Dependencies:** Kernel/firmware support; may be absent on some systems.
- **Integration role:** Lets tests exercise presence of PPIN data in host capability collection.
- **Risks/study notes:** PPIN-like identifiers can be sensitive in real captures; keep fixture sanitization policy explicit.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/thread_siblings`
- **Purpose:** Hex mask for SMT thread siblings of `cpu62`.
- **Important value:** `40000000,40000000`.
- **Dependencies:** Must match `thread_siblings_list`; often aligned with `core_cpus*`.
- **Integration role:** Critical for thread-per-core inference in capabilities XML.
- **Risks/study notes:** Misparsed SMT siblings can distort vCPU pinning/topology decisions in higher layers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/topology/thread_siblings_list`
- **Purpose:** List form of SMT siblings.
- **Important value:** `30,62`.
- **Dependencies:** Equivalent to `thread_siblings` mask and consistent with core files in this fixture.
- **Integration role:** Final readability/consistency check path for sibling parsing.
- **Risks/study notes:** This fixture implies 2-way SMT for this core; useful anchor when validating parser expectations.

