# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/online

Source group: `group-031294-8a5cf6060002`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/online)

- **Purpose**: Per-CPU sysfs fixture value indicating whether logical CPU `136` is online in the `linux-subcores1` host-CPU test dataset.
- **Important symbols/configuration**: File content is `1` (with trailing newline), which maps to Linux sysfs CPU-online semantics: `1 = online`, `0 = offline`.
- **Dependencies**: Interpreted together with sibling topology fixtures under [cpu136/topology](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/topology) and global CPU state files like [cpu/online](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/online) and [cpu/present](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/present).
- **Integration role**: Contributes one atomic data point to libvirt’s host CPU discovery test replay; parser logic combines this flag with topology (`core_id`, `thread_siblings_list`, package ID) to model schedulable CPUs.
- **Risks**: Fixture consistency risk if this value diverges from aggregate lists/topology. Here it is consistent with `cpu/online` including `136`. Any accidental change to `0` could alter expected NUMA/package/core availability in tests.
- **Study notes**: In this dataset, `cpu136` is a single-thread sibling (`thread_siblings_list` is `136`) and part of package `17` with `core_siblings_list` `120,128,136,144,152`, so `online=1` is important for validating subcore-style sparse online CPU layouts.

