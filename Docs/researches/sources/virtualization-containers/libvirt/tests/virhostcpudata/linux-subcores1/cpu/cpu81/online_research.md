# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu81/online

Source group: `group-031405-1717851cd177`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu81/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu81/online)

- **Purpose**
  - Fixture for mocked Linux sysfs CPU state; this file represents logical CPU 81’s online status in the `linux-subcores1` host-CPU test dataset.
  - Content is `0`, so CPU 81 is explicitly offline in this scenario.

- **Important symbols/configuration**
  - Only datum: `0` (offline flag).
  - Paired context in same dataset: aggregate bitmap file [cpu/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/online) does not include CPU 81, consistent with this per-CPU flag.
  - Neighbor contrast: [cpu80/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu80/online) is `1`.

- **Dependencies**
  - Read path pattern is implemented by `virHostCPUGetOnline()` in [virhostcpu.c:918](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c:918).
  - Dataset is activated by sysfs path prefixing in tests (`virFileWrapperAddPrefix`) in [virhostcputest.c:170](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:170).

- **Integration role**
  - Part of the `subcores1` PPC64 topology fixture set included in host CPU tests in [virhostcputest.c:299](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c:299).
  - Supports validation of offline-thread/subcore handling during topology parsing (`virHostCPUParseNode`) in [virhostcpu.c:400](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c:400).

- **Risks**
  - Consistency risk if per-CPU `cpu81/online` and aggregate `cpu/online` diverge.
  - Semantic risk: if this file is missing, code treats CPU as online (`ret == -2 -> tmp = 1`) in [virhostcpu.c:923](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c:923), which can silently change fixture meaning.
  - Format risk: non-`0/1` content would break assumptions in integer parsing path.

- **Study notes**
  - In this fixture family, CPU IDs appear to alternate online/offline for subcore modeling; CPU 81 being offline is likely intentional to exercise POWER subcore logic rather than a random hotplug case.


