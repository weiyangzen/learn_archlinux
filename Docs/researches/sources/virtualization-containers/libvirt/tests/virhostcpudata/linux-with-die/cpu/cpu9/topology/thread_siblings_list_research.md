# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/thread_siblings_list

Source group: `group-032200-3d4892811389`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/core_cpus`
- Purpose: Per-CPU topology fixture entry for `cpu9`, giving the core-level CPU mask in Linux cpumask hex format.
- Important symbols/config: `200` (hex) => only CPU 9 is in this core mask.
- Dependencies/integration role: Must align with `core_cpus_list` and `thread_siblings*`; used by libvirt host CPU topology parsing tests.
- Risks: Parser bugs around hex cpumask parsing (no `0x`, lowercase, bit position handling).
- Study notes: This fixture models a single-thread core for `cpu9`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/core_cpus_list`
- Purpose: Human-readable/list form of `core_cpus`.
- Important symbols/config: `9`.
- Dependencies/integration role: Cross-check pair with `core_cpus=200`; validates list-vs-mask normalization in test code.
- Risks: Inconsistency with mask form would indicate fixture drift or parser mismatch.
- Study notes: Confirms only CPU 9 belongs to this core context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/core_id`
- Purpose: Logical core identifier for `cpu9`.
- Important symbols/config: `1`.
- Dependencies/integration role: Correlated with sibling masks/lists to group CPUs by core in libvirt topology models.
- Risks: Core ID semantics can be package-local, not globally unique; consumers must scope correctly.
- Study notes: `cpu9` is mapped to core index 1 in this synthetic/recorded topology.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/core_siblings`
- Purpose: Package-level sibling mask (Linux topology naming) for `cpu9`.
- Important symbols/config: `fc0` (hex) => CPUs 6–11.
- Dependencies/integration role: Must match `core_siblings_list` and package-level files; used to validate package grouping logic.
- Risks: Misinterpreting this as core-local sibling data instead of broader package sibling set.
- Study notes: Indicates `cpu9` shares package scope with CPUs 6–11.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/core_siblings_list`
- Purpose: List form of `core_siblings`.
- Important symbols/config: `6-11`.
- Dependencies/integration role: Should decode exactly from `fc0`; supports parser validation across formats.
- Risks: Range parsing edge cases (`a-b`) if code only expects comma-separated singles.
- Study notes: Confirms six CPUs in the package sibling domain.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/die_cpus`
- Purpose: Die-level CPU mask for `cpu9` (key for “linux-with-die” fixture).
- Important symbols/config: `300` (hex) => CPUs 8–9.
- Dependencies/integration role: Must match `die_cpus_list`; exercises libvirt support for die topology extraction.
- Risks: Older code paths may ignore `die_*` files or mis-handle partial package subdivisions.
- Study notes: Shows die granularity smaller than package (`8-9` within `6-11`).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/die_cpus_list`
- Purpose: List representation of die membership.
- Important symbols/config: `8-9`.
- Dependencies/integration role: Validates consistency with `die_cpus=300`; useful for asserting die-aware placement logic.
- Risks: Divergence from mask form can break deterministic test expectations.
- Study notes: `cpu9` belongs to die containing CPUs 8 and 9 only.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/die_id`
- Purpose: Die identifier for `cpu9`.
- Important symbols/config: `1`.
- Dependencies/integration role: Combined with `physical_package_id` to form package/die hierarchy in parsed topology.
- Risks: Die ID is typically package-scoped; global assumptions are unsafe.
- Study notes: Explicitly tests non-default die indexing presence.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/package_cpus`
- Purpose: Package-level CPU mask for socket/package membership.
- Important symbols/config: `fc0` => CPUs 6–11.
- Dependencies/integration role: Should align with `package_cpus_list` and effectively mirror `core_siblings*` in this fixture.
- Risks: In some platforms these may differ; tests must not hardcode equivalence globally.
- Study notes: For this dataset, package scope equals core_siblings scope.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/package_cpus_list`
- Purpose: List form of package mask.
- Important symbols/config: `6-11`.
- Dependencies/integration role: Paired with `package_cpus`; supports parser cross-validation.
- Risks: If parser normalizes ordering/ranges differently, string-compare tests may fail.
- Study notes: Confirms socket/package contains six logical CPUs in this slice.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/physical_package_id`
- Purpose: Physical socket/package ID for `cpu9`.
- Important symbols/config: `1`.
- Dependencies/integration role: Top-level grouping key for host NUMA/topology model assembly in libvirt tests.
- Risks: Assumptions of zero-based contiguous package IDs can be fragile.
- Study notes: Places `cpu9` on package/socket 1.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/thread_siblings`
- Purpose: SMT thread sibling mask for `cpu9`.
- Important symbols/config: `200` => only CPU 9.
- Dependencies/integration role: Should match `thread_siblings_list`; validates handling of non-SMT (single-thread) cores.
- Risks: Code that assumes at least two siblings for SMT-capable CPUs may misbehave.
- Study notes: No hyperthread pair is present for this logical CPU in the fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu9/topology/thread_siblings_list`
- Purpose: List form of thread sibling mask.
- Important symbols/config: `9`.
- Dependencies/integration role: Completes mask/list pair for SMT topology validation.
- Risks: Inconsistency with `thread_siblings` would signal broken fixture generation or parser decoding.
- Study notes: Reinforces single-thread sibling set for `cpu9`.

