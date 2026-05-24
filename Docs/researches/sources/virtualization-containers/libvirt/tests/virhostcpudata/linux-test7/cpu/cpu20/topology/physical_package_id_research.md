# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu20/topology/physical_package_id

Source group: `group-032005-66a1ffad241b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu20/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology, indicating the core identifier for logical CPU `cpu20`.
- **Important symbols/configuration**: Raw scalar content is `2` (with trailing newline). This is typically consumed as an integer core index.
- **Dependencies**: Read by libvirt test code that parses sysfs-like host CPU topology data under `.../cpu/<cpun>/topology/*`.
- **Integration role**: Contributes to reconstruction of host topology (logical CPU -> core mapping), which is used by virhostcpudata validation and expected topology behavior in tests.
- **Risks**:  
  - Inconsistency with sibling fixture files (e.g., `thread_siblings*`, `core_siblings*`, or other `cpu*/core_id`) can produce misleading failures.  
  - Format sensitivity: non-numeric content or missing newline handling in parser edge cases.
- **Study notes**: Treat `core_id` as a per-package core label, not globally unique unless combined with package/socket context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu20/topology/physical_package_id`

- **Purpose**: Test fixture value for socket/package placement of logical CPU `cpu20`.
- **Important symbols/configuration**: Raw scalar content is `1` (with trailing newline), representing package/socket ID.
- **Dependencies**: Parsed alongside other topology files for the same CPU entry to model multi-socket layout.
- **Integration role**: Provides the package dimension for topology assembly; together with `core_id` (`2`), this places `cpu20` on **package 1, core 2**.
- **Risks**:  
  - Cross-file mismatch with package-level sibling masks can invalidate intended topology scenario.  
  - Assumptions about numbering (0-based IDs) must stay aligned with fixture set.
- **Study notes**: Best interpreted jointly with all `cpu20/topology/*` and peer CPU directories to verify intended socket/core/thread distribution in `linux-test7`.

