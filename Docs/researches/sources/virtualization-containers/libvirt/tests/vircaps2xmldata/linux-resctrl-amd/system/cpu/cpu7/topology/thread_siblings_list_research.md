# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/thread_siblings_list

Source group: `group-030485-e8d3ecfa3462`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/cluster_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/cluster_cpus)
- **Purpose:** Hex cpumask for CPUs in `cpu7`’s cluster scope in this libvirt test fixture.
- **Important symbol/config:** `00000080,00000080` (comma-separated multi-word mask format from sysfs).
- **Dependencies/integration:** Must align with `cluster_cpus_list`, `core_cpus`, and `thread_siblings` for consistent topology parsing.
- **Risks/study notes:** Easy to misread bit ordering/word boundaries; verify mask/list round-trip behavior in test code.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/cluster_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/cluster_cpus_list)
- **Purpose:** Human-readable CPU list equivalent of `cluster_cpus`.
- **Important symbol/config:** `7,39` (two logical CPUs grouped at cluster level).
- **Dependencies/integration:** Should decode from `cluster_cpus` exactly; consumed by topology readers preferring list form.
- **Risks/study notes:** Divergence from mask file would indicate fixture inconsistency or parser bug.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/cluster_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/cluster_id)
- **Purpose:** Cluster identifier for `cpu7`.
- **Important symbol/config:** `65535` (sentinel-like max `u16` value, often meaning “no cluster id”).
- **Dependencies/integration:** Interpreted with `cluster_cpus*`; influences whether cluster topology is considered meaningful.
- **Risks/study notes:** Sentinel handling is a common edge case in capability conversion logic.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_cpus)
- **Purpose:** Hex cpumask for CPUs sharing core with `cpu7`.
- **Important symbol/config:** `00000080,00000080`.
- **Dependencies/integration:** Must match `core_cpus_list` and `thread_siblings*` in SMT-aware topology handling.
- **Risks/study notes:** If this differs from thread siblings in fixture, parser assumptions may break.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_cpus_list)
- **Purpose:** List-form CPUs belonging to the same core as `cpu7`.
- **Important symbol/config:** `7,39`.
- **Dependencies/integration:** Cross-check target for mask decoding from `core_cpus`.
- **Risks/study notes:** Useful for verifying parser preference when both mask and list sources exist.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_id)
- **Purpose:** Numeric core index of `cpu7`.
- **Important symbol/config:** `19`.
- **Dependencies/integration:** Should correlate with sibling placement (`7,39`) under package/die layout.
- **Risks/study notes:** Core numbering is platform-specific; tests should not assume contiguous global ordering semantics beyond fixture.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_siblings)
- **Purpose:** Cpumask of CPUs sharing higher-level core sibling domain (typically package-wide on this fixture).
- **Important symbol/config:** `0000ffff,0000ffff`.
- **Dependencies/integration:** Must align with `core_siblings_list` and `package_cpus*`.
- **Risks/study notes:** Naming can be confused with `thread_siblings`; parser must map correct semantic level.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/core_siblings_list)
- **Purpose:** List-form representation of `core_siblings`.
- **Important symbol/config:** `0-15,32-47`.
- **Dependencies/integration:** Consistency anchor for package-level grouping in topology conversion.
- **Risks/study notes:** Non-contiguous ranges indicate skipped CPU IDs (e.g., absent 16-31), a good parser robustness case.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/die_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/die_cpus)
- **Purpose:** Cpumask for CPUs in same die as `cpu7`.
- **Important symbol/config:** `000000f0,000000f0`.
- **Dependencies/integration:** Must match `die_cpus_list` and be subset of `package_cpus`.
- **Risks/study notes:** Die-level boundaries are important for NUMA/cache/resource-domain modeling.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/die_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/die_cpus_list)
- **Purpose:** List-form CPUs on `cpu7`’s die.
- **Important symbol/config:** `4-7,36-39`.
- **Dependencies/integration:** Should decode from `die_cpus`; used to validate die parsing branch in tests.
- **Risks/study notes:** Range symmetry across low/high ID bands suggests mirrored SMT mapping.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/die_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/die_id)
- **Purpose:** Die identifier containing `cpu7`.
- **Important symbol/config:** `2`.
- **Dependencies/integration:** Combined with `physical_package_id` and `die_cpus*` to build socket/die hierarchy.
- **Risks/study notes:** Die IDs may be sparse/non-zero-based across systems; fixture checks parser neutrality.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/package_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/package_cpus)
- **Purpose:** Cpumask for CPUs in same physical package as `cpu7`.
- **Important symbol/config:** `0000ffff,0000ffff`.
- **Dependencies/integration:** Must match `package_cpus_list` and generally envelope `die_cpus`.
- **Risks/study notes:** Confirms package scope includes both lower and higher CPU index blocks.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/package_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/package_cpus_list)
- **Purpose:** Readable list equivalent of `package_cpus`.
- **Important symbol/config:** `0-15,32-47`.
- **Dependencies/integration:** Cross-validates package cpumask parsing.
- **Risks/study notes:** Critical for tests that compare generated XML CPU maps against fixture expectations.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/physical_package_id)
- **Purpose:** Socket/package ID for `cpu7`.
- **Important symbol/config:** `0`.
- **Dependencies/integration:** Pairs with `package_cpus*` and `die_id` to form physical topology tree.
- **Risks/study notes:** Multi-socket logic should not hardcode package count from this single-cpu sample.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/ppin](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/ppin)
- **Purpose:** Processor serial-like identifier exposed by kernel topology interface.
- **Important symbol/config:** `0x2b63d75919c4014`.
- **Dependencies/integration:** Optional metadata; may be ignored or sanitized depending on capability export path.
- **Risks/study notes:** PPIN sensitivity/availability differs by platform and kernel policy; avoid relying on presence.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/thread_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/thread_siblings)
- **Purpose:** Cpumask of SMT thread siblings for `cpu7`.
- **Important symbol/config:** `00000080,00000080`.
- **Dependencies/integration:** Must match `thread_siblings_list`; often expected to align with `core_cpus*`.
- **Risks/study notes:** Key input for vCPU pinning/topology exposure correctness in virtualization stacks.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu7/topology/thread_siblings_list)
- **Purpose:** List-form SMT sibling set for `cpu7`.
- **Important symbol/config:** `7,39`.
- **Dependencies/integration:** Validation pair for `thread_siblings` mask decoding.
- **Risks/study notes:** Good fixture point for testing handling of sibling pairs separated by large logical ID gaps.

