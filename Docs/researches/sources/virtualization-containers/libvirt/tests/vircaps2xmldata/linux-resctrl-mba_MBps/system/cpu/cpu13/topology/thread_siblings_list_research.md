# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/thread_siblings_list

Source group: `group-030568-319f10e722fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose:** Hex cpumask for CPUs in `cpu13`’s cluster topology scope.
- **Important symbols/config:** `0020,00002000` encodes CPUs `{13,37}` in kernel cpumask hex format.
- **Dependencies:** Must align with [`cluster_cpus_list`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/cluster_cpus_list ) and parser logic that handles comma-separated mask segments.
- **Integration role:** Test fixture input for libvirt capability/topology extraction.
- **Risks:** Hex/list mismatch would cause incorrect cluster membership inference.
- **Study notes:** Same mask appears for core/thread sibling pair, implying cluster granularity here equals SMT pair.

### `cluster_cpus_list`
- **Purpose:** Human-readable CPU list for `cpu13` cluster membership.
- **Important symbols/config:** `13,37`.
- **Dependencies:** Should be semantically equivalent to [`cluster_cpus`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/cluster_cpus ).
- **Integration role:** Alternative input path for code preferring list format over hex mask.
- **Risks:** Ordering/format assumptions in parser (comma-separated integers) can break if changed.
- **Study notes:** Indicates two-way SMT sibling mapping for this topology level.

### `cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu13`.
- **Important symbols/config:** `144`.
- **Dependencies:** Consumed with cluster CPU masks/lists to group logical CPUs.
- **Integration role:** Stable key for cluster grouping in capability XML generation.
- **Risks:** ID reuse/collision in fixtures could hide grouping bugs.
- **Study notes:** High, non-sequential ID suggests kernel-provided identifier, not synthetic test numbering.

### `core_cpus`
- **Purpose:** Hex cpumask for CPUs sharing the same core as `cpu13`.
- **Important symbols/config:** `0020,00002000` => CPUs `{13,37}`.
- **Dependencies:** Must match [`core_cpus_list`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/core_cpus_list ) and `thread_siblings*`.
- **Integration role:** Validates core-level sibling detection.
- **Risks:** Divergence from thread siblings would indicate inconsistent SMT modeling.
- **Study notes:** Core appears to be exactly one SMT pair in this fixture.

### `core_cpus_list`
- **Purpose:** List-format core sibling set for `cpu13`.
- **Important symbols/config:** `13,37`.
- **Dependencies:** Equivalent to [`core_cpus`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/core_cpus ).
- **Integration role:** Readable fixture for core membership validation.
- **Risks:** Parser differences between mask/list paths may produce subtle inconsistencies.
- **Study notes:** Reinforces 2-thread core topology.

### `core_id`
- **Purpose:** Core index for `cpu13`.
- **Important symbols/config:** `8`.
- **Dependencies:** Interpreted together with package/die identifiers.
- **Integration role:** Used by topology exporters to label core placement.
- **Risks:** Duplicate or off-by-one core IDs can corrupt topology hierarchy tests.
- **Study notes:** Core ID is independent of logical CPU ID.

### `core_siblings`
- **Purpose:** Hex cpumask for all CPUs in same physical package as `cpu13` (Linux naming convention).
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match [`core_siblings_list`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/core_siblings_list ).
- **Integration role:** Package-level scope for scheduler/topology discovery paths.
- **Risks:** Nontrivial alternating-bit mask increases parser correctness importance.
- **Study notes:** Pattern corresponds to odd CPU IDs `1..47`, consistent with split package layout.

### `core_siblings_list`
- **Purpose:** List-format package sibling CPUs for `cpu13`.
- **Important symbols/config:** `1,3,5,...,47` (odd CPUs).
- **Dependencies:** Equivalent to [`core_siblings`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/core_siblings ).
- **Integration role:** Cross-check for package mask decoding.
- **Risks:** Long lists are prone to truncation/manual edit errors in fixtures.
- **Study notes:** Suggests package interleaving across logical CPU numbering.

### `die_cpus`
- **Purpose:** Hex cpumask for CPUs in same die as `cpu13`.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Should match [`die_cpus_list`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/die_cpus_list ).
- **Integration role:** Tests die-level topology handling (when die granularity is exposed).
- **Risks:** If die and package masks are identical unintentionally, die-specific bugs may be masked.
- **Study notes:** In this fixture, die scope equals package scope.

### `die_cpus_list`
- **Purpose:** List-format die membership for `cpu13`.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Must equal [`die_cpus`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/die_cpus ).
- **Integration role:** Enables list-based die parsing path tests.
- **Risks:** Equality with package list reduces topology diversity in this case.
- **Study notes:** Indicates one die represented per package slice in this synthetic environment.

### `die_id`
- **Purpose:** Die identifier for `cpu13`.
- **Important symbols/config:** `1`.
- **Dependencies:** Combined with `physical_package_id` and die masks for hierarchy assembly.
- **Integration role:** Key field for die grouping in capability output.
- **Risks:** Misinterpreting ID domain (global vs per-package) can cause grouping errors.
- **Study notes:** Here `die_id` equals package ID, reinforcing merged die/package scope.

### `package_cpus`
- **Purpose:** Hex cpumask for all CPUs in `cpu13`’s physical package.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must align with [`package_cpus_list`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/package_cpus_list ) and `physical_package_id`.
- **Integration role:** Primary package membership fixture for topology export logic.
- **Risks:** Complex mask formatting can expose endian/segment parsing bugs.
- **Study notes:** Matches core_siblings/die_cpus in this test snapshot.

### `package_cpus_list`
- **Purpose:** List-format package membership.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Equivalent to [`package_cpus`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/package_cpus ).
- **Integration role:** Redundant representation for parser cross-validation.
- **Risks:** Any divergence from mask can create flaky expected-output behavior.
- **Study notes:** Odd-only set implies even CPUs likely belong to another package.

### `physical_package_id`
- **Purpose:** Physical socket/package ID for `cpu13`.
- **Important symbols/config:** `1`.
- **Dependencies:** Interacts with `package_cpus*`, `core_id`, and die metadata.
- **Integration role:** Determines socket grouping in generated capabilities XML.
- **Risks:** Wrong package ID causes large-scale misgrouping across CPUs.
- **Study notes:** Consistent with package lists containing `cpu13`.

### `thread_siblings`
- **Purpose:** Hex cpumask for SMT thread siblings of `cpu13`.
- **Important symbols/config:** `0020,00002000` => `{13,37}`.
- **Dependencies:** Should match [`thread_siblings_list`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/thread_siblings_list ) and often `core_cpus*`.
- **Integration role:** Validates SMT topology detection path.
- **Risks:** If thread mask inconsistent with core mask, topology model may be ambiguous.
- **Study notes:** Exact 2-thread SMT pair fixture.

### `thread_siblings_list`
- **Purpose:** List-format SMT sibling set for `cpu13`.
- **Important symbols/config:** `13,37`.
- **Dependencies:** Equivalent to [`thread_siblings`]( /home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu13/topology/thread_siblings ).
- **Integration role:** Readable sibling source for expected-topology checks.
- **Risks:** Parser assumptions about delimiter/whitespace can break if format changes.
- **Study notes:** Confirms one sibling partner; no broader SMT group beyond pair.

