# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/thread_siblings_list

Source group: `group-032192-ec986970215e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/core_cpus`
- **Purpose:** Fixture value for Linux topology mask of CPUs in CPU5’s core.
- **Important symbols/config:** `020` (hex cpumask = bit 5 set).
- **Dependencies:** Should match `core_cpus_list` (`5`) and `thread_siblings*` for this CPU.
- **Integration role:** Consumed by libvirt host CPU-data parsing tests for sysfs-like topology.
- **Risks / study notes:** Leading-zero hex formatting is significant for parser robustness.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/core_cpus_list`
- **Purpose:** Human-readable CPU list for the same core scope.
- **Important symbols/config:** `5`.
- **Dependencies:** Must be consistent with `core_cpus` mask `020`.
- **Integration role:** Cross-check path for list-vs-mask parsing behavior in tests.
- **Risks / study notes:** Single-CPU core here implies no SMT sibling in same core for CPU5.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/core_id`
- **Purpose:** Logical core identifier for CPU5.
- **Important symbols/config:** `1`.
- **Dependencies:** Interpreted alongside package/die IDs and sibling masks.
- **Integration role:** Helps libvirt reconstruct topology hierarchy from per-CPU files.
- **Risks / study notes:** `core_id` is package-local, not globally unique.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/core_siblings`
- **Purpose:** Mask of CPUs in same physical package/socket as CPU5.
- **Important symbols/config:** `03f` (CPUs 0–5).
- **Dependencies:** Should align with `core_siblings_list` and `package_cpus*`.
- **Integration role:** Verifies package-level affinity parsing in libvirt tests.
- **Risks / study notes:** Name can be confusing; despite “core”, Linux uses this for package siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/core_siblings_list`
- **Purpose:** List form of package sibling set.
- **Important symbols/config:** `0-5`.
- **Dependencies:** Must equal `core_siblings` (`03f`) and package CPU files.
- **Integration role:** Alternate input format for topology parser validation.
- **Risks / study notes:** Range notation parsing (`start-end`) is a key parser path.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/die_cpus`
- **Purpose:** Mask of CPUs in same die as CPU5.
- **Important symbols/config:** `030` (CPUs 4–5).
- **Dependencies:** Should match `die_cpus_list` and `die_id`.
- **Integration role:** Exercises die-aware topology support (“linux-with-die” dataset).
- **Risks / study notes:** Die topology is newer than package/core; easy place for backward-compat bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/die_cpus_list`
- **Purpose:** List representation of same-die CPU set.
- **Important symbols/config:** `4-5`.
- **Dependencies:** Consistency with `die_cpus` mask `030`.
- **Integration role:** Ensures parser consistency across cpumask and list formats for die scope.
- **Risks / study notes:** Off-by-one mistakes in range expansion would break expected die grouping.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/die_id`
- **Purpose:** Die identifier for CPU5 within package.
- **Important symbols/config:** `2`.
- **Dependencies:** Interpreted with `die_cpus*` and `physical_package_id`.
- **Integration role:** Supports validation that libvirt maps CPUs into correct die buckets.
- **Risks / study notes:** Like `core_id`, `die_id` scope is typically per package, not machine-global.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/package_cpus`
- **Purpose:** Package/socket CPU mask for CPU5.
- **Important symbols/config:** `03f` (CPUs 0–5).
- **Dependencies:** Should equal `package_cpus_list` and agree with `core_siblings*`.
- **Integration role:** Canonical package-level topology input for tests.
- **Risks / study notes:** Duplication with `core_siblings` can hide divergence if one fixture is edited alone.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/package_cpus_list`
- **Purpose:** List form of package CPU membership.
- **Important symbols/config:** `0-5`.
- **Dependencies:** Must align with `package_cpus` mask `03f`.
- **Integration role:** Validates list parsing for package scope.
- **Risks / study notes:** Any mismatch with sibling files can produce ambiguous expected topology.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for CPU5.
- **Important symbols/config:** `0`.
- **Dependencies:** Works with `package_cpus*` and die/core IDs.
- **Integration role:** Root anchor for CPU5’s package placement in reconstructed topology.
- **Risks / study notes:** Multi-socket assumptions in parser should not be inferred from this single value.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU5.
- **Important symbols/config:** `020` (only CPU5).
- **Dependencies:** Should match `thread_siblings_list` and `core_cpus*` in this fixture.
- **Integration role:** Tests non-SMT or single-thread core interpretation paths.
- **Risks / study notes:** Easy to misread as missing data; here it intentionally encodes no peer thread.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu5/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set for CPU5.
- **Important symbols/config:** `5`.
- **Dependencies:** Consistent with `thread_siblings` mask `020`.
- **Integration role:** Completes mask/list parity checks for thread-level topology.
- **Risks / study notes:** Single-element lists are useful for testing parser behavior without commas/ranges.

