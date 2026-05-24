# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu14/topology/physical_package_id

Source group: `group-031991-b61faf0ac516`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu14/topology/core_id`

- **Purpose**
  - Fixture value for Linux CPU topology in libvirt test data: identifies the core index for logical CPU `cpu14`.

- **Important symbols/configuration**
  - Raw value: `2`
  - Semantics (Linux sysfs-style): `core_id` is the core number within a socket/package.

- **Dependencies**
  - Consumed together with sibling topology fixture files (for the same CPU), especially `physical_package_id`, and likely other topology fields (`thread_siblings`, etc.) in the same test dataset.
  - Parsed by libvirt host CPU data collection/parsing tests under `virhostcpudata`.

- **Integration role**
  - Helps reconstruct expected host topology for `linux-test7`, enabling assertions about socket/core/thread mapping behavior in test code.

- **Risks**
  - As a single scalar fixture, risk is mostly consistency drift: if other per-CPU topology files change and this does not, tests may fail or validate an unrealistic topology.
  - Misinterpretation risk if consumers assume globally unique core IDs rather than package-scoped IDs.

- **Study notes**
  - Verify how test logic combines `core_id` + `physical_package_id` to form unique core identity.
  - Check neighboring CPU fixture entries (e.g., `cpu13`, `cpu15`) for expected sibling patterns.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu14/topology/physical_package_id`

- **Purpose**
  - Fixture value indicating which physical CPU package/socket logical CPU `cpu14` belongs to.

- **Important symbols/configuration**
  - Raw value: `1`
  - Semantics: package/socket identifier for this logical CPU.

- **Dependencies**
  - Interpreted jointly with `core_id` and other topology files for `cpu14`.
  - Used by the same libvirt host CPU topology test pipeline that reads linux-test7 fixture trees.

- **Integration role**
  - Enables tests to validate multi-socket topology parsing and placement logic (e.g., CPU-to-socket mapping) for this dataset.

- **Risks**
  - Fixture coherence risk if package IDs across CPUs in `linux-test7` are inconsistent with intended topology model.
  - Potential ambiguity if tests rely on stable numbering conventions across platforms where kernel-exported IDs may differ.

- **Study notes**
  - Cross-check all `physical_package_id` values in `linux-test7` to confirm intended socket count and CPU distribution.
  - Review expected outputs in corresponding test assertions to see whether package IDs are normalized or used as-is.

