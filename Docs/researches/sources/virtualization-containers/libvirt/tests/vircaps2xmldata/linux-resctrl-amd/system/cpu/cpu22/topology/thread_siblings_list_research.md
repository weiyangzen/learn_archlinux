# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/thread_siblings_list

Source group: `group-030163-0477be2fe3af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/cluster_cpus`
- **Purpose:** Fixture for sysfs `cluster_cpus` bitmap for logical CPU 22.
- **Important data:** `00400000,00400000` encodes CPUs `22,54`.
- **Dependencies:** Must match `cluster_cpus_list`; consumed by libvirt topology parsing tests.
- **Integration role:** Validates cpumap decoding in `vircaps2xml` test inputs.
- **Risks:** Bitmask/list mismatch would cause false parser failures.
- **Study notes:** Pattern mirrors thread/core pairing, suggesting “cluster” equals SMT pair on this host.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership for CPU 22.
- **Important data:** `22,54`.
- **Dependencies:** Must be equivalent to `cluster_cpus` bitmap.
- **Integration role:** Cross-check path for list-based parser logic.
- **Risks:** If kernel format assumptions change, test fixture may stale.
- **Study notes:** Confirms a 32-offset sibling relationship (22 + 32 = 54).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/cluster_id`
- **Purpose:** Cluster identifier fixture.
- **Important data:** `65535` (common sentinel meaning “no valid cluster id”).
- **Dependencies:** Parsed as integer attribute; may interact with optional topology levels.
- **Integration role:** Tests behavior when cluster topology is unavailable/disabled.
- **Risks:** Treating `65535` as real ID could generate bogus XML topology.
- **Study notes:** Important edge case for AMD systems lacking cluster semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/core_cpus`
- **Purpose:** Bitmap for CPUs sharing the same core as CPU 22.
- **Important data:** `00400000,00400000` => CPUs `22,54`.
- **Dependencies:** Must match `core_cpus_list` and thread sibling files.
- **Integration role:** Verifies SMT/core grouping extraction.
- **Risks:** Inconsistent core/thread files can hide parser regressions.
- **Study notes:** Here core membership is exactly two hyperthreads.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/core_cpus_list`
- **Purpose:** List form of core-sharing CPUs.
- **Important data:** `22,54`.
- **Dependencies:** Equivalent to `core_cpus`.
- **Integration role:** Supports tests that parse cpulist strings directly.
- **Risks:** Ordering/format normalization differences may affect strict comparisons.
- **Study notes:** Matches expected SMT pair for one physical core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/core_id`
- **Purpose:** Physical core index within package/die topology.
- **Important data:** `18`.
- **Dependencies:** Interpreted alongside sibling sets and package/die IDs.
- **Integration role:** Feeds XML attributes for CPU topology identity.
- **Risks:** Assuming contiguous core IDs across dies/packages can be wrong.
- **Study notes:** Core ID is not equal to CPU ID; parser must keep them distinct.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/core_siblings`
- **Purpose:** Bitmap of CPUs in same package/socket domain (kernel `core_siblings` semantics).
- **Important data:** `ffff0000,ffff0000` => `16-31,48-63`.
- **Dependencies:** Must match `core_siblings_list`; related to `package_cpus`.
- **Integration role:** Tests higher-level sibling domain extraction.
- **Risks:** Misreading cpumap word order can invert CPU sets.
- **Study notes:** Equals package domain in this fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/core_siblings_list`
- **Purpose:** List form of package-level siblings for CPU 22.
- **Important data:** `16-31,48-63`.
- **Dependencies:** Equivalent to `core_siblings`.
- **Integration role:** Sanity anchor for list parser path.
- **Risks:** Range parsing bugs (`a-b`) can silently truncate sets.
- **Study notes:** Indicates socket-local CPUs split into two 16-CPU bands.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/die_cpus`
- **Purpose:** Bitmap of CPUs on the same die as CPU 22.
- **Important data:** `00f00000,00f00000` => `20-23,52-55`.
- **Dependencies:** Must match `die_cpus_list`; tied to `die_id`.
- **Integration role:** Validates die-level topology handling in capabilities generation.
- **Risks:** Incorrect die grouping affects NUMA/placement decisions in downstream logic.
- **Study notes:** Die appears as a subset of package with 8 logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/die_cpus_list`
- **Purpose:** List representation of same-die CPUs.
- **Important data:** `20-23,52-55`.
- **Dependencies:** Must equal decoded `die_cpus` map.
- **Integration role:** Tests cpulist parsing and die domain correctness.
- **Risks:** Off-by-one in range decoding would distort die boundaries.
- **Study notes:** Reinforces the 32-offset pairing pattern across threads.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/die_id`
- **Purpose:** Die index for CPU 22.
- **Important data:** `6`.
- **Dependencies:** Interpreted with package ID and die CPU sets.
- **Integration role:** Ensures XML output includes stable die identification.
- **Risks:** Assuming die IDs start at 0 per package may not hold across platforms.
- **Study notes:** Useful for checking multi-die socket modeling in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/package_cpus`
- **Purpose:** Bitmap of all CPUs in the same physical package/socket.
- **Important data:** `ffff0000,ffff0000` => `16-31,48-63`.
- **Dependencies:** Must match `package_cpus_list` and aligns with `physical_package_id`.
- **Integration role:** Core socket-topology fixture for libvirt capability synthesis.
- **Risks:** Socket scope errors propagate to guest pinning/topology exposure.
- **Study notes:** Same set as `core_siblings` in this kernel snapshot.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/package_cpus_list`
- **Purpose:** Cpulist form of package membership.
- **Important data:** `16-31,48-63`.
- **Dependencies:** Equivalent to `package_cpus`.
- **Integration role:** Validates list parser for socket-level domain.
- **Risks:** Formatting normalization differences may break exact-text fixtures.
- **Study notes:** Confirms CPU22 belongs to socket subset not including CPUs 0-15.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 22.
- **Important data:** `1`.
- **Dependencies:** Should align with `package_cpus*` membership.
- **Integration role:** Drives package index in generated capabilities XML.
- **Risks:** Mis-association between package ID and CPU mask causes inconsistent topology trees.
- **Study notes:** Implies at least one other package exists (ID 0 likely elsewhere).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/ppin`
- **Purpose:** Processor package identifier value fixture.
- **Important data:** `0x2b63d75919c401b`.
- **Dependencies:** Requires parser support for hex string handling.
- **Integration role:** Tests optional CPU/package identity field ingestion.
- **Risks:** PPIN exposure can be privileged/optional; parser must tolerate absence in other datasets.
- **Study notes:** Treat as opaque identifier; no arithmetic meaning in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/thread_siblings`
- **Purpose:** Bitmap of SMT thread siblings for CPU 22.
- **Important data:** `00400000,00400000` => `22,54`.
- **Dependencies:** Must match `thread_siblings_list`; usually mirrors `core_cpus`.
- **Integration role:** Verifies thread topology exported to capabilities.
- **Risks:** If SMT disabled/enabled assumptions differ, fixture expectations can fail.
- **Study notes:** Confirms two-thread SMT core in this environment.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important data:** `22,54`.
- **Dependencies:** Equivalent to `thread_siblings`.
- **Integration role:** Covers cpulist decoding path for thread siblings.
- **Risks:** Divergence from `core_cpus_list` would indicate topology inconsistency or fixture corruption.
- **Study notes:** Final consistency check: cluster/core/thread all resolve to same pair for CPU22.

