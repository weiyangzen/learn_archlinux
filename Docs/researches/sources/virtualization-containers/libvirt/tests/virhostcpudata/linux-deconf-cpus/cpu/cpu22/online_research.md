# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu22/online

Source group: `group-031061-aa23eb174224`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu22/online`

- **Purpose**: This fixture encodes the `online` state for `cpu22` in a mocked Linux CPU topology used by libvirt host CPU data tests.
- **Observed value**: `0` (CPU is offline/disabled in the fixture model).
- **Important symbols/configuration**:
  - File name `online` mirrors Linux sysfs (`/sys/devices/system/cpu/cpu*/online`).
  - Scalar content `0` is the key configuration input.
- **Dependencies**:
  - Consumed by libvirt test code that parses sysfs-like fixture trees under `virhostcpudata`.
  - Behavior depends on neighboring per-CPU fixture files (`topology`, `cpufreq`, etc.) to form a complete host CPU view.
- **Integration role**:
  - Contributes to deconfigured-CPU scenarios (`linux-deconf-cpus`) so scheduler/capability logic can be validated when some CPUs are not online.
- **Risks**:
  - If test logic assumes contiguous online CPUs, this `0` can expose bugs or cause brittle expectations.
  - A single-character fixture is easy to accidentally normalize/trim incorrectly in parsers.
- **Study notes**:
  - Verify whether parser treats only exact `"0"`/`"1"` as valid and how it handles newline.
  - Cross-check expected CPU count/masks in related expected-output fixtures for consistency with `cpu22` offline state.

