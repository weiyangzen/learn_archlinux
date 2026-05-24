# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/present

Source group: `group-031814-ee7b1306c878`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/online)

- **Purpose**
  - Sysfs-style CPU mask fixture for `online` CPUs in a libvirt host CPU data test case (`linux-test3`).
  - Encodes that CPUs `0-47` are currently online.

- **Important symbols/configuration**
  - Single cpulist string: `0-47` (kernel cpulist format, contiguous range).
  - Implies 48 logical CPUs online for this fixture.

- **Dependencies**
  - Consumed by libvirt test code that parses Linux CPU topology/state from mock `sysfs` trees (cpulist parser logic).
  - Semantically paired with sibling fixture files under the same test dataset (`present`, possible `possible`, topology nodes, etc.).

- **Integration role**
  - Acts as an input datum for validating host CPU discovery/normalization behavior.
  - Together with `present`, this specific fixture models “all present CPUs are online”.

- **Risks / edge considerations**
  - Minimal coverage: only contiguous, fully-online scenario; does not exercise sparse masks or offline CPUs.
  - Parser regressions around commas, gaps, invalid tokens, or large IDs would not be caught by this file alone.

- **Study notes**
  - In Linux sysfs, `online` reflects currently enabled CPUs, not just physically present ones.
  - Good baseline fixture for “no hotplug/offline variance” expectations in tests.

## FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/present](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/present)

- **Purpose**
  - Sysfs-style CPU mask fixture for `present` CPUs in the same libvirt test dataset.
  - Declares physically/logically present CPUs as `0-47`.

- **Important symbols/configuration**
  - Single cpulist string: `0-47`.
  - Indicates 48 CPUs are present in this mocked host environment.

- **Dependencies**
  - Used by libvirt’s Linux host CPU data ingestion tests when emulating `/sys/devices/system/cpu/present`.
  - Interpreted alongside `online` to derive availability assumptions.

- **Integration role**
  - Provides the “hardware-present set” side of CPU state modeling for `linux-test3`.
  - Matching value with `online` supports expected behavior where no present CPU is offline.

- **Risks / edge considerations**
  - Does not model divergence between present vs online (e.g., maintenance/offline CPUs).
  - Limited stress for cpulist parsing complexity due to simple contiguous range.

- **Study notes**
  - In Linux semantics, `present` can differ from `online`; equality here is deliberate for a stable baseline case.
  - Useful reference point before examining other fixtures that introduce CPU hotplug or partial online states.

