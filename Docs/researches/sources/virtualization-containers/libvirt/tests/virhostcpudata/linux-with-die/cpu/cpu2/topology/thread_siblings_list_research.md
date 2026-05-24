# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/thread_siblings_list

Source group: `group-032186-923e13251a50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/core_cpus`
- **Purpose:** Hex CPU mask for CPUs in the same core as `cpu2`.
- **Important value:** `004` (bit 2 set) => only logical CPU 2 is in this core.
- **Dependencies:** Must match `core_cpus_list` and `thread_siblings` views for this fixture.
- **Integration role:** Exercises libvirt parsing of sysfs hex cpumasks for per-core membership.
- **Risks / study notes:** Leading-zero hex formatting can break fragile parsers; mask/list consistency is critical.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/core_cpus_list`
- **Purpose:** List-form equivalent of `core_cpus`.
- **Important value:** `2`.
- **Dependencies:** Should be semantically identical to hex `004`.
- **Integration role:** Validates list-format topology parsing path in tests.
- **Risks / study notes:** Divergence from `core_cpus` would indicate fixture corruption or parser mismatch.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/core_id`
- **Purpose:** Core identifier for `cpu2` within package topology.
- **Important value:** `0`.
- **Dependencies:** Interpreted alongside `die_id` and sibling masks.
- **Integration role:** Lets tests verify ID-based grouping logic, not only mask parsing.
- **Risks / study notes:** `core_id` is not globally unique without package/die context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/core_siblings`
- **Purpose:** Hex mask of CPUs sharing the same physical package (kernel “core siblings” domain).
- **Important value:** `03f` => CPUs `0-5`.
- **Dependencies:** Must align with `core_siblings_list` and `package_cpus`.
- **Integration role:** Tests broad sibling-domain decoding for socket/package scope.
- **Risks / study notes:** Terminology can be confusing; in Linux this often maps to package-level sibling set.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/core_siblings_list`
- **Purpose:** List-form representation of `core_siblings`.
- **Important value:** `0-5`.
- **Dependencies:** Equivalent to hex `03f`.
- **Integration role:** Confirms parser parity between list and mask forms for package sibling domain.
- **Risks / study notes:** Range parsing (`0-5`) is a common edge case in cpulist readers.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/die_cpus`
- **Purpose:** Hex mask of CPUs in the same die as `cpu2`.
- **Important value:** `00c` => CPUs `2-3`.
- **Dependencies:** Should match `die_cpus_list`; interpreted with `die_id`.
- **Integration role:** Core fixture signal for “with-die” topology support in libvirt tests.
- **Risks / study notes:** Die-awareness is newer than package/core fields; parsers may have backward-compat assumptions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/die_cpus_list`
- **Purpose:** List-form equivalent of `die_cpus`.
- **Important value:** `2-3`.
- **Dependencies:** Must map exactly to hex `00c`.
- **Integration role:** Verifies die-level list parsing and cross-check logic.
- **Risks / study notes:** Incorrect list/mask synchronization would invalidate die topology assertions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/die_id`
- **Purpose:** Die identifier for `cpu2`.
- **Important value:** `1`.
- **Dependencies:** Combined with package ID and die CPU masks for full placement.
- **Integration role:** Enables tests to confirm die partitioning within one package.
- **Risks / study notes:** `die_id` scope is package-local; treating it as machine-global would be wrong.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/package_cpus`
- **Purpose:** Hex mask of CPUs in the same physical package/socket.
- **Important value:** `03f` => CPUs `0-5`.
- **Dependencies:** Should align with `package_cpus_list` and package ID.
- **Integration role:** Baseline package-domain topology used by host CPU discovery tests.
- **Risks / study notes:** Same value as `core_siblings` here; tests should not assume they always differ.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/package_cpus_list`
- **Purpose:** List-form equivalent of `package_cpus`.
- **Important value:** `0-5`.
- **Dependencies:** Equivalent to hex `03f`.
- **Integration role:** Confirms package cpulist parsing behavior.
- **Risks / study notes:** Large systems may produce multi-range lists; this fixture is a simple single-range case.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/physical_package_id`
- **Purpose:** Socket/package ID for `cpu2`.
- **Important value:** `0`.
- **Dependencies:** Interpreted with `package_cpus` and `die_id`.
- **Integration role:** Anchors CPU-to-socket mapping in test expectations.
- **Risks / study notes:** Package ID reuse across NUMA/board contexts can confuse simplistic grouping logic.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/thread_siblings`
- **Purpose:** Hex mask of SMT thread siblings for `cpu2`.
- **Important value:** `004` => only CPU 2.
- **Dependencies:** Must match `thread_siblings_list`; consistent with `core_cpus` in non-SMT fixture.
- **Integration role:** Tests thread-level sibling detection where SMT appears disabled/absent.
- **Risks / study notes:** Code must not assume multiple thread siblings exist.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu2/topology/thread_siblings_list`
- **Purpose:** List-form equivalent of `thread_siblings`.
- **Important value:** `2`.
- **Dependencies:** Equivalent to hex `004`.
- **Integration role:** Validates single-CPU thread sibling list parsing path.
- **Risks / study notes:** Single-element lists are important edge cases for normalization logic.

