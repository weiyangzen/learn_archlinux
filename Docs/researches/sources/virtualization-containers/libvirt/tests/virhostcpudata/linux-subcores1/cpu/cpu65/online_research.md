# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu65/online

Source group: `group-031384-364c15960249`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu65/online`

- **Purpose**
  - Encodes Linux sysfs CPU online state for logical CPU `65` in the `linux-subcores1` host-CPU fixture set.
  - Value `0` means this CPU is offline in the mocked topology.

- **Important symbols/configuration**
  - File path mirrors kernel sysfs shape: `.../cpu/cpu65/online`.
  - Content is a single scalar flag: `0` (offline), where complementary files use `1` (online).

- **Dependencies**
  - Consumed indirectly through libvirt test file-wrapper redirection (`virFileWrapperAddPrefix(SYSFS_SYSTEM_PATH, ...)`) in `tests/virhostcputest.c`.
  - Read by code paths that parse sysfs CPU state, notably `virHostCPUGetMap()` validation against `%s/cpu/online` and per-CPU state handling in host CPU discovery tests.

- **Integration role**
  - Part of the `linux-subcores1` PPC64 dataset used by `virhostcputest` (`{"subcores1", VIR_ARCH_PPC64}`).
  - Contributes one bit in the expected online/offline CPU bitmap; helps verify behavior with subcore-aware POWER threading assumptions (mocked in `virhostcpumock.c` as SMT=8 for PPC64).

- **Risks**
  - Fixture consistency risk: if per-CPU `online` files and aggregate `cpu/online` bitmap diverge, tests may fail or validate the wrong behavior.
  - Minimal-context risk: by itself, `0` is ambiguous unless interpreted with neighboring CPUs/topology files and architecture-specific subcore logic.

- **Study notes**
  - Nearby CPUs in this fixture (`cpu64`, `cpu66`) confirm mixed states (`1`, `0`), indicating intentional sparsity/offline regions rather than all-or-nothing disablement.
  - Treat this file as data, not logic: correctness is in cross-file coherence within `linux-subcores1` plus expected outputs (`linux-ppc64-subcores1.expected`).

