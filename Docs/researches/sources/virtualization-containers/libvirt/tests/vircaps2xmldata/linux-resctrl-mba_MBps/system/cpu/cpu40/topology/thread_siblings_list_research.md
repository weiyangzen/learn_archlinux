# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu40/topology/thread_siblings_list

Source group: `group-030778-e2cbefbde168`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose:** Mock sysfs topology mask for CPUs in `cpu40`’s cluster.
- **Key data:** `0100,00010000` (kernel-style cpumap hex chunks), matching CPUs `16` and `40`.
- **Dependencies/Integration:** Must align with `cluster_cpus_list`; consumed by libvirt capability parsing in `vircaps2xmldata` tests.
- **Risks/Study notes:** Mask/list divergence would cause false topology interpretation in tests.

### `cluster_cpus_list`
- **Purpose:** Human-readable CPU list form of `cluster_cpus`.
- **Key data:** `16,40`.
- **Dependencies/Integration:** Pair for `cluster_cpus`; validates parser support for list format.
- **Risks/Study notes:** Confirms cluster spans two logical CPUs, likely SMT siblings across distant CPU IDs.

### `cluster_id`
- **Purpose:** Cluster identifier for `cpu40`.
- **Key data:** `2`.
- **Dependencies/Integration:** Interpreted together with cluster CPU masks/lists to build higher-level topology.
- **Risks/Study notes:** ID semantics are platform-dependent; test primarily checks stable ingestion, not architecture meaning.

### `core_cpus`
- **Purpose:** cpumap mask of CPUs sharing the same core as `cpu40`.
- **Key data:** `0100,00010000`.
- **Dependencies/Integration:** Should match `core_cpus_list` and `thread_siblings` values in this fixture.
- **Risks/Study notes:** Duplicate with thread sibling mask implies 2-thread core model here.

### `core_cpus_list`
- **Purpose:** List representation of same-core CPUs for `cpu40`.
- **Key data:** `16,40`.
- **Dependencies/Integration:** Cross-check target for `core_cpus` parsing.
- **Risks/Study notes:** Reinforces non-contiguous logical numbering in fixture topology.

### `core_id`
- **Purpose:** Core index inside die/package namespace.
- **Key data:** `1`.
- **Dependencies/Integration:** Used with `physical_package_id`/`die_id` to compose CPU topology graph.
- **Risks/Study notes:** Core IDs are not globally unique; only meaningful with package/die context.

### `core_siblings`
- **Purpose:** cpumap of CPUs in same package/socket domain as `cpu40`.
- **Key data:** `5555,55555555`.
- **Dependencies/Integration:** Must match `core_siblings_list`; often used by sched/topology logic parsers.
- **Risks/Study notes:** Pattern indicates even-numbered CPUs only, suggesting fixture models one SMT thread class subset.

### `core_siblings_list`
- **Purpose:** List form of package-level sibling set.
- **Key data:** `0,2,4,...,46` (all even CPUs through 46).
- **Dependencies/Integration:** Paired with `core_siblings`, and should align with die/package CPU sets in this dataset.
- **Risks/Study notes:** Large shared domain tests parser handling of long CPU lists.

### `die_cpus`
- **Purpose:** cpumap for CPUs in the same die as `cpu40`.
- **Key data:** `5555,55555555`.
- **Dependencies/Integration:** Mirrors `core_siblings` in this fixture, indicating die == package scope for represented CPUs.
- **Risks/Study notes:** Equality of die/package/core-sibling domains may hide bugs that only appear when these differ.

### `die_cpus_list`
- **Purpose:** List form for die membership.
- **Key data:** `0,2,4,...,46`.
- **Dependencies/Integration:** Should remain consistent with `die_cpus`, `package_cpus_list`, and `core_siblings_list`.
- **Risks/Study notes:** Redundant identical lists are useful for consistency checks across topology keys.

### `die_id`
- **Purpose:** Die identifier for `cpu40`.
- **Key data:** `0`.
- **Dependencies/Integration:** Combined with package/core IDs by topology consumers.
- **Risks/Study notes:** Single-die value in fixture keeps scenario simple; limited coverage for multi-die edge cases.

### `package_cpus`
- **Purpose:** cpumap of CPUs in the same physical package as `cpu40`.
- **Key data:** `5555,55555555`.
- **Dependencies/Integration:** Should match `package_cpus_list`; in this fixture also matches die/core-sibling domain.
- **Risks/Study notes:** If parser assumes package mask differs from die mask, this case may not exercise that path.

### `package_cpus_list`
- **Purpose:** List representation of package CPU membership.
- **Key data:** `0,2,4,...,46`.
- **Dependencies/Integration:** Partner to `package_cpus`; feeds expected XML capabilities output in test.
- **Risks/Study notes:** Long, regular list helps validate deterministic serialization order.

### `physical_package_id`
- **Purpose:** Socket/package numeric ID for `cpu40`.
- **Key data:** `0`.
- **Dependencies/Integration:** Key anchor when grouping cores/threads per socket in capability generation.
- **Risks/Study notes:** Single package ID reduces complexity; does not exercise multi-socket branching.

### `thread_siblings`
- **Purpose:** cpumap of SMT thread siblings for `cpu40`.
- **Key data:** `0100,00010000`.
- **Dependencies/Integration:** Expected to align with `thread_siblings_list` and `core_cpus`.
- **Risks/Study notes:** Equality with core mask implies one core has exactly CPUs 16 and 40 as sibling threads.

### `thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Key data:** `16,40`.
- **Dependencies/Integration:** Cross-validates cpumap parsing for `thread_siblings`.
- **Risks/Study notes:** Non-adjacent sibling IDs ensure parser does not assume contiguous thread numbering.

