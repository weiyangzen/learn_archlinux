# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu129/online

Source group: `group-031471-3d3f7f8dcb9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu129/online`

- **Purpose**
  - Test fixture value for a specific logical CPU (`cpu129`) in libvirt host CPU data tests.
  - Mimics Linux sysfs `cpu*/online` semantics for subcore/topology-related test scenarios.

- **Important symbols/configuration**
  - File content is `0` (newline-terminated), which conventionally means **CPU is offline**.
  - No additional keys or structure; the entire signal is this single scalar value.

- **Dependencies**
  - Consumed by libvirt test code that parses synthetic host CPU data trees under `tests/virhostcpudata/...`.
  - Implicitly depends on Linux-style interpretation of `online` values (`0`/`1`).

- **Integration role**
  - Contributes one CPU-state datapoint within the `linux-subcores2` fixture set.
  - Likely used to verify behavior when some high-index CPUs are present but not online.

- **Risks**
  - If parser logic assumes all listed CPUs are online, this fixture should expose that bug.
  - Fragility if tests accidentally normalize/ignore offline CPUs, reducing topology accuracy checks.

- **Study notes**
  - Compare with sibling `cpu/*/online` files in the same fixture to understand intended mixed online/offline pattern.
  - Cross-check how libvirt test expectations treat offline CPUs in topology and capacity calculations.

