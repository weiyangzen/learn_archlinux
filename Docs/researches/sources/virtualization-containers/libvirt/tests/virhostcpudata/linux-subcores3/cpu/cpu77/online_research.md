# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu77/online

Source group: `group-031767-36fa90c84a00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu77/online`

- **Purpose**
  - Test fixture for mocked Linux sysfs CPU hotplug state in libvirt host-CPU tests.
  - Encodes that logical CPU `77` is **offline** (`0`) in the `linux-subcores3` scenario.

- **Important symbols / configuration**
  - File content is a single value: `0` (newline-terminated).
  - Path pattern matches Linux sysfs convention consumed by libvirt code: `.../cpu/cpu%u/online`.
  - Scenario linkage: `linux-subcores3` is registered in `virhostcputest.c` as “subcores, invalid configuration”.

- **Dependencies**
  - Read path in production logic: `virHostCPUGetOnline()` in `src/util/virhostcpu.c` (`virFileReadValueUint("%s/cpu/cpu%u/online", ...)`).
  - Test harness maps `/sys/devices/system` to fixture tree via `virFileWrapperAddPrefix()` in `tests/virhostcputest.c`.
  - Companion data dependency: top-level `linux-subcores3/cpu/online` bitmap and sibling per-CPU `online` files must be coherent for stable expectations.

- **Integration role**
  - Participates in repository-wide `virhostcpudata` directory sweep for `virHostCPUGetMap()` tests (`linuxTestHostCPUGetMap`).
  - Contributes one bit in the effective online CPU map; CPU 77 being offline is part of the intentionally irregular/invalid subcore layout used to exercise fallback/robustness behavior.

- **Risks**
  - Inconsistency risk: if this per-CPU flag diverges from `cpu/online` bitmap semantics, tests may fail in ways that look like parser bugs.
  - Format fragility: non-numeric content or missing newline could break strict integer parsing paths.
  - Scenario drift: changing isolated files in `linux-subcores3` can invalidate the intended “invalid configuration” shape.

- **Study notes**
  - Treat this file as atomic fixture data, not standalone logic.
  - When debugging subcore-related failures, inspect both:
    - per-CPU `cpu*/online` values (this file class), and
    - aggregate `cpu/online` bitmap in the same fixture dataset.


