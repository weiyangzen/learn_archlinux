# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/thread_siblings_list

Source group: `group-030177-fe7e5a9b58c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/cluster_cpus`
- **Purpose:** Sysfs fixture for CPU-cluster membership as a hex cpumask.
- **Important data:** `01000000,01000000` (same 2-CPU set represented in list form elsewhere as `24,56`).
- **Dependencies:** Pairs with `cluster_cpus_list`; both should stay semantically aligned.
- **Integration role:** In this libvirt test path, topology ingestion primarily uses id fields + `thread_siblings_list`; this file mainly adds fixture realism.
- **Risks / study notes:** Hex-mask formatting/endian interpretation can be error-prone if future code starts parsing this file directly.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership list for cpu24.
- **Important data:** `24,56` (SMT pair across sibling threads).
- **Dependencies:** Must match `cluster_cpus` mask.
- **Integration role:** Mostly fixture completeness; useful for cross-checking topology consistency.
- **Risks / study notes:** If list/mask diverge, debugging topology regressions becomes difficult.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/cluster_id`
- **Purpose:** Cluster identifier for cpu24.
- **Important data:** `65535` (large sentinel-like value rather than negative).
- **Dependencies:** Read via `virHostCPUGetCluster()` (`virhostcpu.c`) into capabilities CPU records.
- **Integration role:** Propagates to formatted capabilities XML (`cluster_id` attribute).
- **Risks / study notes:** Libvirt only normalizes missing/negative cluster IDs to `0`; `65535` is preserved, so tests cover nontrivial cluster-id handling.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/core_cpus`
- **Purpose:** Hex cpumask for CPUs in same core.
- **Important data:** `01000000,01000000` (cpu24 + cpu56 pair).
- **Dependencies:** Should match `core_cpus_list` and `thread_siblings*`.
- **Integration role:** Fixture fidelity for Linux topology layout.
- **Risks / study notes:** Not the primary parser target in inspected libvirt path; can silently rot if not cross-validated.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/core_cpus_list`
- **Purpose:** List-form same-core CPUs.
- **Important data:** `24,56`.
- **Dependencies:** Mirrors `core_cpus` and `thread_siblings_list`.
- **Integration role:** Helps encode realistic AMD SMT core topology in test data.
- **Risks / study notes:** Any mismatch with `core_id`/siblings patterns can produce confusing expected XML deltas.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/core_id`
- **Purpose:** Core index for cpu24.
- **Important data:** `24`.
- **Dependencies:** Read by `virHostCPUGetCore()` and emitted in capabilities topology.
- **Integration role:** One of the key scalar topology fields actively consumed by libvirt.
- **Risks / study notes:** Core numbering here is package-local style in fixture; assumptions about global contiguous IDs may break downstream tooling.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/core_siblings`
- **Purpose:** Hex cpumask of all CPUs in the same socket/package-local sibling domain.
- **Important data:** `ffff0000,ffff0000` (maps to `16-31,48-63`).
- **Dependencies:** Must align with `core_siblings_list` and package-level files.
- **Integration role:** Encodes broader sibling domain beyond a single core.
- **Risks / study notes:** Large masks are prone to transcription mistakes; list companion is critical for sanity checks.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/core_siblings_list`
- **Purpose:** Readable sibling-domain list for cpu24.
- **Important data:** `16-31,48-63`.
- **Dependencies:** Corresponds to `core_siblings` and equals package CPU set in this fixture.
- **Integration role:** Documents socket-local CPU span.
- **Risks / study notes:** Equality with package set indicates this topology level may collapse on this platform model.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/die_cpus`
- **Purpose:** Hex cpumask for CPUs in the same die.
- **Important data:** `0f000000,0f000000` (list form `24-27,56-59`).
- **Dependencies:** Paired with `die_cpus_list`; should cohere with `die_id`.
- **Integration role:** Provides die granularity for fixture realism.
- **Risks / study notes:** If die cpuset and `die_id` disagree across peer CPU dirs, topology inference tests become flaky.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/die_cpus_list`
- **Purpose:** List-form die membership for cpu24.
- **Important data:** `24-27,56-59`.
- **Dependencies:** Mirrors `die_cpus`; ties to `die_id=7`.
- **Integration role:** Captures subgrouping between core and package scopes.
- **Risks / study notes:** Useful quick validator when editing fixture blocks per die.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/die_id`
- **Purpose:** Die identifier for cpu24.
- **Important data:** `7`.
- **Dependencies:** Parsed by `virHostCPUGetDie()` and written to capabilities XML.
- **Integration role:** Actively used scalar topology input in capabilities generation.
- **Risks / study notes:** Missing/negative dies are normalized to `0`; positive nonzero IDs like this exercise normal path.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/package_cpus`
- **Purpose:** Hex cpumask for socket/package membership.
- **Important data:** `ffff0000,ffff0000`.
- **Dependencies:** Must align with `package_cpus_list` and `physical_package_id`.
- **Integration role:** Represents package boundary in Linux sysfs snapshot.
- **Risks / study notes:** Same value as `core_siblings` in this fixture; refactors should not assume those files always differ.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important data:** `16-31,48-63`.
- **Dependencies:** Companion to `package_cpus`.
- **Integration role:** Readability + consistency guard for package-level topology.
- **Risks / study notes:** Strong anchor for verifying socket partitioning in handcrafted fixture updates.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID for cpu24.
- **Important data:** `1`.
- **Dependencies:** Parsed via `virHostCPUGetSocket()`; included in CPU topology output.
- **Integration role:** Core field used by capabilities NUMA/topology composition.
- **Risks / study notes:** Libvirt maps missing/negative package IDs to `0`; this file validates nonzero-socket behavior.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/ppin`
- **Purpose:** Processor Persistent ID fixture value.
- **Important data:** `0x2b63d75919c401b`.
- **Dependencies:** No direct parser hit in inspected capabilities/resctrl test path.
- **Integration role:** Sysfs completeness / future-proofing of captured topology snapshot.
- **Risks / study notes:** Potentially sensitive/stable identifier in real systems; as fixture data, keep synthetic/anonymized where required.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/thread_siblings`
- **Purpose:** Hex cpumask for hardware thread siblings of cpu24.
- **Important data:** `01000000,01000000` (pair `24,56`).
- **Dependencies:** Must match `thread_siblings_list`.
- **Integration role:** Parallel representation of SMT pairing.
- **Risks / study notes:** Current libvirt topology read path uses the `_list` variant, so discrepancies could hide until another consumer reads mask form.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu24/topology/thread_siblings_list`
- **Purpose:** Primary sibling list consumed by libvirt for per-CPU sibling bitmap.
- **Important data:** `24,56`.
- **Dependencies:** Read by `virHostCPUGetSiblingsList()` (`thread_siblings_list` path).
- **Integration role:** Directly feeds `cpu->siblings` in capabilities population and later XML formatting.
- **Risks / study notes:** This is the highest-impact file in this group; malformed cpulist syntax or wrong pairing directly changes generated capabilities XML and related tests.

