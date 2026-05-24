# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/thread_siblings_list

Source group: `group-032170-d56d105f2edb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/cluster_cpus_list`
- Purpose: Test-fixture snapshot of Linux sysfs cluster membership for logical CPU `4`.
- Important symbols/configuration: Value `4-5` means cluster contains CPUs 4 and 5.
- Dependencies: Interpreted by libvirt host CPU topology parsing tests that read sysfs-like trees.
- Integration role: Must align with `cluster_id` and related sibling/core lists for coherent topology modeling.
- Risks: If inconsistent with other files, tests may fail or (worse) validate incorrect parser assumptions.
- Study notes: Compare with `core_cpus_list` and `thread_siblings_list` (same range here), suggesting this fixture models a 2-CPU grouping at multiple hierarchy levels.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/cluster_id`
- Purpose: Cluster identifier fixture for CPU `4`.
- Important symbols/configuration: Value `256` is the cluster ID.
- Dependencies: Consumed together with `cluster_cpus_list` by topology discovery logic.
- Integration role: Provides numeric identity used to group CPUs into the same cluster.
- Risks: ID collisions or mismatches across CPU directories can hide grouping bugs or cause false regressions.
- Study notes: `core_id` is also `256` in this fixture, so cluster and core IDs are intentionally equal here.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/core_cpus_list`
- Purpose: Core membership fixture for CPU `4`.
- Important symbols/configuration: Value `4-5` indicates CPUs sharing this core.
- Dependencies: Parsed with `core_id`, `thread_siblings_list`, and broader package/cluster files.
- Integration role: Validates how libvirt maps Linux core-level topology under clustered layouts.
- Risks: Ambiguity between SMT threads vs core grouping if fixture semantics are misunderstood.
- Study notes: Same range as cluster/thread siblings in this dataset; good case for testing non-trivial but compact topology.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/core_id`
- Purpose: Core identifier fixture for CPU `4`.
- Important symbols/configuration: Value `256`.
- Dependencies: Used alongside `core_cpus_list`.
- Integration role: Enables grouping by core ID in test topology reconstruction.
- Risks: If parser assumes small/contiguous IDs, large IDs like `256` can expose bugs.
- Study notes: Matches `cluster_id`, likely intentional to emulate architectures where cluster/core boundaries overlap in exported IDs.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/core_siblings_list`
- Purpose: Fixture for CPUs considered core siblings of CPU `4`.
- Important symbols/configuration: Value `4-7` (wider set than core/cluster/thread lists).
- Dependencies: Interacts with package and core parsing behavior.
- Integration role: Tests distinction between immediate core/thread grouping and broader sibling relationships.
- Risks: Easy to misinterpret as identical to `thread_siblings_list`; parser bugs may flatten hierarchy.
- Study notes: Since `package_cpus_list` is also `4-7`, this case may model core siblings at package scope.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/package_cpus_list`
- Purpose: Physical package membership fixture for CPU `4`.
- Important symbols/configuration: Value `4-7` means package contains CPUs 4 through 7.
- Dependencies: Parsed with `physical_package_id` and compared against sibling lists.
- Integration role: Provides socket/package-level boundary in topology synthesis.
- Risks: Package range conflicts with per-core/cluster lists can create invalid hierarchy.
- Study notes: Here package scope is larger than cluster/core/thread scope (`4-5`), which is useful for hierarchy validation.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/physical_package_id`
- Purpose: Physical package (socket) ID fixture for CPU `4`.
- Important symbols/configuration: Value `3180` (non-trivial, high numeric ID).
- Dependencies: Tied to `package_cpus_list`.
- Integration role: Verifies parser handles arbitrary package IDs, not only low sequential numbers.
- Risks: Code paths that cast/normalize IDs incorrectly may break with large values.
- Study notes: Pair this with neighboring CPU fixture directories to confirm consistent package grouping.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-clusters/cpu/cpu4/topology/thread_siblings_list`
- Purpose: SMT/thread sibling fixture for CPU `4`.
- Important symbols/configuration: Value `4-5`.
- Dependencies: Compared with `core_cpus_list` and `core_siblings_list` during parsing tests.
- Integration role: Encodes the finest sibling granularity in this set.
- Risks: If thread and core lists are equal (as here), tests may miss bugs that only appear when they differ.
- Study notes: Useful baseline where thread/core/cluster sets coincide, while package/core-sibling scope is broader (`4-7`).

