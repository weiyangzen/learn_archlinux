# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/kernel_max

Source group: `group-031432-44e61e610177`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/kernel_max`

- **Purpose:** Test fixture value for Linux CPU sysfs `kernel_max`, representing the highest CPU index the kernel can address.
- **Important symbols/configuration:** `2047` implies kernel CPU ID space allows indices `0..2047` (capacity namespace), not necessarily physically present CPUs.
- **Dependencies:** Consumed by libvirt host CPU data parsing tests under `virhostcpudata`; semantically tied to Linux `/sys/devices/system/cpu/kernel_max`.
- **Integration role:** Helps validate logic that distinguishes kernel-supported max index from `present`/`online` sets.
- **Risks:** If parsing code incorrectly treats `kernel_max` as “actual CPU count,” test outcomes or production behavior could overestimate available CPUs.
- **Study notes:** Compare handling against `present` (`0-159`) and sparse `online` list to ensure code paths model capacity vs. availability correctly.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/online`

- **Purpose:** Fixture for CPUs currently online in this synthetic topology snapshot.
- **Important symbols/configuration:** `0,8,16,24,32,48,96,136` is a sparse, non-contiguous online mask.
- **Dependencies:** Parsed by the same CPU mask/range parsing paths used for Linux sysfs `online`.
- **Integration role:** Exercises scheduler/topology detection behavior when only selected CPUs are active, likely modeling subcore or constrained online states.
- **Risks:** Parsers that assume contiguous ranges or dense numbering may fail; affinity/placement logic may mis-handle sparse sets.
- **Study notes:** Validate that tests assert exact sparse membership, not inferred ranges; inspect whether topology code maps these IDs to sockets/cores/threads correctly.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/present`

- **Purpose:** Fixture for CPUs physically/logically present to the kernel in this test scenario.
- **Important symbols/configuration:** `0-159` indicates 160 present CPUs.
- **Dependencies:** Used alongside `online` and `kernel_max` in host CPU data collection/parsing tests.
- **Integration role:** Provides the baseline present-CPU universe from which online/offline subsets are interpreted.
- **Risks:** Confusing `present` with `online` could overstate usable CPUs; mask parsing off-by-one errors on ranges can corrupt CPU counts.
- **Study notes:** Cross-check expected relationships: `online ⊆ present`, while `kernel_max` can exceed both; this trio is useful for validating robust sysfs semantics handling.

