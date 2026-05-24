# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu40/online

Source group: `group-031082-0c24bb405dd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu40/online`

- **Purpose**
  - Test-fixture leaf for mocked Linux sysfs CPU state.
  - Content `1` means logical CPU 40 is online in this dataset.

- **Important symbols / configuration**
  - Per-CPU sysfs key shape: `.../cpu/cpu<N>/online`.
  - Parsed by `virHostCPUGetOnline()` in [`virhostcpu.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c:914), which reads `%s/cpu/cpu%u/online`.
  - Fixture is activated via `virFileWrapperAddPrefix(SYSFS_SYSTEM_PATH, ...)` in [`virhostcputest.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:163) and exercised in the `deconf-cpus` test entry ([`virhostcputest.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:297)).

- **Dependencies**
  - Relies on sibling fixture files under `cpu/cpu40/` (`topology/*`) and on dataset-level `cpu/online` bitmap used by map-validation tests.
  - Consumed through libvirt file-reading helpers (`virFileReadValueUint`, `virFileReadValueBitmap`).

- **Integration role**
  - Contributes one CPU’s state to repository-wide host-CPU discovery/capabilities tests using the `linux-deconf-cpus` synthetic topology.
  - Helps validate behavior against sparse/deconfigured CPU layouts (nearby contrast: `cpu39/online` is `0`).

- **Risks**
  - If per-CPU `online` values diverge from aggregate `cpu/online`, tests may pass/fail for the wrong reason depending on code path.
  - Because missing `online` file is treated as online in code, this explicit `1` is important to avoid ambiguity in this fixture.

- **Study notes**
  - This file alone is intentionally minimal; meaning comes from directory position plus sysfs naming convention.
  - When analyzing failures, cross-check consistency among:
    - per-CPU `cpu*/online`,
    - top-level `cpu/online`,
    - topology fields (`core_id`, siblings) for the same CPU.

