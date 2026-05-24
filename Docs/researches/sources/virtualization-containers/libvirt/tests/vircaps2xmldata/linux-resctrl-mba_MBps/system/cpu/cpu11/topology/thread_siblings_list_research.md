# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/thread_siblings_list

Source group: `group-030554-4c9cc0410ed5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/cluster_cpus`
- **Purpose & integration role:** Fixture for Linux sysfs `cluster_cpus`; consumed by libvirt `vircaps2xml` tests to model CPU11’s cluster membership.
- **Important symbols/config:** `0008,00000800` is a cpumask encoding CPUs `11` and `35`.
- **Dependencies:** Must stay consistent with `cluster_cpus_list`, `thread_siblings`, `core_cpus`.
- **Risks & study notes:** Comma-separated hex mask ordering is easy to misread; verify parser endianness/chunk interpretation in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/cluster_cpus_list`
- **Purpose & integration role:** Human-readable companion to `cluster_cpus` mask for test validation.
- **Important symbols/config:** `11,35` indicates two logical CPUs in the same cluster.
- **Dependencies:** Should round-trip with `cluster_cpus` and match `thread_siblings_list`/`core_cpus_list`.
- **Risks & study notes:** Any drift from mask file can cause false parser failures or hide parser bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/cluster_id`
- **Purpose & integration role:** Supplies cluster identifier for CPU11 topology modeling.
- **Important symbols/config:** `148` is the cluster ID used in this synthetic topology dataset.
- **Dependencies:** Interpreted alongside `cluster_cpus*` files.
- **Risks & study notes:** ID semantics are kernel/platform-defined; tests should assert consistency, not universal numeric meaning.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/core_cpus`
- **Purpose & integration role:** Core membership cpumask for CPU11 in fixture topology.
- **Important symbols/config:** `0008,00000800` again maps to CPUs `11` and `35` (SMT pair).
- **Dependencies:** Must align with `core_cpus_list`, `thread_siblings*`, and `core_id`.
- **Risks & study notes:** Duplicate semantics across files can mask errors if all are copied incorrectly together.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/core_cpus_list`
- **Purpose & integration role:** Readable core sibling list for CPU11.
- **Important symbols/config:** `11,35`.
- **Dependencies:** Paired with `core_cpus`; cross-check with `thread_siblings_list`.
- **Risks & study notes:** Useful as parser oracle; mismatch with hex mask is a high-signal fixture defect.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/core_id`
- **Purpose & integration role:** Identifies which core CPU11 belongs to.
- **Important symbols/config:** `10` core ID.
- **Dependencies:** Interpreted with `core_cpus*`; no direct meaning without sibling set context.
- **Risks & study notes:** Core IDs are not guaranteed contiguous across all systems; tests should avoid over-assuming numbering patterns.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/core_siblings`
- **Purpose & integration role:** Package-level sibling mask exposed via `core_siblings` sysfs in fixture.
- **Important symbols/config:** `aaaa,aaaaaaaa` encodes odd CPUs up to 47.
- **Dependencies:** Must match `core_siblings_list`, `die_cpus*`, `package_cpus*`.
- **Risks & study notes:** Pattern suggests synthetic alternating-CPU topology; good for parser coverage, less representative of common contiguous masks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/core_siblings_list`
- **Purpose & integration role:** Explicit sibling CPU list for `core_siblings` mask.
- **Important symbols/config:** `1,3,5,...,47` (all odd logical CPUs).
- **Dependencies:** Should be equivalent to `core_siblings` and mirror die/package lists in this fixture.
- **Risks & study notes:** Long explicit list helps detect off-by-one and mask-chunk parsing bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/die_cpus`
- **Purpose & integration role:** Die-level CPU mask for CPU11.
- **Important symbols/config:** `aaaa,aaaaaaaa` (same odd-CPU set).
- **Dependencies:** Aligned with `die_cpus_list` and, in this fixture, equal to `package_cpus/core_siblings`.
- **Risks & study notes:** Equal die/package masks imply single-die package in test model; code should still support multi-die divergence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/die_cpus_list`
- **Purpose & integration role:** Readable die membership list.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Companion to `die_cpus`; expected to match package/core sibling scope here.
- **Risks & study notes:** Redundant fields are valuable for fixture sanity checks in research scripts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/die_id`
- **Purpose & integration role:** Die identifier for CPU11.
- **Important symbols/config:** `1`.
- **Dependencies:** Meaningful with `die_cpus*` and `physical_package_id`.
- **Risks & study notes:** Numeric value alone is not topology shape; rely on mask/list files for structure.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/package_cpus`
- **Purpose & integration role:** Physical package CPU mask for CPU11.
- **Important symbols/config:** `aaaa,aaaaaaaa` (odd CPUs set).
- **Dependencies:** Must match `package_cpus_list`; currently same as die/core_siblings masks.
- **Risks & study notes:** If future fixtures add multiple dies per package, this equality may no longer hold.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/package_cpus_list`
- **Purpose & integration role:** List form of package membership.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Pair with `package_cpus`; cross-validated by `physical_package_id=1`.
- **Risks & study notes:** Good reference for expected host capability grouping in generated XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/physical_package_id`
- **Purpose & integration role:** Socket/package index for CPU11.
- **Important symbols/config:** `1`.
- **Dependencies:** Used with `package_cpus*` to place CPU11 in package topology.
- **Risks & study notes:** Package IDs are host-specific labels; parser should treat as identifiers, not ordered ranks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/thread_siblings`
- **Purpose & integration role:** SMT thread sibling mask for CPU11.
- **Important symbols/config:** `0008,00000800` => CPUs `11` and `35`.
- **Dependencies:** Must align with `thread_siblings_list` and typically `core_cpus*`.
- **Risks & study notes:** Key file for validating hyperthread pairing logic in capability extraction.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu11/topology/thread_siblings_list`
- **Purpose & integration role:** Explicit SMT sibling list for CPU11.
- **Important symbols/config:** `11,35`.
- **Dependencies:** Companion to `thread_siblings`; should match `core_cpus_list` in this topology.
- **Risks & study notes:** Minimal two-entry list is a strong sanity check for SMT-aware scheduler/capability parsing paths.

