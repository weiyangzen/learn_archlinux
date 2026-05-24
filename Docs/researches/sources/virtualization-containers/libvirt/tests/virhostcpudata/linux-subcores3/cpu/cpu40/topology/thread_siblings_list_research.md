# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu40/topology/thread_siblings_list

Source group: `group-031723-f00bc5734532`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu40/topology/core_id`

- **Purpose:** Test fixture value mirroring Linux sysfs topology for logical CPU `40`, specifically its `core_id`.
- **Important symbol/config:** `160` indicates the OS-reported core identifier for this logical CPU in this captured dataset.
- **Dependencies:** Interpreted together with `physical_package_id`, `thread_siblings_list`, and `core_siblings_list` under the same `cpu40/topology` tree.
- **Integration role:** Used by libvirt host CPU topology parsing tests (`virhostcpudata`) to validate grouping and core/package mapping behavior.
- **Risks:** If this numeric ID drifts out of sync with sibling/package fixtures, tests may fail in ways that look like parser regressions but are fixture inconsistency.
- **Study notes:** `core_id` is not guaranteed globally unique across sockets; uniqueness expectations must be combined with package context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu40/topology/core_siblings_list`

- **Purpose:** Encodes CPUs considered in the same core-sibling mask domain as CPU `40` for this test capture.
- **Important symbol/config:** `40,48,56,68,72` is a comma-separated CPU list fixture.
- **Dependencies:** Must align with the broader `cpu*/topology` files in `linux-subcores3` and with `physical_package_id=1`.
- **Integration role:** Exercises libvirt logic that reads sibling masks/lists and builds higher-level topology relationships.
- **Risks:** Non-contiguous and sparse sibling IDs can expose parser assumptions; malformed parsing of comma/range formats is a common failure area.
- **Study notes:** Compare with neighboring CPU fixture directories to verify this list is internally consistent for the same package/subcore model.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu40/topology/physical_package_id`

- **Purpose:** Fixture for socket/package association of logical CPU `40`.
- **Important symbol/config:** `1` indicates CPU `40` belongs to physical package/socket `1`.
- **Dependencies:** Should be coherent with `core_id` and sibling lists for all CPUs that share package `1`.
- **Integration role:** Supports libvirt validation of NUMA/socket-aware topology construction from Linux host data.
- **Risks:** Package ID mismatch versus sibling fixtures can create false negatives in topology tests.
- **Study notes:** Package IDs are platform-dependent labels; test consumers should treat them as relational markers, not ordered semantics.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu40/topology/thread_siblings_list`

- **Purpose:** Fixture for SMT thread siblings of logical CPU `40`.
- **Important symbol/config:** `40` only, implying no additional hyperthread sibling is present/exposed for this CPU in the dataset.
- **Dependencies:** Should be compatible with `core_id=160` and broader topology fixtures in `linux-subcores3`.
- **Integration role:** Validates libvirt behavior when a CPU appears single-threaded at the thread-sibling level while still participating in larger core/package sibling groups.
- **Risks:** Easy to misinterpret as data loss; but it may be intentional for subcore/SMT-disabled scenarios. Parser logic must handle singleton sibling lists correctly.
- **Study notes:** Useful edge case for distinguishing `thread_siblings_list` (SMT-level) from `core_siblings_list` (wider core/package domain).

