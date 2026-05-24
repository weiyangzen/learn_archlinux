# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/thread_siblings_list

Source group: `group-032188-3774e8f321ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/core_cpus`
- **Purpose:** Per-CPU sysfs fixture for `cpu3` core membership as a hex cpumask.
- **Important symbols/config:** `008` → only CPU index 3 is in this core mask.
- **Dependencies:** Must match `core_cpus_list` (`3`) for the same CPU.
- **Integration role:** Validates libvirt parsing of mask-form topology fields.
- **Risks:** Hex-mask parsing bugs (bit order/width) can mis-map CPU membership.
- **Study notes:** This sample implies no sibling thread sharing this core.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/core_cpus_list`
- **Purpose:** List-form equivalent of core membership for `cpu3`.
- **Important symbols/config:** `3` → singleton CPU set.
- **Dependencies:** Must be equivalent to `core_cpus` (`008`).
- **Integration role:** Cross-check path for parsers preferring list notation.
- **Risks:** Divergence from mask file would create ambiguous expected behavior.
- **Study notes:** Confirms one logical CPU in this core in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/core_id`
- **Purpose:** Numeric core identifier within the package/die context.
- **Important symbols/config:** `1`.
- **Dependencies:** Interpreted alongside `die_id`, package id, and sibling masks.
- **Integration role:** Used by topology grouping logic (core-level bucketing).
- **Risks:** `core_id` uniqueness scope differs by architecture; tests must not over-assume global uniqueness.
- **Study notes:** Here `cpu3` maps to core id 1.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/core_siblings`
- **Purpose:** Hex cpumask for CPUs sharing the same physical package/socket context.
- **Important symbols/config:** `03f` → CPUs 0–5.
- **Dependencies:** Must match `core_siblings_list` (`0-5`) and package files.
- **Integration role:** Exercises package-wide sibling interpretation in parser.
- **Risks:** Misreading as core-local siblings (instead of package-level) can break topology.
- **Study notes:** Indicates a 6-CPU package span in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/core_siblings_list`
- **Purpose:** List-form package sibling set for `cpu3`.
- **Important symbols/config:** `0-5`.
- **Dependencies:** Equivalent to `core_siblings` (`03f`) and `package_cpus_list`.
- **Integration role:** Redundant representation used to validate list parsing.
- **Risks:** Range parsing off-by-one errors (`0-5`).
- **Study notes:** Confirms all six CPUs in same socket/package.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/die_cpus`
- **Purpose:** Hex cpumask for CPUs in the same die as `cpu3`.
- **Important symbols/config:** `00c` → CPUs 2 and 3.
- **Dependencies:** Must match `die_cpus_list` (`2-3`) and align with `die_id`.
- **Integration role:** Key field for testing die-aware topology support.
- **Risks:** Older codepaths may ignore die-level segmentation and flatten to package.
- **Study notes:** Shows package split into smaller die subsets.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/die_cpus_list`
- **Purpose:** List-form die membership for `cpu3`.
- **Important symbols/config:** `2-3`.
- **Dependencies:** Equivalent to `die_cpus` (`00c`).
- **Integration role:** Verifies list parser for die-local CPU sets.
- **Risks:** Incorrect normalization between mask/list representations.
- **Study notes:** `cpu3` shares die with only `cpu2`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/die_id`
- **Purpose:** Numeric die identifier for `cpu3`.
- **Important symbols/config:** `1`.
- **Dependencies:** Interpreted with `die_cpus*` and package id.
- **Integration role:** Supports die grouping logic in host CPU topology model.
- **Risks:** Assumptions that all kernels expose `die_id` can cause portability issues.
- **Study notes:** Distinguishes this CPU from another die in same package.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/package_cpus`
- **Purpose:** Package-level CPU membership mask.
- **Important symbols/config:** `03f` → CPUs 0–5.
- **Dependencies:** Should align with `package_cpus_list` and `core_siblings*`.
- **Integration role:** Confirms parser consistency between legacy/new package indicators.
- **Risks:** Inconsistent source selection when multiple package-like fields exist.
- **Study notes:** Same span as `core_siblings`, as expected on Linux sysfs fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/package_cpus_list`
- **Purpose:** List-form package membership for `cpu3`.
- **Important symbols/config:** `0-5`.
- **Dependencies:** Equivalent to `package_cpus` (`03f`).
- **Integration role:** Exercises list parsing and package grouping assertions.
- **Risks:** Parser may prioritize one representation and ignore mismatch detection.
- **Study notes:** Reinforces a single 6-CPU socket in this dataset segment.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/physical_package_id`
- **Purpose:** Socket/package numeric identifier.
- **Important symbols/config:** `0`.
- **Dependencies:** Should be coherent with `package_cpus*` covering CPUs 0–5.
- **Integration role:** Used for package-level indexing in host topology assembly.
- **Risks:** Multi-socket assumptions can fail if tests overfit this single package id.
- **Study notes:** All visible CPUs in this fixture belong to package 0.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/thread_siblings`
- **Purpose:** Hex cpumask for SMT thread siblings of `cpu3`.
- **Important symbols/config:** `008` → only CPU3.
- **Dependencies:** Must match `thread_siblings_list` (`3`) and be compatible with `core_cpus`.
- **Integration role:** Validates no-SMT or single-thread-per-core handling.
- **Risks:** Code assuming at least 2-way SMT could mis-handle singleton masks.
- **Study notes:** Indicates SMT disabled/absent for this core in fixture data.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu3/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set for `cpu3`.
- **Important symbols/config:** `3`.
- **Dependencies:** Equivalent to `thread_siblings` (`008`).
- **Integration role:** Secondary representation for thread-level topology parsing.
- **Risks:** If parser conflates thread siblings with core/package siblings, topology depth is wrong.
- **Study notes:** Final confirmation that logical CPU3 has no paired hyperthread in this sample.

