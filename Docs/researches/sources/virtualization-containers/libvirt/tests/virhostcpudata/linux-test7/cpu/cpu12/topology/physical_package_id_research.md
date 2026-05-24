# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu12/topology/physical_package_id

Source group: `group-031987-e065dd583390`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu12/topology/core_id`

- **Purpose**: Test fixture value for CPU topology in libvirt host CPU data tests; declares `cpu12`’s core index within its package.
- **Important symbols/configuration**: Literal value `0` (single-line file). In Linux sysfs-style topology data, this represents the core ID as seen by test parsing logic.
- **Dependencies**: Read together with sibling topology files (for the same CPU directory), especially `physical_package_id`, to reconstruct socket/core relationships.
- **Integration role**: Part of the `linux-test7` synthetic/recorded host dataset used by libvirt tests validating CPU topology detection and normalization behavior.
- **Risks**:  
  - Fixture drift if parser expectations change (format, whitespace handling).  
  - Misleading test outcomes if this value becomes inconsistent with other CPUs in the same dataset.
- **Study notes**: Interpret only in context of all `cpu*/topology/*` entries; alone, `core_id=0` is not meaningful without sibling CPU mappings.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu12/topology/physical_package_id`

- **Purpose**: Test fixture value indicating which physical CPU package/socket `cpu12` belongs to.
- **Important symbols/configuration**: Literal value `1` (single-line file), representing package/socket ID in the test snapshot.
- **Dependencies**: Coupled with `core_id`, and likely with thread-sibling data in adjacent files, to validate multi-socket topology interpretation.
- **Integration role**: Helps libvirt tests verify correct grouping of logical CPUs by package for host capability and topology reporting.
- **Risks**:  
  - Inconsistency with other CPU entries can silently encode impossible topology and skew test semantics.  
  - Off-by-one assumptions in consumers (if code assumes package IDs are contiguous/zero-based) can cause subtle regressions.
- **Study notes**: `physical_package_id=1` implies at least a second package exists in this fixture set; confirm by scanning other `cpu*/topology/physical_package_id` files in `linux-test7`.

