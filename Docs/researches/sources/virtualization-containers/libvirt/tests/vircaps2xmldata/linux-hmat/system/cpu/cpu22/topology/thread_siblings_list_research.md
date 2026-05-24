# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/topology/thread_siblings_list

Source group: `group-029984-6393b93d16f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/topology/core_id`
- **Purpose:** Test fixture value for Linux sysfs CPU topology (`core_id`) for logical CPU 22 in the `linux-hmat` vircaps2xml dataset.
- **Important symbol/config:** Literal value `0` means this CPU is mapped to core index 0 within its package/die context.
- **Dependencies:** Read together with sibling topology files (`die_id`, `physical_package_id`, `thread_siblings_list`) by libvirt test parsing logic.
- **Integration role:** Helps validate that capability-to-XML conversion preserves per-CPU topology semantics from sysfs-like input.
- **Risks:** As a single scalar file, correctness depends on consistency with related files; isolated edits can create unrealistic topology.
- **Study notes:** `core_id=0` plus `thread_siblings_list=22` suggests no SMT pair is modeled for this CPU in this fixture slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/topology/die_id`
- **Purpose:** Fixture for CPU 22 die placement metadata.
- **Important symbol/config:** Literal `0` indicates die index 0.
- **Dependencies:** Interpreted alongside `physical_package_id=22` and `core_id=0` to build hierarchical CPU topology.
- **Integration role:** Contributes to expected host capabilities structure used in libvirt conversion tests.
- **Risks:** If die numbering policy differs across kernels/platforms, fixture may represent only one topology style.
- **Study notes:** Minimal single-value file mirrors Linux sysfs topology layout, useful for parser path coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/topology/physical_package_id`
- **Purpose:** Fixture for socket/package identifier of logical CPU 22.
- **Important symbol/config:** Literal `22` indicates this CPU belongs to package/socket 22 in the synthetic test dataset.
- **Dependencies:** Must align with all other CPU topology entries in the same fixture tree for coherent NUMA/HMAT modeling.
- **Integration role:** Drives package-level grouping in capability generation and subsequent XML output validation.
- **Risks:** High package index may be synthetic; assumptions from this fixture should not be generalized to typical low-socket hosts.
- **Study notes:** This value is the strongest topology discriminator in this file set and likely used in package-to-node mapping checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread sibling mask/list of logical CPU 22.
- **Important symbol/config:** Literal `22` indicates only itself is listed as a sibling.
- **Dependencies:** Semantically tied to `core_id`; together they describe threading model for this logical CPU.
- **Integration role:** Ensures parser handles single-entry sibling lists and emits correct thread topology in capabilities XML.
- **Risks:** Single-CPU sibling list may not exercise multi-thread core parsing paths; complementary fixtures are needed for SMT coverage.
- **Study notes:** Useful edge pattern for “no sibling” (or SMT-disabled) representation in sysfs-style inputs.

