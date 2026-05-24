# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/kernel_max

Source group: `group-031614-cd98f0fb1a2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/kernel_max`

- **Purpose**: Fixture value mirroring Linux sysfs `cpu/kernel_max`, i.e., highest possible CPU index the kernel can represent.
- **Important symbols/config**:  
  - Value: `2047` (implies kernel CPU ID space up to CPU2047).
- **Dependencies**: Parsed alongside `present`/`online` CPU masks by libvirt host CPU data test logic.
- **Integration role**: Provides an upper bound context that is much larger than the currently present CPUs (`0-159`), so tests can validate code does not assume `kernel_max` equals active topology size.
- **Risks**:  
  - Off-by-one mistakes (`max index` vs `count`).  
  - Incorrect allocation/scaling if code sizes data structures directly from large `kernel_max`.
- **Study notes**: Verify whether parsing paths treat `kernel_max` as advisory bound only, and whether sparse CPU ID spaces are handled efficiently.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/online`

- **Purpose**: Fixture for currently online CPUs (schedulable CPUs).
- **Important symbols/config**:  
  - Value: `8,40,48,56,68,72,80,88,96,104,112,128,136,152-159`  
  - Highly sparse list with one contiguous tail range (`152-159`).
- **Dependencies**: Consumed with `present` to derive online/offline state; likely parsed by CPU range-list utilities in test target code.
- **Integration role**: Exercises nontrivial CPU mask parsing and topology handling where only a subset of present CPUs are online.
- **Risks**:  
  - Parser bugs with mixed singletons + ranges.  
  - Logic assuming online CPUs are dense or start at CPU0.  
  - Potential ordering/normalization issues.
- **Study notes**: Good candidate for checking canonicalization behavior and whether downstream code preserves exact mask semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/present`

- **Purpose**: Fixture for CPUs physically/logically present to the kernel.
- **Important symbols/config**:  
  - Value: `0-159` (160 present CPUs).
- **Dependencies**: Baseline mask compared against `online`; interpreted together with `kernel_max`.
- **Integration role**: Establishes a large present set with a much smaller online subset, supporting tests for offline CPU handling.
- **Risks**:  
  - Misinterpreting `present` as `online`.  
  - Count/index confusion when converting ranges to bitmaps.
- **Study notes**: Cross-check derived counts: present=160, online significantly smaller; this asymmetry is likely intentional for validating host CPU discovery robustness.

