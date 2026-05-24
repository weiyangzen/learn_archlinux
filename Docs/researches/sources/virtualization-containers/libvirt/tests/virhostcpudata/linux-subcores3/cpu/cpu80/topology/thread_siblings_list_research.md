# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu80/topology/thread_siblings_list

Source group: `group-031773-ec004cfb877c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu80/topology/core_id`
- **Purpose:** Captures Linux sysfs `core_id` for logical CPU `80` in a libvirt host-CPU-topology test fixture.
- **Important symbol/config:** `2088` (non-trivial, high core ID; useful for testing non-dense numbering).
- **Dependencies:** Interpreted together with `thread_siblings_list`, `core_siblings_list`, and `physical_package_id` from the same CPU snapshot.
- **Integration role:** Helps libvirt test parsing/normalization of per-CPU topology metadata from `/sys/devices/system/cpu/.../topology`.
- **Risks:** Code that assumes small/contiguous core IDs may fail or mis-map topology.
- **Study notes:** Verify whether nearby CPUs in this dataset share/differ on `core_id` to confirm expected grouping logic.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu80/topology/core_siblings_list`
- **Purpose:** Records package-level sibling CPUs for CPU `80`.
- **Important symbol/config:** `80,88,96,104,112` (5 logical CPUs listed as core siblings).
- **Dependencies:** Semantics come from Linux topology sysfs; must align with `physical_package_id` and per-CPU entries for listed siblings.
- **Integration role:** Used to validate libvirt’s socket/package sibling discovery and CPU set parsing.
- **Risks:** Parser bugs around comma/range CPU-list formats or assumptions about sibling count can cause incorrect topology graphs.
- **Study notes:** Cross-check that each listed CPU reports the same `physical_package_id` to ensure fixture consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu80/topology/physical_package_id`
- **Purpose:** Provides socket/package identifier for CPU `80`.
- **Important symbol/config:** `16` (package ID).
- **Dependencies:** Must be coherent with `core_siblings_list` and other CPUs’ package IDs in this fixture.
- **Integration role:** Supports libvirt tests that map logical CPUs to sockets/packages.
- **Risks:** If package IDs are sparse/non-zero-based, code assuming dense numbering may break.
- **Study notes:** Confirm whether package `16` is intentionally sparse to exercise robust ID handling.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu80/topology/thread_siblings_list`
- **Purpose:** Encodes SMT/thread siblings for CPU `80`.
- **Important symbol/config:** `80` only (singleton thread sibling set).
- **Dependencies:** Interpreted with `core_id`; singleton typically indicates no visible SMT peer for this logical CPU in the fixture.
- **Integration role:** Validates libvirt handling of CPUs with no hyperthread sibling.
- **Risks:** Logic that assumes at least 2-thread SMT pairs may misclassify topology or overestimate thread count.
- **Study notes:** Compare with other CPUs in `linux-subcores3` to see whether singleton threading is global or selective in this test data.

