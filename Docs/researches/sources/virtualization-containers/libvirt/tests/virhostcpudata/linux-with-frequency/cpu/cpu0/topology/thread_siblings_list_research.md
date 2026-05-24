# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/thread_siblings_list

Source group: `group-032205-42e18d1fdcc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/book_id`
- **Purpose:** Fixture value for CPU0’s `book_id` in a Linux sysfs-like topology snapshot used by libvirt tests.
- **Important data:** `1` (CPU0 belongs to book 1).
- **Dependencies:** Interpreted alongside `book_siblings` and `book_siblings_list`.
- **Integration role:** Helps validate host CPU topology parsing/serialization in `virhostcpudata` test cases.
- **Risks:** If `book_id` conflicts with sibling masks/lists, tests may pass/fail for the wrong reason.
- **Study notes:** Treat as architecture-specific topology metadata (common on s390x-style layouts).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/book_siblings`
- **Purpose:** Bitmask fixture for CPUs sharing CPU0’s book.
- **Important data:** `...000000ff` (low 8 CPUs included).
- **Dependencies:** Must align with `book_siblings_list` (`0-7`) and per-CPU topology files.
- **Integration role:** Exercises parser handling of hexadecimal CPU masks.
- **Risks:** Endianness/format parsing mistakes; mismatch with list representation.
- **Study notes:** Cross-check against `_list` file to ensure mask/list consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/book_siblings_list`
- **Purpose:** Human-readable sibling range for book membership.
- **Important data:** `0-7`.
- **Dependencies:** Redundant-check pair with `book_siblings` bitmask.
- **Integration role:** Validates list parser path in addition to bitmask parser path.
- **Risks:** Divergence from mask file can hide parser bugs or create brittle tests.
- **Study notes:** Confirms an 8-CPU grouping at the book level for this fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/core_id`
- **Purpose:** Fixture core identifier for CPU0.
- **Important data:** `0`.
- **Dependencies:** Contextualized by `thread_siblings_list` and `core_siblings_list`.
- **Integration role:** Used when reconstructing CPU/core/thread topology model.
- **Risks:** Core numbering assumptions (zero-based, per-package scope) can vary by platform.
- **Study notes:** Indicates CPU0 maps to core 0 in this synthetic host snapshot.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/core_siblings_list`
- **Purpose:** Logical CPUs sharing the same core-sibling domain as CPU0.
- **Important data:** `0-7`.
- **Dependencies:** Should be coherent with package/book/drawer grouping files.
- **Integration role:** Tests scheduler/topology domain interpretation from list format.
- **Risks:** Potential confusion between “core siblings” domain vs SMT thread siblings.
- **Study notes:** Here, core-sibling domain is broader than `thread_siblings_list` (`0-1`).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/drawer_id`
- **Purpose:** Fixture drawer identifier for CPU0.
- **Important data:** `4`.
- **Dependencies:** Linked to `drawer_siblings` and `drawer_siblings_list`.
- **Integration role:** Extends tests beyond common x86 fields into multi-level topology metadata.
- **Risks:** Platform-specific field support may be uneven across parsing paths.
- **Study notes:** Useful signal that fixture targets architectures exposing drawer/book concepts.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/drawer_siblings`
- **Purpose:** Bitmask of CPUs sharing CPU0’s drawer.
- **Important data:** `...000000ff` (CPUs 0-7).
- **Dependencies:** Must match `drawer_siblings_list`.
- **Integration role:** Validates drawer-level mask ingestion in host CPU data tests.
- **Risks:** Mask width/format handling issues, especially on large CPU-count hosts.
- **Study notes:** Same membership as book/core sibling domains in this fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/drawer_siblings_list`
- **Purpose:** List-form drawer sibling representation.
- **Important data:** `0-7`.
- **Dependencies:** Companion to `drawer_siblings` mask.
- **Integration role:** Ensures list-based topology extraction remains consistent for drawer domain.
- **Risks:** If mask/list disagree, fixture reliability degrades.
- **Study notes:** Reinforces a single 8-CPU grouping at drawer level.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/physical_package_id`
- **Purpose:** CPU package/socket identifier for CPU0.
- **Important data:** `2`.
- **Dependencies:** Interpreted with sibling domains and other CPUs’ package IDs.
- **Integration role:** Critical for NUMA/socket-aware host capability modeling in libvirt tests.
- **Risks:** Package ID scope assumptions can differ by kernel/arch presentation.
- **Study notes:** Confirms fixture models at least package index 2 (nontrivial topology).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu0/topology/thread_siblings_list`
- **Purpose:** SMT thread sibling set for CPU0.
- **Important data:** `0-1` (2-way threading for this core).
- **Dependencies:** Should align with `core_id` and other per-CPU thread sibling files.
- **Integration role:** Validates hyperthreading/SMT topology parsing in test harness.
- **Risks:** Misread as broader core/domain sibling set; parser must distinguish fields correctly.
- **Study notes:** This is the tightest affinity domain in the provided files and key for vCPU pinning logic tests.

