# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/kernel_max

Source group: `group-031246-1394b3774491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/kernel_max`

- **Purpose**: Sysfs fixture value for maximum CPU index visible to the kernel (`2047`), used to test host CPU discovery against large possible index space.
- **Important symbols/config**: Single integer, interpreted as CPU IDs potentially spanning `0..2047` (index-based, not count-based).
- **Dependencies**: Consumed with sibling CPU sysfs fixtures, especially `cpu/present` and `cpu/online`.
- **Integration role**: Acts as an upper bound input; this dataset verifies libvirt does not treat `kernel_max` alone as “actual CPUs present.”
- **Risks**: Off-by-one or over-allocation bugs (`kernel_max + 1` CPUs) if parser ignores `present`.
- **Study notes**: Compare parser behavior when `kernel_max` is much larger than `present` (as here) to ensure correct reconciliation logic.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/online`

- **Purpose**: Declares currently online logical CPUs as a sparse list: `0,8,16,...,152` (20 CPUs total).
- **Important symbols/config**: Linux cpulist syntax (comma-separated IDs). Pattern is fixed stride of 8.
- **Dependencies**: Must be interpreted with `cpu/present` and per-CPU topology files in the same fixture tree.
- **Integration role**: Encodes a subcore/SMT-constrained runtime state (sparse online set) used by host topology detection tests.
- **Risks**: Parsers that assume contiguous ranges or small gaps can miscount online CPUs; sparse-list parsing bugs are likely failure points.
- **Study notes**: This online set matches processor IDs in companion `linux-ppc64-subcores1.cpuinfo`, so cross-source consistency is intentional.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/present`

- **Purpose**: Declares physically/enumerably present CPUs as `0-159` (160 logical CPUs present).
- **Important symbols/config**: Linux cpulist range syntax; contiguous present domain.
- **Dependencies**: Reconciled with `kernel_max` (larger possible index space) and `online` (active subset).
- **Integration role**: Defines the authoritative present CPU population for this fixture; helps validate separation of “present” vs “online.”
- **Risks**: Confusing `present` with `online` can distort topology/accounting; ignoring `present` can inflate to `kernel_max`.
- **Study notes**: In this fixture, `present` is dense while `online` is sparse, making it a good edge case for state-merging logic in host CPU probes.

