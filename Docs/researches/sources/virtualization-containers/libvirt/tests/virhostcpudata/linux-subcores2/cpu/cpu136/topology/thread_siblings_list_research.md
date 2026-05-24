# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu136/topology/thread_siblings_list

Source group: `group-031480-b61d0dd7589f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu136/topology/core_id`

- **Observed value:** `2272`
- **Purpose:** Captures Linux sysfs CPU topology attribute `core_id` for logical CPU `136` in a libvirt host-CPU-data test fixture.
- **Important symbol/config:** `core_id` is the per-package core identifier used by topology logic to group logical CPUs into cores.
- **Dependencies:** Read by libvirt test code that parses snapshot data under `virhostcpudata` and reconstructs host CPU topology.
- **Integration role:** Helps validate that libvirt correctly interprets non-trivial core numbering (not small contiguous IDs).
- **Risks:** Assumptions that `core_id` is dense/small could break parsing or matching; this value stress-tests that.
- **Study note:** High numeric `core_id` suggests fixture is designed to exercise edge/large-ID topology handling.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu136/topology/core_siblings_list`

- **Observed value:** `136`
- **Purpose:** Snapshot of CPUs sharing the same physical package (“core siblings” in Linux topology naming for package-level mask/list).
- **Important symbol/config:** `core_siblings_list` contains CPU list syntax; here it is a single CPU entry.
- **Dependencies:** Consumed by topology parsing code that builds socket/package sibling relationships.
- **Integration role:** Verifies parser behavior for degenerate/single-entry sibling lists.
- **Risks:** Code that expects ranges or comma-separated lists may mishandle a single scalar entry.
- **Study note:** Single-element package sibling list is unusual on multi-core systems and likely intentional for this test scenario.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu136/topology/physical_package_id`

- **Observed value:** `17`
- **Purpose:** Records package/socket ID for CPU `136`.
- **Important symbol/config:** `physical_package_id` is the key socket grouping field in sysfs topology.
- **Dependencies:** Used alongside sibling lists and core/thread IDs by libvirt host topology model construction.
- **Integration role:** Ensures CPU `136` maps to package `17` during test validation.
- **Risks:** If package IDs are assumed low/contiguous from zero, non-default IDs like `17` can expose bugs.
- **Study note:** Value indicates fixture likely models a large multi-socket or partitioned environment.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu136/topology/thread_siblings_list`

- **Observed value:** `136`
- **Purpose:** Captures SMT/thread sibling set for logical CPU `136`.
- **Important symbol/config:** `thread_siblings_list` lists logical CPUs in the same core (hardware threads).
- **Dependencies:** Parsed by logic determining SMT presence and thread-per-core relationships.
- **Integration role:** Confirms handling of single-thread core cases (no sibling thread partner visible).
- **Risks:** Parsers or heuristics that assume SMT pairs may misclassify topology when list cardinality is 1.
- **Study note:** Combined with `core_siblings_list=136`, this fixture appears tailored to test minimal sibling relationships under “subcores” conditions.

