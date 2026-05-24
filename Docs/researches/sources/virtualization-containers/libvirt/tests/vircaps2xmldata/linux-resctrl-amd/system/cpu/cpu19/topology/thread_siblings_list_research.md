# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/thread_siblings_list

Source group: `group-030135-76f5a45b218f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/cluster_cpus`
- **Purpose:** Sysfs-style CPU mask for CPUs in the same cluster as `cpu19` in this AMD test fixture.
- **Important data:** `00080000,00080000` (bitmask form) matches sibling pair seen elsewhere (`19,51`).
- **Dependencies / integration:** Consumed by libvirt capability parsing tests that read kernel-topology-like files.
- **Risks / study notes:** Cluster semantics can differ by architecture/kernel; mask/list consistency should be validated against `cluster_cpus_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list counterpart to `cluster_cpus`.
- **Important data:** `19,51` indicates `cpu19` and its paired logical sibling.
- **Dependencies / integration:** Used by parsers preferring list format over bitmasks.
- **Risks / study notes:** Must stay synchronized with `cluster_cpus`; drift can hide parser bugs or create false failures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu19`.
- **Important data:** `65535` (often sentinel-like/all-ones value).
- **Dependencies / integration:** Parsed as topology metadata by libvirt test logic.
- **Risks / study notes:** Sentinel handling is important; code must not assume cluster IDs are always small/contiguous.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/core_cpus`
- **Purpose:** Bitmask of CPUs belonging to the same core as `cpu19`.
- **Important data:** `00080000,00080000` (same pair as thread siblings).
- **Dependencies / integration:** Mirrors Linux CPU topology files and feeds capability synthesis.
- **Risks / study notes:** For SMT systems, core masks commonly include exactly thread siblings; parser should tolerate mask width/chunk formatting.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/core_cpus_list`
- **Purpose:** List-form core membership.
- **Important data:** `19,51`.
- **Dependencies / integration:** Cross-check for `core_cpus`; can be used by simpler parsing paths.
- **Risks / study notes:** If list/mask diverge, tests may become ambiguous about intended topology truth source.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/core_id`
- **Purpose:** Numeric core ID for `cpu19`.
- **Important data:** `3`.
- **Dependencies / integration:** Combined with package/die IDs during topology graph construction.
- **Risks / study notes:** Core IDs are local to package/die context in many systems; avoid global-uniqueness assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/core_siblings`
- **Purpose:** Bitmask for CPUs sharing higher-level core-complex/package sibling domain.
- **Important data:** `ffff0000,ffff0000`.
- **Dependencies / integration:** Compared with `core_siblings_list` during parser validation.
- **Risks / study notes:** Large masks stress parser handling of multi-word CPU sets.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/core_siblings_list`
- **Purpose:** List-form sibling domain for `core_siblings`.
- **Important data:** `16-31,48-63`.
- **Dependencies / integration:** Indicates a 32-CPU affinity domain in this fixture slice.
- **Risks / study notes:** Range parsing correctness is critical (`a-b,c-d` syntax).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/die_cpus`
- **Purpose:** Bitmask of CPUs in the same die as `cpu19`.
- **Important data:** `000f0000,000f0000`.
- **Dependencies / integration:** Used with `die_id` and list counterpart to emulate die-level topology.
- **Risks / study notes:** Die boundaries are platform-specific; tests should avoid overgeneralizing this shape.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/die_cpus_list`
- **Purpose:** List-form die membership.
- **Important data:** `16-19,48-51` (8 logical CPUs total).
- **Dependencies / integration:** Confirms `die_cpus` interpretation for parser code paths.
- **Risks / study notes:** Off-by-one/range expansion bugs are common here.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/die_id`
- **Purpose:** Die index for `cpu19`.
- **Important data:** `4`.
- **Dependencies / integration:** Participates in hierarchy: package -> die -> core/thread.
- **Risks / study notes:** ID numbering may be sparse/non-zero-based across firmware/kernel combinations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/package_cpus`
- **Purpose:** Bitmask of CPUs in same physical package/socket.
- **Important data:** `ffff0000,ffff0000`.
- **Dependencies / integration:** Should align with `physical_package_id` and package list.
- **Risks / study notes:** Package masks are often wide; robust cpumask parser behavior is key.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important data:** `16-31,48-63`.
- **Dependencies / integration:** Companion to `package_cpus`; used by tests to verify socket-level grouping.
- **Risks / study notes:** Strong overlap with `core_siblings_list` in this fixture; parser must still treat attributes distinctly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for `cpu19`.
- **Important data:** `1`.
- **Dependencies / integration:** Anchors package-level topology mapping in libvirt capabilities.
- **Risks / study notes:** Package IDs may be non-contiguous across systems; tests should not assume `0..N-1`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/ppin`
- **Purpose:** Processor identifier value exposed via topology fixture.
- **Important data:** `0x2b63d75919c401b`.
- **Dependencies / integration:** May be surfaced/ignored depending on kernel/libvirt feature support.
- **Risks / study notes:** Hardware IDs can be sensitive in real captures; fixtures should be sanitized if sourced from production hosts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/thread_siblings`
- **Purpose:** Bitmask of SMT thread siblings for `cpu19`.
- **Important data:** `00080000,00080000`.
- **Dependencies / integration:** Core/thread relationship validation in capability generation.
- **Risks / study notes:** Should stay consistent with `thread_siblings_list` and `core_cpus` on SMT-enabled topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu19/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set.
- **Important data:** `19,51`.
- **Dependencies / integration:** Directly represents two logical threads of one core in this fixture.
- **Risks / study notes:** Useful canary for hyperthreading assumptions; parser must also handle single-entry lists on non-SMT systems.

