# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/thread_siblings_list

Source group: `group-030198-5ba57f41f540`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/cluster_cpus`
- **Purpose:** CPU mask fixture for CPUs in the same cluster as logical CPU 27.
- **Important symbols/config:** `08000000,08000000` (cpumask-style hex chunks; aligns with CPUs 27 and 59 in paired list file).
- **Dependencies & integration:** Should match `cluster_cpus_list`; used by libvirt test input parsing for topology synthesis.
- **Risks:** Mask/list mismatch would cause parser/test expectation drift.
- **Study notes:** `cluster_*` appears effectively SMT-pair scoped on this AMD fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list companion to `cluster_cpus`.
- **Important symbols/config:** `27,59`.
- **Dependencies & integration:** Must be equivalent to `cluster_cpus` mask; consumed by tooling/tests preferring list format.
- **Risks:** Inconsistency versus mask file can hide topology bugs or create false failures.
- **Study notes:** Indicates CPU 27’s cluster peer is CPU 59.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/cluster_id`
- **Purpose:** Cluster identifier fixture for CPU 27.
- **Important symbols/config:** `65535` (commonly a sentinel/max value).
- **Dependencies & integration:** Interpreted together with `cluster_cpus*`; tests may validate fallback behavior when cluster ID is non-specific.
- **Risks:** Sentinel semantics can vary by kernel/platform interpretation.
- **Study notes:** Likely represents “no meaningful cluster ID exposed”.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/core_cpus`
- **Purpose:** Core-sharing cpumask for CPU 27.
- **Important symbols/config:** `08000000,08000000`.
- **Dependencies & integration:** Should equal `core_cpus_list`; informs core-level topology in capability XML generation.
- **Risks:** If this diverges from `thread_siblings`, hyperthread/core assumptions break.
- **Study notes:** Here core scope matches SMT pair only.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/core_cpus_list`
- **Purpose:** List-form core CPU set for CPU 27.
- **Important symbols/config:** `27,59`.
- **Dependencies & integration:** Must mirror `core_cpus`; cross-check target for parsers.
- **Risks:** Duplicate-but-inconsistent representations increase maintenance risk.
- **Study notes:** Confirms two logical CPUs in this core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/core_id`
- **Purpose:** Core index for logical CPU 27.
- **Important symbols/config:** `27`.
- **Dependencies & integration:** Combined with package/die/thread data to construct full socket/core/thread map.
- **Risks:** Core numbering conventions can be non-contiguous across sockets.
- **Study notes:** ID equals logical CPU number here; not guaranteed globally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/core_siblings`
- **Purpose:** Cpumask for CPUs sharing higher-level core complex/package slice.
- **Important symbols/config:** `ffff0000,ffff0000`.
- **Dependencies & integration:** Should match `core_siblings_list`; used for topology grouping beyond single core.
- **Risks:** Misread bit ordering could map wrong CPUs.
- **Study notes:** Corresponds to 16 CPUs: `16-31,48-63`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/core_siblings_list`
- **Purpose:** List-form sibling domain for `core_siblings`.
- **Important symbols/config:** `16-31,48-63`.
- **Dependencies & integration:** Must stay equivalent to mask; likely aligns with package scope in this fixture.
- **Risks:** Overlap assumptions with `package_cpus_list` may hide layer distinctions.
- **Study notes:** Same range as package files in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/die_cpus`
- **Purpose:** Cpumask of CPUs in same die as CPU 27.
- **Important symbols/config:** `0f000000,0f000000`.
- **Dependencies & integration:** Should mirror `die_cpus_list`; used for die-aware capability mapping.
- **Risks:** Wrong die boundary affects NUMA/cache-domain interpretation in tests.
- **Study notes:** Smaller subset than package/core_siblings domain.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/die_cpus_list`
- **Purpose:** List-form die membership for CPU 27.
- **Important symbols/config:** `24-27,56-59`.
- **Dependencies & integration:** Companion to `die_cpus`; checked during parser normalization.
- **Risks:** Off-by-one range errors are common in synthetic fixtures.
- **Study notes:** 8 logical CPUs in die scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/die_id`
- **Purpose:** Die identifier for CPU 27.
- **Important symbols/config:** `7`.
- **Dependencies & integration:** Interpreted with `physical_package_id` + `die_cpus*`.
- **Risks:** Die ID meaning is package-local; global uniqueness should not be assumed.
- **Study notes:** Non-zero ID suggests multiple dies represented in fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/package_cpus`
- **Purpose:** Package/socket cpumask for CPU 27.
- **Important symbols/config:** `ffff0000,ffff0000`.
- **Dependencies & integration:** Must equal `package_cpus_list`; critical for socket topology emission.
- **Risks:** If package mask wrong, guest CPU placement logic tests become misleading.
- **Study notes:** Same mask as `core_siblings` in this synthetic environment.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/package_cpus_list`
- **Purpose:** Readable package CPU set for CPU 27.
- **Important symbols/config:** `16-31,48-63`.
- **Dependencies & integration:** List counterpart for `package_cpus`.
- **Risks:** Redundant representation requires synchronized updates.
- **Study notes:** Indicates CPU 27 belongs to package containing 16 logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 27.
- **Important symbols/config:** `1`.
- **Dependencies & integration:** Used with package masks/ranges to assign socket index in generated capabilities.
- **Risks:** Package IDs may be sparse/non-zero-based on some systems.
- **Study notes:** Confirms CPU 27 is on socket 1 in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/ppin`
- **Purpose:** Processor/package unique identifier fixture.
- **Important symbols/config:** `0x2b63d75919c401b`.
- **Dependencies & integration:** Potentially consumed by code paths that expose physical processor identity.
- **Risks:** Hardware IDs can be sensitive; synthetic/fixture use is safer than real captures.
- **Study notes:** Hex PPIN present, so tests may cover optional PPIN availability handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/thread_siblings`
- **Purpose:** SMT thread sibling cpumask for CPU 27.
- **Important symbols/config:** `08000000,08000000`.
- **Dependencies & integration:** Should match `thread_siblings_list`; key for threads-per-core derivation.
- **Risks:** Any mismatch impacts vCPU topology correctness in tests.
- **Study notes:** Two-thread SMT pairing shown.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu27/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set.
- **Important symbols/config:** `27,59`.
- **Dependencies & integration:** Companion to `thread_siblings`; often easiest assertion target in tests.
- **Risks:** Incoherence with `core_cpus_list` could indicate fixture corruption.
- **Study notes:** Same pair appears across `thread`, `core`, and `cluster` scopes, consistent with this topology model.

