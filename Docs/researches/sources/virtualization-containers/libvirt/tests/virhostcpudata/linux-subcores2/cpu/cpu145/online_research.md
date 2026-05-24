# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu145/online

Source group: `group-031490-c04e7f903040`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu145/online`

- **Purpose**
  - Sysfs-fixture leaf used by libvirt host-CPU tests for the `linux-subcores2` scenario (PPC64 subcores case with some cores offline).
  - Encodes CPU145 online state as `0` (offline).

- **Important symbols/configuration**
  - File content is the single scalar value `0`.
  - Path semantics mirror Linux sysfs: `.../cpu/cpu145/online`.
  - Consumed indirectly via test prefixing (`virFileWrapperAddPrefix`) when tests read host CPU topology/state from `SYSFS_SYSTEM_PATH`.

- **Dependencies**
  - Test harness in `tests/virhostcputest.c` registers `subcores2` and remaps sysfs reads to this fixture tree.
  - Runtime readers in `src/util/virhostcpu.c` (notably online/bitmap and subcore logic) depend on valid per-CPU `online` files.

- **Integration role**
  - Contributes one bit to the effective online CPU map used in:
    - host CPU map comparisons (`virHostCPUGetMap`/bitmap checks),
    - subcore detection/validation logic for PPC64,
    - capability construction paths that query per-CPU online state.

- **Risks**
  - Changing `0` to `1` alters expected topology behavior and can invalidate the intended “some cores offline” subcores2 test semantics.
  - Missing/truncated/non-numeric content would cause parser/read failures and could cascade into unrelated test failures for this dataset.

- **Study notes**
  - This is data-only, no executable logic; correctness is entirely in fixture fidelity.
  - Best interpreted alongside sibling `cpu*/online` files and selected `topology/*` files in the same `linux-subcores2` tree to understand the full expected bitmap/topology shape.

