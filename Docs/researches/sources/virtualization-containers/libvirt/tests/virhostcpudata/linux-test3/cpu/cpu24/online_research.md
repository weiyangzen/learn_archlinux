# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu24/online

Source group: `group-031848-b5dd69c78e51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu24/online`

- **Purpose**
  - Test-fixture leaf that emulates Linux sysfs `.../cpu/cpu24/online`.
  - Content is `1`, meaning CPU 24 is online in this mocked host snapshot.

- **Important symbols / configuration**
  - No code symbols in-file; this is pure data.
  - Effective contract is sysfs semantics: value parsed as unsigned int/boolean (`0` or `1` expected in practice).
  - Path naming is the key configuration: `cpu/cpu24/online` must match CPU index `24`.

- **Dependencies**
  - Consumed via libvirt host-CPU sysfs readers, especially:
    - `virHostCPUGetOnline()` in `src/util/virhostcpu.c` (`%s/cpu/cpu%u/online`).
    - Bitmap-level readers (`%s/cpu/online`) used by `virHostCPUGetOnlineBitmap()` and test comparator logic.
  - Test harness remaps `SYSFS_SYSTEM_PATH` to fixture dirs using `virFileWrapperAddPrefix(...)` in `tests/virhostcputest.c`.

- **Integration role**
  - Part of dataset `linux-test3`, which is included in `virhostcputest` (`{"test3", VIR_ARCH_X86_64}`).
  - Contributes per-CPU state consistency alongside:
    - global `cpu/online` (`0-47`),
    - global `cpu/present` (`0-47`),
    - per-CPU topology files under `cpu24/topology/`.

- **Risks**
  - If this value diverges from global masks (`cpu/online`/`cpu/present`), tests may model contradictory host state.
  - Non-numeric or malformed content would break numeric parsing paths.
  - Fixture drift risk: editing isolated per-CPU `online` files without coordinated updates to related fixture files.

- **Study notes**
  - In this snapshot, all discovered per-CPU `online` files under `linux-test3/cpu/cpu*/online` are `1` (no offline CPUs modeled).
  - Useful anchor when tracing failures in host CPU map/bitmap tests: first verify coherence between per-CPU `online` files and top-level CPU masks.

