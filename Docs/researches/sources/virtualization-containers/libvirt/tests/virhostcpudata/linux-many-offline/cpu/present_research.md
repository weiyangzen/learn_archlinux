# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-many-offline/cpu/present

Source group: `group-031207-1c5050dd507a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-many-offline/cpu/online`

- **Purpose**: Sysfs fixture for Linux CPU online bitmap in a libvirt host-CPU test dataset; `0-127` means CPUs 0..127 are online.
- **Important symbols/config**: Single cpulist range string (`0-127`) in kernel cpulist format expected by bitmap readers.
- **Dependencies**:
  - Parsed via `virFileReadValueBitmap(..., "%s/cpu/online", ...)` in libvirt test/runtime paths.
  - Used by `virHostCPUGetOnlineBitmap()` and therefore `virHostCPUGetMap()`.
- **Integration role**:
  - In `tests/virhostcputest.c`, `linuxTestHostCPUGetMap()` reads this file as expected bitmap and compares it with `virHostCPUGetMap()` output.
  - Validates behavior when only a subset of present CPUs is online.
- **Risks**:
  - Off-by-one or cpulist parser regressions would silently skew online CPU map.
  - Mismatch with `present` can expose assumptions that `online == present`.
- **Study notes**:
  - Key scenario: high CPU-id space with large offline tail (128..255).
  - Good fixture for testing bitmap density/sparsity handling at scale.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-many-offline/cpu/present`

- **Purpose**: Sysfs fixture for present CPU bitmap; `0-255` means CPUs 0..255 exist on host.
- **Important symbols/config**: Single cpulist range string (`0-255`) representing max CPU id + 1 = 256 CPUs.
- **Dependencies**:
  - Consumed by `virHostCPUGetPresentBitmap()` (`%s/cpu/present`).
  - Feeds `virHostCPUCountLinux()` which returns `virBitmapSize(present)`.
- **Integration role**:
  - Defines host CPU count for this fixture context (256), while `online` limits active set to 128.
  - Influences map sizing and count semantics in `virHostCPUGetMap()` (`ncpus` vs `online` count).
- **Risks**:
  - If parser/bitmap size semantics change, reported CPU count can drift from expected 256.
  - Inconsistent fixtures (`present` shorter than online range) would break assumptions in count/map logic.
- **Study notes**:
  - This file is the counterpart to `online` and is essential for testing separation of “present CPUs” from “currently online CPUs.”
  - Useful for validating hotplug/offline-aware scheduling and capability reporting paths.

