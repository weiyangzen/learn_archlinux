# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/topology/thread_siblings_list

Source group: `group-030004-47382bc7ee5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/topology/core_id`

- **Purpose:** Fixture value for CPU5’s Linux sysfs topology, indicating which core within a package/die this logical CPU belongs to.
- **Important symbol/config:** `core_id = 0`.
- **Dependencies:** Consumed by libvirt test tooling that reads `system/cpu/*/topology/*` in `vircaps2xmldata` test data.
- **Integration role:** Helps validate capability-to-XML conversion for HMAT-related host topology by providing per-CPU core mapping input.
- **Risks:** If mismatched with sibling/package data, tests may represent impossible topology and hide parser/normalization bugs.
- **Study notes:** `core_id` is local to package/die context, not globally unique across all CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/topology/die_id`

- **Purpose:** Fixture value describing CPU5’s die placement.
- **Important symbol/config:** `die_id = 0`.
- **Dependencies:** Parsed alongside other topology files (`physical_package_id`, `core_id`, siblings lists) by libvirt test code.
- **Integration role:** Contributes die-level grouping used when constructing/validating host CPU topology in generated capabilities XML.
- **Risks:** Die semantics vary by kernel/arch; hardcoded fixture assumptions can become stale if parser behavior changes.
- **Study notes:** For this fixture, CPU5 is on die 0, so package differentiation is carried by `physical_package_id`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/topology/physical_package_id`

- **Purpose:** Fixture value for socket/package assignment of CPU5.
- **Important symbol/config:** `physical_package_id = 5`.
- **Dependencies:** Must be coherent with the rest of the synthetic sysfs tree for all CPUs in this test dataset.
- **Integration role:** Drives package/socket topology in caps XML conversion tests, relevant to NUMA/HMAT interpretation.
- **Risks:** High package ID with `core_id=0`/`die_id=0` is valid but easy to misread; inconsistent cross-file data can produce misleading expected outputs.
- **Study notes:** Indicates CPU5 is modeled as belonging to package/socket 5, likely part of a multi-socket synthetic scenario.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu5/topology/thread_siblings_list`

- **Purpose:** Fixture listing SMT thread siblings for logical CPU5.
- **Important symbol/config:** `thread_siblings_list = 5`.
- **Dependencies:** Interpreted with `core_id` to infer whether SMT is present for this CPU in the fixture.
- **Integration role:** Affects how libvirt test logic derives threads-per-core and sibling relationships in capabilities XML.
- **Risks:** Singleton sibling list implies no paired hyperthread; if other CPUs suggest SMT globally, mixed patterns must be intentional.
- **Study notes:** Value `5` means CPU5 is only sibling of itself in this fixture view (effectively 1 thread for this core).

