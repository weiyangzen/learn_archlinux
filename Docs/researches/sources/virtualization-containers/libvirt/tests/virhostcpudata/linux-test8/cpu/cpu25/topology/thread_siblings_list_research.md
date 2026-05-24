# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu25/topology/thread_siblings_list

Source group: `group-032065-344df975a58f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu25/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs CPU topology for logical CPU `25`; `core_id` indicates which core this logical CPU belongs to.
- **Important symbol/config**: Value is `6`, meaning CPU 25 maps to core index 6 (within its package/NUMA context as modeled by the fixture).
- **Dependencies**: Consumed by libvirt host-CPU parsing/test logic that reads sysfs-like topology files under `tests/virhostcpudata/...`.
- **Integration role**: Works with sibling and package files to reconstruct host topology (core/thread/socket relationships) during deterministic unit/integration tests.
- **Risks**: If this value is inconsistent with sibling/package fixtures, tests may either fail or validate a topology that does not reflect intended hardware layout.
- **Study notes**: Compare against other CPUs in `linux-test8` sharing `core_id=6` to confirm expected SMT pairing behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu25/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of logical CPU `25`.
- **Important symbol/config**: Value is `1`, so CPU 25 is on physical package (socket) 1.
- **Dependencies**: Used alongside `core_id`, `thread_siblings_list`, and likely other topology files (`die_id`, `core_siblings*` if present) in libvirt CPU discovery tests.
- **Integration role**: Enables validation of multi-socket topology parsing and scheduler/pinning-relevant host model generation in test runs.
- **Risks**: Mismatch with related CPUs in same sibling/core grouping can create invalid cross-socket topology and misleading test outcomes.
- **Study notes**: Verify that CPU 29 (declared sibling) also resolves to package 1 in the same fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu25/topology/thread_siblings_list`

- **Purpose**: Fixture listing SMT thread siblings for logical CPU `25`.
- **Important symbol/config**: Value is `25,29`, indicating CPUs 25 and 29 are hyperthreads of the same physical core.
- **Dependencies**: Interpreted by topology parsing code that expects Linux sysfs formatting for sibling lists (comma-separated CPU IDs and possibly ranges in other cases).
- **Integration role**: Critical for reconstructing thread-level topology and validating pinning/placement logic that distinguishes cores vs threads.
- **Risks**: Asymmetry (e.g., cpu29 not listing `25,29`) or disagreement with `core_id` can break invariants and hide parser edge cases.
- **Study notes**: Check reciprocal sibling file for CPU 29 and confirm both CPUs share identical `core_id` and `physical_package_id`.

