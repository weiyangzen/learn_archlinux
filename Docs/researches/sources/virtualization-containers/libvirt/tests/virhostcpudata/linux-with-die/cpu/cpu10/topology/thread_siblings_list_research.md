# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/thread_siblings_list

Source group: `group-032182-94cd8d25e1fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/core_cpus`
- **Purpose:** Sysfs snapshot of CPU10’s `core_cpus` mask in a libvirt host-CPU-data test fixture.
- **Important value:** `400` (hex bitmask) selects logical CPU 10 only.
- **Dependencies:** Must align with `core_cpus_list` (`10`) and `thread_siblings*` for this CPU.
- **Integration role:** Used by libvirt topology parsing tests to validate mask parsing and CPU grouping.
- **Risks / study notes:** Hex-mask interpretation (bit order/width) is easy to mishandle; consistency with list form is the key check.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/core_cpus_list`
- **Purpose:** Human-readable list form of `core_cpus`.
- **Important value:** `10` means only logical CPU10 is in this core CPU set.
- **Dependencies:** Should match `core_cpus` mask (`400`) exactly.
- **Integration role:** Cross-validation target for parsers that support both mask and list sysfs formats.
- **Risks / study notes:** Parser regressions can appear if one format is preferred over the other.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/core_id`
- **Purpose:** Core index of CPU10 within its package/die context.
- **Important value:** `0`.
- **Dependencies:** Interpreted alongside `physical_package_id`, `die_id`, and sibling sets.
- **Integration role:** Helps libvirt build normalized CPU topology (socket/die/core/thread hierarchy).
- **Risks / study notes:** `core_id` is not globally unique; must be scoped by package/die.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/core_siblings`
- **Purpose:** Mask of CPUs considered core siblings for CPU10 (within package scope).
- **Important value:** `fc0` (hex) corresponds to CPUs 6–11.
- **Dependencies:** Must match `core_siblings_list` and `package_cpus*` in this fixture.
- **Integration role:** Verifies libvirt handling of broader sibling domains versus per-core/thread domains.
- **Risks / study notes:** Confusing naming (`core_siblings` vs `thread_siblings`) can cause incorrect topology mapping.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important value:** `6-11`.
- **Dependencies:** Equivalent to mask `fc0`; should also align with package CPU scope in this dataset.
- **Integration role:** Used to assert list parsing and range handling.
- **Risks / study notes:** Range parsing bugs (`a-b`) are common edge cases in CPU list parsers.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/die_cpus`
- **Purpose:** Mask of CPUs on same die as CPU10.
- **Important value:** `c00` (hex) corresponds to CPUs 10–11.
- **Dependencies:** Must align with `die_cpus_list` and `die_id`.
- **Integration role:** Critical for tests covering die-aware topology support (`linux-with-die` scenario).
- **Risks / study notes:** Older assumptions that skip die level would flatten this incorrectly.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/die_cpus_list`
- **Purpose:** List form of die-local CPU set.
- **Important value:** `10-11`.
- **Dependencies:** Equivalent to mask `c00`; linked to `die_id=2`.
- **Integration role:** Ensures die-level range parsing and grouping are preserved.
- **Risks / study notes:** Must not be conflated with package-wide siblings (`6-11`).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/die_id`
- **Purpose:** Die identifier for CPU10.
- **Important value:** `2`.
- **Dependencies:** Interpreted with `physical_package_id=1` and `die_cpus*`.
- **Integration role:** Enables multi-die package topology reconstruction in test expectations.
- **Risks / study notes:** `die_id` meaning is platform-relative; uniqueness may require package context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/package_cpus`
- **Purpose:** Mask of CPUs in CPU10’s physical package.
- **Important value:** `fc0` (CPUs 6–11).
- **Dependencies:** Matches `package_cpus_list`; in this fixture also equals `core_siblings*`.
- **Integration role:** Validates socket/package-level CPU set parsing.
- **Risks / study notes:** Equality with `core_siblings` here is fixture-specific; code should not assume always identical.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/package_cpus_list`
- **Purpose:** List form of package CPU set.
- **Important value:** `6-11`.
- **Dependencies:** Must match `package_cpus` mask `fc0`.
- **Integration role:** Reference for package scope when constructing host CPU topology.
- **Risks / study notes:** Off-by-one in range parsing would materially break socket grouping.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/physical_package_id`
- **Purpose:** Socket/package ID of CPU10.
- **Important value:** `1`.
- **Dependencies:** Used with `package_cpus*`, `die_id`, and `core_id`.
- **Integration role:** Top-level placement of CPU10 in package hierarchy for test validation.
- **Risks / study notes:** Package IDs are host-specific labels; tests should compare structure, not assume specific numbering across hosts.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/thread_siblings`
- **Purpose:** Mask of SMT thread siblings for CPU10.
- **Important value:** `400` (CPU10 only), indicating no paired SMT sibling in this fixture view.
- **Dependencies:** Must match `thread_siblings_list` (`10`) and `core_cpus`.
- **Integration role:** Confirms thread-level topology handling, including single-thread-per-core cases.
- **Risks / study notes:** Code that assumes SMT pairs may fail when sibling set cardinality is 1.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu10/topology/thread_siblings_list`
- **Purpose:** List form of thread sibling set.
- **Important value:** `10`.
- **Dependencies:** Equivalent to `thread_siblings` mask `400`.
- **Integration role:** Regression guard for list parsing at thread granularity.
- **Risks / study notes:** Important sentinel for non-hyperthreaded or partially-offlined-thread topologies.

