# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/thread_siblings_list

Source group: `group-032180-96666a7c8b98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_cpus)
- Purpose: Test-fixture snapshot of Linux sysfs `core_cpus` mask for logical CPU 1.
- Important data: `002` (hex cpumask) => only CPU1 is in this core mask.
- Dependencies: Linux topology cpumask format; libvirt test parsers that read mask files.
- Integration role: Validates mask parsing and consistency against `core_cpus_list` and sibling files.
- Risks: Leading zeros and hex-width handling can break parsers if normalized incorrectly.
- Study notes: Compare with `thread_siblings` here (`002`) to confirm 1-thread-per-core behavior in this fixture.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_cpus_list)
- Purpose: Human-readable CPU list companion to `core_cpus`.
- Important data: `1`.
- Dependencies: Kernel list-format topology files; parser equivalence with cpumask form.
- Integration role: Cross-check fixture for list-vs-mask conversion logic.
- Risks: Off-by-one or list parsing bugs if code assumes ranges only.
- Study notes: Should round-trip to cpumask `002`.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_id)
- Purpose: Core identifier for logical CPU1.
- Important data: `1`.
- Dependencies: Linux sysfs topology ID semantics.
- Integration role: Used by topology synthesis/grouping (CPU->core mapping).
- Risks: IDs are not guaranteed globally contiguous on all systems.
- Study notes: In this fixture, `core_id=1` aligns with `core_cpus_list=1`.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_siblings)
- Purpose: Package-level sibling cpumask visible from CPU1 context.
- Important data: `03f` => CPUs 0-5.
- Dependencies: cpumask parser and package-topology interpretation.
- Integration role: Confirms wider sibling domain beyond core/die.
- Risks: Mislabeling “core siblings” vs package siblings in consuming code can cause topology bugs.
- Study notes: Must match `core_siblings_list` exactly.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/core_siblings_list)
- Purpose: List form for `core_siblings`.
- Important data: `0-5`.
- Dependencies: Kernel CPU list parser logic.
- Integration role: Validates list-format handling for package sibling domain.
- Risks: Range parsing edge cases (`a-b`, commas) if parser is simplistic.
- Study notes: Equivalent to hex mask `03f`.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/die_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/die_cpus)
- Purpose: Die-local cpumask for CPU1.
- Important data: `003` => CPUs 0-1 in same die.
- Dependencies: Newer Linux die-topology sysfs exposure; cpumask parsing.
- Integration role: Critical for testing libvirt handling of die-aware CPU topology.
- Risks: Platforms without die files require fallback logic; this fixture ensures die path is exercised.
- Study notes: Smaller scope than package mask (`03f`), showing hierarchy package > die > core/thread.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/die_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/die_cpus_list)
- Purpose: List representation of `die_cpus`.
- Important data: `0-1`.
- Dependencies: CPU list parser consistency with cpumask parser.
- Integration role: Provides redundant encoding for parser cross-validation.
- Risks: Incorrect range expansion would miscompute die membership.
- Study notes: Should map exactly to mask `003`.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/die_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/die_id)
- Purpose: Die identifier containing CPU1.
- Important data: `0`.
- Dependencies: Kernel die ID support in sysfs.
- Integration role: Used with `die_cpus*` to validate die grouping semantics.
- Risks: Assuming die IDs start at 0 and are dense may fail on some hardware.
- Study notes: This CPU is in die 0 of package 0.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/package_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/package_cpus)
- Purpose: Physical package cpumask for CPU1.
- Important data: `03f` => CPUs 0-5 share package.
- Dependencies: Package topology parser; cpumask decoding.
- Integration role: Anchors top-level socket/package domain for this fixture.
- Risks: Confusing package mask with die/core masks can distort NUMA/vCPU pinning decisions.
- Study notes: Same population as `core_siblings` in this dataset.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/package_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/package_cpus_list)
- Purpose: List form of package membership.
- Important data: `0-5`.
- Dependencies: List parser and consistency checks.
- Integration role: Verifies package-domain parsing in human-readable format.
- Risks: Inconsistent mask/list acceptance could hide parser defects.
- Study notes: Equivalent to `package_cpus=03f`.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/physical_package_id)
- Purpose: Socket/package ID for CPU1.
- Important data: `0`.
- Dependencies: Linux physical package ID semantics.
- Integration role: Joins per-CPU topology records into package-level structure.
- Risks: Hard-coding assumptions about single-socket fixtures in broader tests.
- Study notes: Consistent with `package_cpus_list=0-5`.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/thread_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/thread_siblings)
- Purpose: SMT thread sibling cpumask for CPU1.
- Important data: `002` => only CPU1 is a thread sibling.
- Dependencies: Thread-topology parser; cpumask normalization.
- Integration role: Exercises no-SMT (or SMT disabled) case in thread-domain logic.
- Risks: Code that assumes at least two siblings for SMT can break here.
- Study notes: Mirrors `core_cpus`, reinforcing 1 logical CPU per core in this fixture.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu1/topology/thread_siblings_list)
- Purpose: List equivalent of `thread_siblings`.
- Important data: `1`.
- Dependencies: CPU-list parser in thread-topology path.
- Integration role: Confirms list/mask parity for SMT sibling parsing.
- Risks: Parser paths that treat singletons differently from ranges.
- Study notes: Key edge case for validating non-SMT topology handling.

