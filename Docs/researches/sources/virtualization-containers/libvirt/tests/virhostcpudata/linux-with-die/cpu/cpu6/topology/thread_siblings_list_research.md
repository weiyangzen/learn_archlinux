# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/thread_siblings_list

Source group: `group-032194-49ffc1ce3d26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/core_cpus`
- **Purpose:** Sysfs-style CPU mask for CPUs in the same core as logical CPU 6.
- **Important symbol/value:** `040` (hex mask; bit 6 set).
- **Dependencies:** Must match `core_cpus_list` (`6`) and `thread_siblings*` for a single-thread core view.
- **Integration role:** Input fixture for libvirt host CPU topology parsing tests.
- **Risks:** Mask/list mismatch would hide parser bugs or create false failures.
- **Study notes:** Compare mask decoding logic against Linux cpumap formatting expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/core_cpus_list`
- **Purpose:** Human-readable list form of `core_cpus`.
- **Important symbol/value:** `6`.
- **Dependencies:** Must be equivalent to mask `040`.
- **Integration role:** Lets tests validate both list and bitmap parsing paths.
- **Risks:** If only one representation is consumed in code, divergence can go unnoticed.
- **Study notes:** Good sanity anchor for bitmask interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/core_id`
- **Purpose:** Core index of CPU 6 within its package/die topology.
- **Important symbol/value:** `0`.
- **Dependencies:** Interpreted alongside sibling/core/package files, not standalone.
- **Integration role:** Used by topology model construction in tests.
- **Risks:** Core IDs are local identifiers; wrong assumptions about global uniqueness can break grouping.
- **Study notes:** Verify how libvirt scopes `core_id` (per package/die vs global).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/core_siblings`
- **Purpose:** CPU mask for cores sharing the same physical package context as CPU 6.
- **Important symbol/value:** `fc0` (hex mask; CPUs 6–11).
- **Dependencies:** Must align with `core_siblings_list` and `package_cpus*`.
- **Integration role:** Tests socket/package sibling grouping behavior.
- **Risks:** Ambiguity between “core siblings” and “thread siblings” can cause parser mapping mistakes.
- **Study notes:** Cross-check naming semantics used in libvirt against Linux sysfs docs.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important symbol/value:** `6-11`.
- **Dependencies:** Equivalent to mask `fc0`.
- **Integration role:** Supports readable validation of package-level sibling set.
- **Risks:** Range parsing edge cases (`a-b`) must match bitmap interpretation.
- **Study notes:** Useful for quickly verifying package span in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/die_cpus`
- **Purpose:** CPU mask for CPUs in the same die as CPU 6.
- **Important symbol/value:** `0c0` (hex mask; CPUs 6–7).
- **Dependencies:** Must match `die_cpus_list` and `die_id`.
- **Integration role:** Critical fixture signal for “with-die” topology support in tests.
- **Risks:** If die-level data is ignored/fallbacked, package-level topology may look valid but be less precise.
- **Study notes:** This is the key differentiator versus non-die fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/die_cpus_list`
- **Purpose:** List form of die-local CPU membership.
- **Important symbol/value:** `6-7`.
- **Dependencies:** Must equal mask `0c0`.
- **Integration role:** Verifies parser correctness for die-level list parsing.
- **Risks:** Incorrect die boundary handling can affect NUMA/pinning heuristics upstream.
- **Study notes:** Compare with package range (`6-11`) to see die as a subset.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/die_id`
- **Purpose:** Die identifier for CPU 6.
- **Important symbol/value:** `0`.
- **Dependencies:** Meaningful only with `die_cpus*` and package IDs.
- **Integration role:** Enables tests for multi-die-aware topology modeling.
- **Risks:** Assumptions that `die_id` always exists/non-negative may break on older kernels/fixtures.
- **Study notes:** Validate fallback behavior when die files are absent in other datasets.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/package_cpus`
- **Purpose:** CPU mask for all CPUs in CPU 6’s physical package.
- **Important symbol/value:** `fc0` (CPUs 6–11).
- **Dependencies:** Must match `package_cpus_list`; here also equals `core_siblings`.
- **Integration role:** Package/socket grouping baseline for host topology tests.
- **Risks:** Equality with `core_siblings` in this fixture can mask semantic differences in parser code.
- **Study notes:** Confirm test suite has cases where these sets differ.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/package_cpus_list`
- **Purpose:** List form of package CPU set.
- **Important symbol/value:** `6-11`.
- **Dependencies:** Equivalent to `package_cpus` (`fc0`).
- **Integration role:** Supports readability and parser cross-format checks.
- **Risks:** Off-by-one range bugs can misstate socket capacity.
- **Study notes:** Acts as a direct expected value for assertions.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 6.
- **Important symbol/value:** `1`.
- **Dependencies:** Should be consistent with package membership (`6-11`) across sibling CPU dirs.
- **Integration role:** Drives socket-level grouping in constructed topology.
- **Risks:** Treating IDs as dense/zero-based may break on real hardware gaps.
- **Study notes:** Important for validating grouping key choice in libvirt internals.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/thread_siblings`
- **Purpose:** CPU mask for hyperthreads in the same core as CPU 6.
- **Important symbol/value:** `040` (only CPU 6).
- **Dependencies:** Must match `thread_siblings_list` and `core_cpus*` in this single-thread-core scenario.
- **Integration role:** Verifies thread topology parsing when SMT sibling count is 1.
- **Risks:** Code assuming at least 2 thread siblings may regress on SMT-disabled systems.
- **Study notes:** This fixture likely models non-SMT or one-thread-visible configuration.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu6/topology/thread_siblings_list`
- **Purpose:** List form of thread siblings for CPU 6.
- **Important symbol/value:** `6`.
- **Dependencies:** Equivalent to mask `040`.
- **Integration role:** Cross-check input for list-based sibling parsing.
- **Risks:** Parser normalization may incorrectly collapse singleton sets.
- **Study notes:** Together with `thread_siblings`, this is a minimal-case test for thread grouping.

