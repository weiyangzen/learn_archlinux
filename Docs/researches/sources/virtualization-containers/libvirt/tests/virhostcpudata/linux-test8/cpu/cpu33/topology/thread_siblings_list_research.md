# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu33/topology/thread_siblings_list

Source group: `group-032083-b4af4dca6e6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu33/topology/core_id`
- **Purpose:** Test fixture value for Linux CPU topology attribute `core_id` for logical CPU `33`.
- **Important symbol/config:** Literal `0` (core index within a package/socket namespace).
- **Dependencies:** Mirrors Linux sysfs layout (`/sys/devices/system/cpu/cpu*/topology/core_id`); consumed by libvirt `virhostcpudata` test parsing logic.
- **Integration role:** Helps validate that libvirt correctly reads/maps per-CPU core identity in the `linux-test8` snapshot.
- **Risks:** `core_id` is only meaningful with package/socket context; alone it can be ambiguous across sockets.
- **Study notes:** Correlate with `physical_package_id` and sibling entries to confirm whether this is an SMT core pair.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu33/topology/physical_package_id`
- **Purpose:** Fixture for socket/package placement of logical CPU `33`.
- **Important symbol/config:** Literal `1` (CPU belongs to package/socket 1).
- **Dependencies:** Linux sysfs topology convention (`physical_package_id`); interpreted by libvirt host CPU topology code during tests.
- **Integration role:** Enables test assertions around multi-socket topology reconstruction.
- **Risks:** Numbering is platform/kernel dependent; fixtures can become misleading if compared to assumptions from other datasets.
- **Study notes:** Combined with `core_id=0`, this suggests “core 0 on socket 1” for CPU 33.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu33/topology/thread_siblings_list`
- **Purpose:** Fixture describing SMT/thread siblings for logical CPU `33`.
- **Important symbol/config:** `33,37` (comma list format used by Linux for sibling logical CPUs).
- **Dependencies:** Linux topology serialization format from sysfs; parser behavior in libvirt tests must handle list syntax.
- **Integration role:** Verifies sibling/thread topology parsing and hyperthread pairing logic.
- **Risks:** Format assumptions (comma/range encoding) can vary across kernels/architectures; fixture consistency requires matching reciprocal entry for CPU `37`.
- **Study notes:** This indicates CPU 33 and 37 share the same physical core/thread group, aligning with SMT expectations.

