# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/thread_siblings_list

Source group: `group-032178-8a7ebd3e0d34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/core_cpus`
- **Purpose:** Fixture for Linux sysfs `core_cpus` for `cpu0` in libvirt host-CPU-data tests.
- **Important value:** `001` (hex cpumask) => only CPU 0 is in this core.
- **Dependencies:** Parsed with other topology files (`core_id`, `thread_siblings*`, `package_*`, `die_*`) and kernel cpumask semantics.
- **Integration role:** Validates libvirt handling of hex cpumasks for per-core membership.
- **Risks / study notes:** Hex width is small and zero-padded; parser must not misread formatting.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/core_cpus_list`
- **Purpose:** List-form counterpart of `core_cpus`.
- **Important value:** `0` (same information as cpumask).
- **Dependencies:** Must stay consistent with `core_cpus`.
- **Integration role:** Exercises list parsing path vs hex-mask parsing path.
- **Risks / study notes:** Any mismatch with `core_cpus` would indicate fixture inconsistency or parser ambiguity handling.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/core_id`
- **Purpose:** Core index for `cpu0`.
- **Important value:** `0`.
- **Dependencies:** Correlates with `core_cpus*` grouping.
- **Integration role:** Confirms core labeling for topology construction.
- **Risks / study notes:** Core IDs are package-local in Linux; consumers must not assume global uniqueness across sockets.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/core_siblings`
- **Purpose:** Sysfs cpumask of CPUs sharing the same package/socket as `cpu0`.
- **Important value:** `03f` => CPUs 0–5.
- **Dependencies:** Should align with `core_siblings_list` and package-level files.
- **Integration role:** Provides package-wide sibling scope in hex form.
- **Risks / study notes:** Naming can be confusing (`core_siblings` maps to package siblings in Linux topology).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/core_siblings_list`
- **Purpose:** List-form package sibling set for `cpu0`.
- **Important value:** `0-5`.
- **Dependencies:** Must match `core_siblings` (`03f`).
- **Integration role:** Cross-check target for parser normalization from range syntax.
- **Risks / study notes:** Range parsing (`0-5`) is a common normalization path to verify.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/die_cpus`
- **Purpose:** Die-level CPU mask for `cpu0` (newer topology dimension).
- **Important value:** `003` => CPUs 0–1 on same die.
- **Dependencies:** Tied to `die_id` and `die_cpus_list`.
- **Integration role:** Ensures libvirt supports die-aware topology input.
- **Risks / study notes:** Die topology is kernel/arch dependent; tests should avoid assuming universal availability outside fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/die_cpus_list`
- **Purpose:** List-form die membership for `cpu0`.
- **Important value:** `0-1`.
- **Dependencies:** Must be consistent with `die_cpus` (`003`).
- **Integration role:** Verifies range-list handling for die scope.
- **Risks / study notes:** Important for detecting divergence between die and package boundaries.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/die_id`
- **Purpose:** Die identifier for `cpu0`.
- **Important value:** `0`.
- **Dependencies:** Interpreted alongside `die_cpus*`.
- **Integration role:** Supports constructing hierarchical socket→die→core/thread model.
- **Risks / study notes:** ID semantics are local to package; do not over-generalize across sockets.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/package_cpus`
- **Purpose:** CPUs in the same physical package as `cpu0`.
- **Important value:** `03f` => CPUs 0–5.
- **Dependencies:** Should align with `package_cpus_list`, `physical_package_id`, and package-related siblings.
- **Integration role:** Confirms package-level mask ingestion in die-enabled fixture.
- **Risks / study notes:** Potential overlap/redundancy with `core_siblings*` requires careful semantic mapping in code.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/package_cpus_list`
- **Purpose:** List-form package membership for `cpu0`.
- **Important value:** `0-5`.
- **Dependencies:** Must match `package_cpus` (`03f`).
- **Integration role:** Validates parser consistency across list and hex inputs.
- **Risks / study notes:** Useful fixture for normalization tests and round-trip checks.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/physical_package_id`
- **Purpose:** Physical socket/package ID of `cpu0`.
- **Important value:** `0`.
- **Dependencies:** Interacts with `package_cpus*` and sibling scopes.
- **Integration role:** Anchors package grouping in topology model.
- **Risks / study notes:** ID origin is kernel sysfs; consumers must handle multi-socket hosts where IDs may be sparse/non-contiguous.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/thread_siblings`
- **Purpose:** SMT thread sibling cpumask for `cpu0`.
- **Important value:** `001` => only CPU 0 (no SMT sibling exposed here).
- **Dependencies:** Must align with `thread_siblings_list` and core membership.
- **Integration role:** Tests non-hyperthreaded (or single-thread core) case in mask format.
- **Risks / study notes:** Distinguishes “single-thread core” from parser failure to detect additional bits.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu0/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set for `cpu0`.
- **Important value:** `0`.
- **Dependencies:** Must match `thread_siblings` (`001`).
- **Integration role:** Confirms list parsing for thread-level topology.
- **Risks / study notes:** Minimal singleton case is a useful edge input for list parser correctness.

