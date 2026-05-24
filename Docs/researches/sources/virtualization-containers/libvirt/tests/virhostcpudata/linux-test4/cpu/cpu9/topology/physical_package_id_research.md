# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu9/topology/physical_package_id

Source group: `group-031950-a9d86d87b568`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu9/topology/core_id`

- **Purpose**: Test-fixture snapshot of Linux sysfs CPU topology for logical CPU `cpu9`; records that this CPU’s `core_id` is `2`.
- **Important symbols/configuration**:  
  - Value: `2`  
  - Symbol meaning (Linux topology): core index within a package/socket context.
- **Dependencies**: Interpreted alongside sibling topology files (especially `physical_package_id`, and typically thread-sibling/core-sibling data in the same fixture tree).
- **Integration role**: Used by libvirt host CPU data tests (`virhostcpudata`) to validate parsing and topology modeling from sysfs-like inputs.
- **Risks**:  
  - Misreading `core_id` as globally unique across all sockets can produce incorrect topology assertions.  
  - Single-value fixture files are fragile if test logic assumes richer context not present in this fragment.
- **Study notes**: Treat `core_id=2` as a local topology attribute; combine with package/socket ID to identify placement.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu9/topology/physical_package_id`

- **Purpose**: Companion topology fixture for logical CPU `cpu9`; records package/socket membership as `1`.
- **Important symbols/configuration**:  
  - Value: `1`  
  - Symbol meaning (Linux topology): physical CPU package (socket) identifier.
- **Dependencies**: Must be correlated with `core_id` (and usually SMT/thread metadata) to reconstruct full CPU hierarchy for this logical CPU.
- **Integration role**: Enables libvirt tests to check correct grouping of CPUs by socket/package when consuming host topology data.
- **Risks**:  
  - Assuming contiguous/zero-based package IDs in all environments can break portability of parser/tests.  
  - If fixture values drift from expected multi-file topology relationships, tests may pass/fail for the wrong reason.
- **Study notes**: With `core_id=2` and `physical_package_id=1`, `cpu9` belongs to socket 1, core 2 (within that socket’s numbering scheme).

