# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/thread_siblings_list

Source group: `group-030792-08adc5611b27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/cluster_cpus`
- **Purpose:** Sysfs-style cpumask for CPUs in `cpu42`’s cluster in this libvirt test fixture.
- **Key config/symbols:** `0400,00040000` (hex bitmap split into 32-bit groups).
- **Dependencies/integration:** Should align with `cluster_cpus_list` and `cluster_id`; used by topology/capabilities parsing paths.
- **Risks/study notes:** Bitmask parsing is endianness/order-sensitive; here it appears to encode CPUs `18` and `42`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the same cluster scope.
- **Key config/symbols:** `18,42`.
- **Dependencies/integration:** Cross-check target for `cluster_cpus` mask decoding.
- **Risks/study notes:** Any list/mask mismatch can cause false failures in parser validation tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu42`.
- **Key config/symbols:** `14`.
- **Dependencies/integration:** Interpreted together with `cluster_cpus*` to group CPUs logically.
- **Risks/study notes:** ID alone has no meaning unless CPU membership files are consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/core_cpus`
- **Purpose:** Core-level cpumask for `cpu42`.
- **Key config/symbols:** `0400,00040000`.
- **Dependencies/integration:** Mirrors `thread_siblings` in this dataset, implying 2-thread core membership.
- **Risks/study notes:** Confirms fixture expects SMT sibling pair `{18,42}`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Key config/symbols:** `18,42`.
- **Dependencies/integration:** Must match `core_cpus` and `core_id`.
- **Risks/study notes:** Useful quick signal that `cpu42` is hyperthread-paired with `cpu18`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/core_id`
- **Purpose:** Core index containing `cpu42`.
- **Key config/symbols:** `7`.
- **Dependencies/integration:** Interpreted with `core_cpus*`; parser may map `(package, core_id)` to logical core topology.
- **Risks/study notes:** Reused core IDs across packages are common; package context matters.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/core_siblings`
- **Purpose:** Package-level sibling mask (all cores/threads in socket domain for this fixture).
- **Key config/symbols:** `5555,55555555`.
- **Dependencies/integration:** Must align with `core_siblings_list`, `die_cpus*`, and `package_cpus*`.
- **Risks/study notes:** Alternating-bit mask pattern suggests only even-numbered logical CPUs are present in this synthetic topology view.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/core_siblings_list`
- **Purpose:** Expanded CPU list of `core_siblings`.
- **Key config/symbols:** `0,2,4,...,46` (even CPUs only).
- **Dependencies/integration:** Should decode exactly from `5555,55555555`.
- **Risks/study notes:** Good parser test for long comma-separated CPU ranges without dash compression.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/die_cpus`
- **Purpose:** Die-level cpumask for `cpu42`.
- **Key config/symbols:** `5555,55555555`.
- **Dependencies/integration:** Equal to `core_siblings` here, indicating one die domain matching socket-visible CPUs.
- **Risks/study notes:** Equality across hierarchy levels is valid but can mask bugs if parser assumes strict differences.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/die_cpus_list`
- **Purpose:** List form of die-level CPU membership.
- **Key config/symbols:** `0,2,4,...,46`.
- **Dependencies/integration:** Must stay in sync with `die_cpus` and `die_id`.
- **Risks/study notes:** Repetition across files is intentional fixture design; drift introduces brittle tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/die_id`
- **Purpose:** Die identifier for `cpu42`.
- **Key config/symbols:** `0`.
- **Dependencies/integration:** Combined with `physical_package_id` to model die/package hierarchy.
- **Risks/study notes:** Single-die value simplifies topology; less coverage for multi-die edge cases.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/package_cpus`
- **Purpose:** Package (socket) cpumask.
- **Key config/symbols:** `5555,55555555`.
- **Dependencies/integration:** Should match `package_cpus_list` and `physical_package_id`.
- **Risks/study notes:** Same mask as die/core sibling scope indicates collapsed hierarchy in this test scenario.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/package_cpus_list`
- **Purpose:** Socket CPU membership list.
- **Key config/symbols:** `0,2,4,...,46`.
- **Dependencies/integration:** Verifies mask-to-list conversion at package level.
- **Risks/study notes:** Even-only CPU set may expose assumptions that logical CPU IDs are contiguous.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/physical_package_id`
- **Purpose:** Physical socket ID for `cpu42`.
- **Key config/symbols:** `0`.
- **Dependencies/integration:** Parent key for `package_cpus*` grouping.
- **Risks/study notes:** Single-package fixtures do not test multi-socket disambiguation paths.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/thread_siblings`
- **Purpose:** SMT thread sibling bitmask for `cpu42`.
- **Key config/symbols:** `0400,00040000`.
- **Dependencies/integration:** Should align with `thread_siblings_list`; also consistent with `core_cpus*`.
- **Risks/study notes:** Critical for libvirt CPU topology export accuracy (threads-per-core inference).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu42/topology/thread_siblings_list`
- **Purpose:** Thread sibling list for `cpu42`.
- **Key config/symbols:** `18,42`.
- **Dependencies/integration:** Directly paired with `thread_siblings`; confirms 2-way SMT relationship.
- **Risks/study notes:** Strong regression sentinel: if parser drops one sibling, guest vCPU topology mapping can be wrong.

