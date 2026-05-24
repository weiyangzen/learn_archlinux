# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu80/online

Source group: `group-031585-80bc28d94bff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu80/online`

- **Purpose**
  - Stores the mocked Linux sysfs per-CPU online state for logical CPU 80 in a libvirt host CPU data test fixture (`virhostcpudata/linux-subcores2`).
  - Value is `0`, meaning this CPU is present in topology data but offline in this snapshot.

- **Important symbols/configuration**
  - File content: `0` (offline flag).
  - Interacts conceptually with:
    - Global CPU online list: `cpu/online` contains `0,8,16,24,32,48,96,136` (CPU 80 is absent there, consistent with offline state).
    - `cpu80/topology/*`:
      - `physical_package_id=16`
      - `core_id=2088`
      - `core_siblings_list=80,88,96,104,112`
      - `thread_siblings_list=80`

- **Dependencies**
  - Depends on Linux sysfs semantics (`/sys/devices/system/cpu/cpuN/online`: `0|1`).
  - Used by libvirt test code that parses fixture trees under `tests/virhostcpudata` to emulate host CPU discovery and topology handling.

- **Integration role**
  - Provides a negative/edge datapoint in the `linux-subcores2` scenario: CPUs can have valid topology metadata while being offline.
  - Helps validate that host capability/topology logic correctly filters or accounts for offline CPUs instead of assuming all enumerated `cpuN` entries are active.

- **Risks**
  - If parser/test logic ignores per-CPU `online` values, it may overcount CPUs or build incorrect pinning/topology maps.
  - Inconsistent edits between `cpu/online` aggregate file and per-CPU `online` flags could make fixtures internally contradictory and reduce test reliability.

- **Study notes**
  - Treat this as static fixture data, not executable logic.
  - When analyzing failures, cross-check three layers together: per-CPU `online`, aggregate `cpu/online`, and `topology/*` sibling/package metadata.

