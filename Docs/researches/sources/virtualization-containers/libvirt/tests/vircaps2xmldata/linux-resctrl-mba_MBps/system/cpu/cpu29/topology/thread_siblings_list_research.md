# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/thread_siblings_list

Source group: `group-030687-60f1fc6e056c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/cluster_cpus`
- **Purpose:** Encodes CPU29’s cluster membership as a cpumask (`0000,20000020`).
- **Important symbol/config:** Hex mask format (kernel-style bitmap string), likely matching CPUs `5,29`.
- **Dependencies/integration:** Paired with `cluster_cpus_list`; consumed by libvirt test logic that reads mocked sysfs topology.
- **Risks/study notes:** Bitmap parsing is endianness/ordering-sensitive; verify mask-to-list conversion consistency in test readers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership list for CPU29 (`5,29`).
- **Important symbol/config:** Two logical CPUs in the same cluster.
- **Dependencies/integration:** Should be semantically equivalent to `cluster_cpus` mask.
- **Risks/study notes:** Any mismatch with mask form can cause false test failures in topology normalization paths.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU29 (`146`).
- **Important symbol/config:** Nontrivial cluster ID (not small sequential core ID), useful for hierarchical topology checks.
- **Dependencies/integration:** Correlates CPU with same-cluster peers in capability generation.
- **Risks/study notes:** ID semantics depend on kernel/platform; tests should treat as opaque identity, not ordinal meaning.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/core_cpus`
- **Purpose:** Core-level sibling mask for CPU29 (`0000,20000020`).
- **Important symbol/config:** Matches cluster/thread mask here, implying one SMT pair for this core view.
- **Dependencies/integration:** Cross-checked with `core_cpus_list` and `thread_siblings*`.
- **Risks/study notes:** Reused values across topology layers can hide parser bugs unless each attribute is validated independently.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/core_cpus_list`
- **Purpose:** Core sibling list (`5,29`) for CPU29.
- **Important symbol/config:** Indicates two hardware threads sharing the same core.
- **Dependencies/integration:** Companion to `core_cpus`; relevant for guest CPU topology exposure decisions.
- **Risks/study notes:** Incorrect list parsing can distort thread/core counts in generated capabilities XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/core_id`
- **Purpose:** Core identifier for CPU29 (`9`).
- **Important symbol/config:** Core-local numeric ID distinct from package/die IDs.
- **Dependencies/integration:** Used with sibling data to build socket/die/core/thread hierarchy.
- **Risks/study notes:** Core ID uniqueness is usually package-scoped; avoid assuming global uniqueness in consumers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/core_siblings`
- **Purpose:** Package-level sibling mask (`aaaa,aaaaaaaa`) seen from CPU29.
- **Important symbol/config:** Hex pattern implies many alternating CPUs in same higher-level domain.
- **Dependencies/integration:** Should align with `core_siblings_list`.
- **Risks/study notes:** Large masks test parser handling beyond single-word bitmaps; good edge coverage for bitmap width logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/core_siblings_list`
- **Purpose:** Expanded sibling list for `core_siblings` (`1,3,5,...,47` odd CPUs).
- **Important symbol/config:** 24 entries, all odd-numbered logical CPUs.
- **Dependencies/integration:** Reflects shared higher-level topology domain in fixture.
- **Risks/study notes:** Range/list parsing and ordering must remain stable; odd-only pattern is a useful validation signature.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/die_cpus`
- **Purpose:** Die-level CPU membership mask (`aaaa,aaaaaaaa`).
- **Important symbol/config:** Same mask as `core_siblings`/`package_cpus` in this fixture.
- **Dependencies/integration:** Used when libvirt maps die topology from sysfs.
- **Risks/study notes:** Equal die/package sets may represent a single-die-per-package model; consumers must not assume they always differ.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/die_cpus_list`
- **Purpose:** Die membership list (`1,3,5,...,47`).
- **Important symbol/config:** Matches die mask and other higher-level sibling lists.
- **Dependencies/integration:** Validates list-form ingestion for die-scoped topology.
- **Risks/study notes:** Redundant equality across files is intentional fixture structure; regression tests should still check each field path.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/die_id`
- **Purpose:** Die identifier (`1`) for CPU29.
- **Important symbol/config:** Small integer die index.
- **Dependencies/integration:** Combined with `physical_package_id` and `die_cpus*` in hierarchy assembly.
- **Risks/study notes:** Die ID interpretation varies by architecture/kernel; treat as opaque grouping key in parser logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/package_cpus`
- **Purpose:** Physical package membership mask (`aaaa,aaaaaaaa`).
- **Important symbol/config:** Indicates package contains same odd-CPU set as die/core-sibling domain in fixture.
- **Dependencies/integration:** Feeds socket/package topology reported in capabilities XML.
- **Risks/study notes:** Mask-width and comma-separated chunk handling are common parser failure points.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/package_cpus_list`
- **Purpose:** Package membership list (`1,3,5,...,47`).
- **Important symbol/config:** Explicit CPU enumeration for package-level grouping.
- **Dependencies/integration:** Must match `package_cpus`; used by tests to verify canonical topology extraction.
- **Risks/study notes:** Long CSV lists can expose whitespace/tokenization assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/physical_package_id`
- **Purpose:** Physical socket/package ID (`1`) for CPU29.
- **Important symbol/config:** Socket index key.
- **Dependencies/integration:** Anchors CPU29 under package 1 in generated host capabilities.
- **Risks/study notes:** Multi-socket assumptions should be validated elsewhere; this single value alone does not prove full topology shape.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU29 (`0000,20000020`).
- **Important symbol/config:** Same two-thread pattern as `core_cpus`.
- **Dependencies/integration:** Used for thread-level topology mapping and sibling calculations.
- **Risks/study notes:** Thread/core synonymy may not hold on all systems; test fixtures that equate them can mask divergence cases.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu29/topology/thread_siblings_list`
- **Purpose:** SMT sibling list (`5,29`) for CPU29.
- **Important symbol/config:** Two logical CPUs form one thread-sibling set.
- **Dependencies/integration:** Companion to `thread_siblings`; expected to match mask decoding.
- **Risks/study notes:** Good checkpoint for verifying that list and mask parsers produce identical sibling sets across topology attributes.

