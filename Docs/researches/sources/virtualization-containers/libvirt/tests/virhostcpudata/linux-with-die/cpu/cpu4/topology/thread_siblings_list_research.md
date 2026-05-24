# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu4/topology/thread_siblings_list

Source group: `group-032190-8f317545f03a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `core_cpus`
- **Purpose:** Hex CPU mask for CPUs in the same core as `cpu4`.
- **Important value:** `010` (bit 4 set) => only logical CPU 4 is in this core.
- **Dependencies/Integration:** Must match `core_cpus_list` (`4`) and `thread_siblings` (`010`) in this fixture.
- **Risks/Study notes:** If mask/list diverge, topology parsing tests may fail or hide parser bugs around hex-mask decoding.

### `core_cpus_list`
- **Purpose:** List-form equivalent of `core_cpus`.
- **Important value:** `4` (single-CPU core view for `cpu4`).
- **Dependencies/Integration:** Cross-checks with `core_cpus=010` and `thread_siblings_list=4`.
- **Risks/Study notes:** Good fixture signal for “no SMT sibling on this core”; useful for validating list-vs-mask normalization logic.

### `core_id`
- **Purpose:** Core index of `cpu4` within package/die namespace.
- **Important value:** `0`.
- **Dependencies/Integration:** Interpreted together with `die_id=2` and package identifiers; `core_id` may repeat across dies.
- **Risks/Study notes:** Tests must not assume global uniqueness of `core_id` across the full socket.

### `core_siblings`
- **Purpose:** Hex mask of CPUs sharing the same physical package/socket.
- **Important value:** `03f` => CPUs 0–5.
- **Dependencies/Integration:** Should align with `core_siblings_list=0-5`, `package_cpus=03f`, `package_cpus_list=0-5`.
- **Risks/Study notes:** Confirms this fixture models one package containing six logical CPUs.

### `core_siblings_list`
- **Purpose:** List-form package sibling set.
- **Important value:** `0-5`.
- **Dependencies/Integration:** Redundant consistency check against `core_siblings=03f`.
- **Risks/Study notes:** Useful for parser tests that prefer cpulist input over bitmask input.

### `die_cpus`
- **Purpose:** Hex mask of CPUs in the same die as `cpu4`.
- **Important value:** `030` => CPUs 4 and 5.
- **Dependencies/Integration:** Must match `die_cpus_list=4-5` and `die_id=2`.
- **Risks/Study notes:** Key file for validating die-aware topology support (distinct from package-level grouping).

### `die_cpus_list`
- **Purpose:** List-form die membership.
- **Important value:** `4-5`.
- **Dependencies/Integration:** Mirrors `die_cpus=030`; indicates die-local pairing for this CPU.
- **Risks/Study notes:** Helps test code paths that consume cpulist interfaces rather than hex masks.

### `die_id`
- **Purpose:** Die index containing `cpu4`.
- **Important value:** `2`.
- **Dependencies/Integration:** Interpreted with `die_cpus(4-5)` and package id `0`.
- **Risks/Study notes:** Reinforces that per-die topology exists in this fixture; consumers must handle multi-die sockets.

### `package_cpus`
- **Purpose:** Hex mask of all CPUs in the physical package of `cpu4`.
- **Important value:** `03f` => CPUs 0–5.
- **Dependencies/Integration:** Equivalent to `package_cpus_list=0-5`; consistent with `physical_package_id=0`.
- **Risks/Study notes:** If package and core-sibling scopes disagree, scheduler/pinning topology logic can break.

### `package_cpus_list`
- **Purpose:** List-form package CPU set.
- **Important value:** `0-5`.
- **Dependencies/Integration:** Must agree with `package_cpus=03f` and package-level sibling files.
- **Risks/Study notes:** Good baseline for validating socket-wide CPU enumeration in host capability tests.

### `physical_package_id`
- **Purpose:** Numeric socket/package identifier for `cpu4`.
- **Important value:** `0`.
- **Dependencies/Integration:** Provides package key for `package_cpus*`/`core_siblings*` sets.
- **Risks/Study notes:** Parsers must treat this as topology label, not CPU count or node id.

### `thread_siblings`
- **Purpose:** Hex mask of hyperthread siblings for `cpu4`.
- **Important value:** `010` => only CPU 4.
- **Dependencies/Integration:** Matches `thread_siblings_list=4` and core-local files (`core_cpus*`).
- **Risks/Study notes:** Indicates single-thread-per-core behavior for this core in fixture; useful edge case vs SMT-enabled hosts.

### `thread_siblings_list`
- **Purpose:** List-form thread-sibling set.
- **Important value:** `4`.
- **Dependencies/Integration:** Equivalent to `thread_siblings=010`; should stay consistent with `core_cpus_list`.
- **Risks/Study notes:** Important for testing pinning logic that expects sibling expansion but receives singleton sets.

