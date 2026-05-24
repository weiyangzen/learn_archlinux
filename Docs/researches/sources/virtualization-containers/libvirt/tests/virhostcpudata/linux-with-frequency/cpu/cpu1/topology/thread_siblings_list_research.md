# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/thread_siblings_list

Source group: `group-032207-f63e4115d20a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/book_id`
- **Purpose:** Fixture value for Linux sysfs CPU topology at the “book” level for `cpu1`.
- **Important symbol/config:** `1` (CPU 1 is assigned to book ID 1).
- **Dependencies:** Interpreted alongside `book_siblings` and `book_siblings_list` in the same CPU fixture tree.
- **Integration role:** Helps libvirt tests validate parsing of higher-level topology domains (book/drawer, common on s390x-style layouts).
- **Risks:** If book IDs and sibling masks disagree, topology grouping logic in tests can become misleading.
- **Study notes:** Treat as static test input, not runtime discovery.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/book_siblings`
- **Purpose:** Bitmask fixture of CPUs considered siblings of `cpu1` in the same book.
- **Important symbol/config:** `...000000ff` (low 8 CPUs set).
- **Dependencies:** Should match `book_siblings_list` (`0-7`) and be consistent with total CPU fixture cardinality.
- **Integration role:** Exercises cpumask parsing code paths (hex mask format).
- **Risks:** Mask-width/endianness assumptions can cause parser bugs; this file catches those regressions.
- **Study notes:** Compare with drawer/package sibling masks for consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/book_siblings_list`
- **Purpose:** Human-readable sibling list counterpart to `book_siblings`.
- **Important symbol/config:** `0-7`.
- **Dependencies:** Must align with `book_siblings` bitmask.
- **Integration role:** Validates list-format parsing and cross-checking vs bitmask-format parsing.
- **Risks:** Divergence from mask file can create ambiguous expected behavior in tests.
- **Study notes:** Good reference for expected logical CPU span in this fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/core_id`
- **Purpose:** Identifies the core index containing `cpu1`.
- **Important symbol/config:** `0`.
- **Dependencies:** Interacts with `thread_siblings_list` (`0-1`) to represent SMT threads on one core.
- **Integration role:** Used by topology parsers to map logical CPUs to core-level structure.
- **Risks:** Mis-set core IDs can break SMT/core counting in host capability generation.
- **Study notes:** Here, `cpu0` and `cpu1` are likely thread siblings of core 0.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/core_siblings_list`
- **Purpose:** List of CPUs sharing the same physical package as `cpu1` (Linux `core_siblings_list` semantics).
- **Important symbol/config:** `0-7`.
- **Dependencies:** Should be coherent with `physical_package_id` and package-level mask/list files elsewhere in fixture set.
- **Integration role:** Validates package-scope sibling discovery from list-format sysfs entry.
- **Risks:** Confusing this with thread-level siblings can produce incorrect topology layering.
- **Study notes:** Distinct from `thread_siblings_list` (`0-1`), which is finer-grained.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/drawer_id`
- **Purpose:** Fixture ID for drawer-level topology domain for `cpu1`.
- **Important symbol/config:** `4`.
- **Dependencies:** Must align with `drawer_siblings` and `drawer_siblings_list`.
- **Integration role:** Supports tests for architectures exposing drawer topology in sysfs.
- **Risks:** Drawer/book fields are architecture-specific; parser behavior must handle presence without overgeneralizing.
- **Study notes:** Signals this fixture intentionally includes non-x86 topology layers.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/drawer_siblings`
- **Purpose:** Bitmask of CPUs in same drawer as `cpu1`.
- **Important symbol/config:** `...000000ff`.
- **Dependencies:** Should match `drawer_siblings_list` (`0-7`) and remain consistent with other hierarchy levels in this synthetic host snapshot.
- **Integration role:** Exercises topology parsing of drawer-level cpumasks.
- **Risks:** Any mismatch with list form may hide parsing bugs or create flaky expectations.
- **Study notes:** Same membership as book/package in this sample, indicating a compact single-group fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/drawer_siblings_list`
- **Purpose:** Range-list representation of drawer siblings.
- **Important symbol/config:** `0-7`.
- **Dependencies:** Pair with `drawer_siblings` mask.
- **Integration role:** Confirms parser handles both cpulist and cpumask inputs for same topology domain.
- **Risks:** If parser prioritization differs between files, inconsistent expected results can surface.
- **Study notes:** Useful baseline when comparing parser output normalization.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/physical_package_id`
- **Purpose:** Socket/package identifier for `cpu1`.
- **Important symbol/config:** `2`.
- **Dependencies:** Should align with package-level sibling lists/masks (e.g., `core_siblings_list` here is `0-7`).
- **Integration role:** Feeds host CPU topology model used by libvirt capability probing tests.
- **Risks:** Incorrect package IDs distort NUMA/socket accounting in higher-level logic.
- **Study notes:** Demonstrates fixture can use non-zero package IDs while still being internally grouped.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu1/topology/thread_siblings_list`
- **Purpose:** Logical CPUs that are SMT threads of the same core as `cpu1`.
- **Important symbol/config:** `0-1`.
- **Dependencies:** Complements `core_id` (`0`) and should match thread-sibling data for `cpu0`.
- **Integration role:** Critical for validating thread/core distinction in topology parsing.
- **Risks:** Wrong thread sibling sets lead to incorrect vCPU pinning/topology exposure behavior.
- **Study notes:** This is the most granular sibling scope in the provided files; contrasts with broader `0-7` lists above.

