# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/thread_siblings_list

Source group: `group-032198-849b69ce481d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/core_cpus`
- **Purpose:** Fixture value for `cpu8` core CPU mask (`core_cpus`) in Linux topology test data.
- **Important symbol/config:** `100` (hex cpumask) corresponds to CPU 8 set.
- **Dependencies:** Must align with `core_cpus_list` and thread/core identity files.
- **Integration role:** Validates libvirt parsing of hex cpumask-form topology attributes.
- **Risks:** Misreading mask as decimal; mask width/format handling bugs.
- **Study notes:** Cross-check: `0x100` == CPU `8`, matching list form.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/core_cpus_list`
- **Purpose:** List-form representation of CPUs in the same core as `cpu8`.
- **Important symbol/config:** `8`.
- **Dependencies:** Should match `core_cpus` mask (`100`).
- **Integration role:** Exercises list parser path alongside mask parser path.
- **Risks:** Parser divergence between list and mask formats.
- **Study notes:** Single-entry list indicates no SMT sibling in same core.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/core_id`
- **Purpose:** Core index for logical CPU 8.
- **Important symbol/config:** `0`.
- **Dependencies:** Interpreted with package/die/thread fields to build full topology.
- **Integration role:** Tests core ID extraction and grouping logic.
- **Risks:** Assuming global uniqueness of `core_id` without package/die context.
- **Study notes:** `core_id=0` can repeat across packages/dies on real systems.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/core_siblings`
- **Purpose:** Mask of CPUs sharing the same package-level core sibling domain.
- **Important symbol/config:** `fc0` (hex), matching CPUs `6-11`.
- **Dependencies:** Must match `core_siblings_list` and package files.
- **Integration role:** Verifies parsing of broader sibling domains in mask form.
- **Risks:** Bit-order mistakes in cpumask decode.
- **Study notes:** `0xfc0` expands to contiguous range `6-11`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/core_siblings_list`
- **Purpose:** List-form sibling domain for `core_siblings`.
- **Important symbol/config:** `6-11`.
- **Dependencies:** Should be equivalent to `core_siblings=fc0`.
- **Integration role:** Confirms range-list parsing and normalization.
- **Risks:** Off-by-one bugs in range parsing.
- **Study notes:** Domain is larger than `core_cpus`; this is expected.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/die_cpus`
- **Purpose:** Die-local CPU mask for `cpu8`.
- **Important symbol/config:** `300` (hex), CPUs `8-9`.
- **Dependencies:** Must match `die_cpus_list`; tied to `die_id`.
- **Integration role:** Critical for libvirt support of die-aware topology.
- **Risks:** Older code paths ignoring die-level attributes.
- **Study notes:** This file is the key differentiator in “linux-with-die” fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/die_cpus_list`
- **Purpose:** List-form die-local CPU set.
- **Important symbol/config:** `8-9`.
- **Dependencies:** Equivalent to `die_cpus=300`.
- **Integration role:** Tests list parsing for die-scoped grouping.
- **Risks:** Incorrect range handling could break die grouping.
- **Study notes:** Indicates die contains two logical CPUs in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/die_id`
- **Purpose:** Die identifier for CPU 8.
- **Important symbol/config:** `1`.
- **Dependencies:** Interpreted with `physical_package_id` and die CPU sets.
- **Integration role:** Enables validation of package+die hierarchy parsing.
- **Risks:** Treating die ID as globally unique without package context.
- **Study notes:** Distinguishes this CPU from a different die in same package.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/package_cpus`
- **Purpose:** Package-level CPU mask containing `cpu8`.
- **Important symbol/config:** `fc0` (CPUs `6-11`).
- **Dependencies:** Should match `package_cpus_list` and align with siblings domain.
- **Integration role:** Tests package affinity parsing in mask form.
- **Risks:** Confusing package scope with die/core scope.
- **Study notes:** Here package domain equals `core_siblings` domain.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/package_cpus_list`
- **Purpose:** List-form package CPU membership.
- **Important symbol/config:** `6-11`.
- **Dependencies:** Equivalent to `package_cpus=fc0`.
- **Integration role:** Confirms package-level list parsing.
- **Risks:** Inconsistent normalization between mask/list representations.
- **Study notes:** Useful for asserting package boundary in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 8.
- **Important symbol/config:** `1`.
- **Dependencies:** Combined with `die_id` and `core_id` to locate CPU in hierarchy.
- **Integration role:** Verifies physical package detection from sysfs fixture.
- **Risks:** Assuming package IDs are contiguous or start at zero.
- **Study notes:** Package ID reuse across CPUs in `6-11` is expected.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/thread_siblings`
- **Purpose:** Mask of SMT thread siblings for CPU 8.
- **Important symbol/config:** `100` (CPU 8 only).
- **Dependencies:** Must match `thread_siblings_list`.
- **Integration role:** Tests thread-sibling parsing in mask form.
- **Risks:** Code assuming at least two siblings on SMT-capable hosts.
- **Study notes:** Single-bit sibling set implies no paired hardware thread here.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu8/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling data.
- **Important symbol/config:** `8`.
- **Dependencies:** Equivalent to `thread_siblings=100`; consistent with `core_cpus_list`.
- **Integration role:** Verifies list parsing for thread topology.
- **Risks:** Misinterpreting singleton thread list as missing data.
- **Study notes:** In this fixture, thread sibling and core CPU sets are identical for `cpu8`.

