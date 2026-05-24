# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/node/possible

Source group: `group-031150-91ef7f983d7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/node/online`

- **Purpose**
  - Sysfs fixture for `/sys/devices/system/node/online` in the `linux-deconf-cpus` host-CPU test dataset.
  - Encodes currently online NUMA nodes as `0-1,16-17`.

- **Important symbols/configuration**
  - Value format is Linux cpulist/nodelist bitmap syntax parsed by `virFileReadValueBitmap(...)`.
  - Effective online nodes: `0,1,16,17`; max online node index is `17`.

- **Dependencies**
  - Read by NUMA mock functions in `tests/virnumamock.c`:
    - `virNumaGetMaxNode()` computes last set bit from this bitmap.
    - `virNumaNodeIsAvailable(node)` checks membership in this bitmap.
  - Indirectly influences code paths in NUMA/capabilities/memory discovery that rely on these mockable APIs.

- **Integration role**
  - Part of `virhostcpudata/linux-deconf-cpus` sysfs prefix mounted by tests via `virFileWrapperAddPrefix(...)` in `tests/virhostcputest.c`.
  - Models a sparse/deconfigured topology where node IDs are discontinuous, exercising non-contiguous NUMA handling.

- **Risks**
  - If edited inconsistently with sibling fixture content (node directories, CPU topology/cpulists), tests may fail in non-obvious ways.
  - Discontinuous IDs can expose off-by-one or “assume dense nodes” bugs; that is intentional here, but fragile if “normalized”.

- **Study notes**
  - This is the **active** node availability source in the mock layer (not `node/possible`).
  - Useful fixture for validating behavior when high-numbered NUMA nodes exist despite low online-node count.

---

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/node/possible`

- **Purpose**
  - Sysfs fixture for `/sys/devices/system/node/possible`.
  - Declares kernel-possible NUMA node ID range `0-255`.

- **Important symbols/configuration**
  - Bitmap string indicates a broad possible namespace, much larger than currently online nodes.
  - Contrasts with `node/online` (`0-1,16-17`) to represent “possible != active”.

- **Dependencies**
  - In this test slice, no direct reader was found in `virnumamock.c` (mock availability logic uses `node/online`).
  - Still a dependency as fixture completeness: mirrors real sysfs shape and may be consumed by other code/tests now or later.

- **Integration role**
  - Provides realism for the mocked `/sys/devices/system/node` tree used by host CPU/NUMA-related tests.
  - Supports scenarios where software must tolerate large possible ranges with sparse active nodes.

- **Risks**
  - Easy to misinterpret as active-node source; using it incorrectly would overestimate available NUMA nodes.
  - If removed, some tests may still pass today but future NUMA readers expecting full sysfs layout could regress.

- **Study notes**
  - Treat as **capacity envelope metadata**, not availability.
  - Its main value here is semantic contrast against `node/online`, reinforcing sparse/deconfigured topology modeling.

