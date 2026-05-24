# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/topology/thread_siblings_list

Source group: `group-030617-ebf1e1417e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose:** Hex CPU mask for CPUs in `cpu2`’s cluster in the Linux sysfs topology fixture.
- **Important data:** `0000,04000004` corresponds to the same pair seen in list form (`2,26`).
- **Dependencies / integration role:** Consumed with `cluster_cpus_list` by libvirt test code validating mask/list parsing and topology-to-capabilities conversion.
- **Risks / study notes:** Mask parsing must handle comma-separated 32-bit chunks correctly; endian/bit-order mistakes can desync from list form.

### `cluster_cpus_list`
- **Purpose:** Human-readable CPU list for `cpu2`’s cluster membership.
- **Important data:** `2,26` indicates a 2-CPU cluster set for this fixture.
- **Dependencies / integration role:** Cross-check companion to `cluster_cpus`; used by tests to ensure list and bitmap representations are equivalent.
- **Risks / study notes:** Parsers must preserve sparse/non-contiguous IDs and not assume sequential ranges.

### `cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu2`.
- **Important data:** `12`.
- **Dependencies / integration role:** Topology ID used with cluster membership files; helps verify hierarchical CPU topology export.
- **Risks / study notes:** IDs are topology-local labels, not counts; code should avoid assuming zero-based dense numbering.

### `core_cpus`
- **Purpose:** Hex mask of logical CPUs in `cpu2`’s core.
- **Important data:** `0000,04000004` (same set as `2,26`).
- **Dependencies / integration role:** Paired with `core_cpus_list`/`thread_siblings*`; supports SMT/core topology interpretation in capability generation.
- **Risks / study notes:** Equality with thread sibling data here implies SMT pair mapping; code must tolerate architectures where this differs.

### `core_cpus_list`
- **Purpose:** List form of core CPU membership for `cpu2`.
- **Important data:** `2,26`.
- **Dependencies / integration role:** Used alongside `core_cpus` for parser consistency checks.
- **Risks / study notes:** Avoid assumptions that core lists always have size 1 or 2 across platforms.

### `core_id`
- **Purpose:** Core identifier for `cpu2`.
- **Important data:** `6`.
- **Dependencies / integration role:** Correlates with core sibling masks/lists in topology modeling.
- **Risks / study notes:** IDs may repeat across packages/dies; must be interpreted in full topology context.

### `core_siblings`
- **Purpose:** Hex mask of CPUs sharing package-level sibling relation with `cpu2`.
- **Important data:** `5555,55555555` maps to many even-numbered CPUs.
- **Dependencies / integration role:** Paired with `core_siblings_list`; drives socket/package topology in vircaps2xml tests.
- **Risks / study notes:** Non-trivial mask pattern is useful for catching bitmask parsing bugs.

### `core_siblings_list`
- **Purpose:** List form of package-level sibling CPUs for `cpu2`.
- **Important data:** `0,2,4,...,46` (even CPUs only in fixture).
- **Dependencies / integration role:** Canonical readable reference for `core_siblings` mask validation.
- **Risks / study notes:** Fixture appears filtered/subset-like; consumers must not infer missing odd CPUs as invalid topology universally.

### `die_cpus`
- **Purpose:** Hex mask of CPUs in the same die as `cpu2`.
- **Important data:** `5555,55555555` (same set as core/package siblings in this fixture).
- **Dependencies / integration role:** Used with `die_cpus_list` and `die_id` for die-level topology support checks.
- **Risks / study notes:** Equality with package/core sibling sets is fixture-specific; production systems may differ.

### `die_cpus_list`
- **Purpose:** List representation of die CPU membership.
- **Important data:** `0,2,4,...,46`.
- **Dependencies / integration role:** Confirms expected decoded content of `die_cpus`.
- **Risks / study notes:** Parsers should handle long comma lists efficiently and consistently with bitmap decoding.

### `die_id`
- **Purpose:** Die identifier for `cpu2`.
- **Important data:** `0`.
- **Dependencies / integration role:** Combined with die CPU masks/lists to define die hierarchy in test capability XML generation.
- **Risks / study notes:** `0` is valid and common; code must not treat it as “unset”.

### `package_cpus`
- **Purpose:** Hex mask of CPUs in the same physical package/socket.
- **Important data:** `5555,55555555`.
- **Dependencies / integration role:** Socket-level topology input for vircaps2xml test transformations.
- **Risks / study notes:** Since this equals die/core-sibling masks here, tests may not detect bugs that only appear when levels diverge.

### `package_cpus_list`
- **Purpose:** List form of package CPU membership.
- **Important data:** `0,2,4,...,46`.
- **Dependencies / integration role:** Readable counterpart for validating `package_cpus` decoding.
- **Risks / study notes:** Should be validated against mask at load time to catch fixture drift.

### `physical_package_id`
- **Purpose:** Physical package (socket) ID for `cpu2`.
- **Important data:** `0`.
- **Dependencies / integration role:** Key scalar used with `package_cpus*` for package topology modeling.
- **Risks / study notes:** Must not be conflated with NUMA node or die ID, even when values match.

### `thread_siblings`
- **Purpose:** Hex mask of SMT/thread siblings for `cpu2`.
- **Important data:** `0000,04000004` => sibling set `2,26`.
- **Dependencies / integration role:** Core SMT relationship input used by capability and CPU topology validation paths.
- **Risks / study notes:** Thread sibling semantics are architecture-dependent; tests should avoid x86-only assumptions in generic code.

### `thread_siblings_list`
- **Purpose:** List form of SMT siblings for `cpu2`.
- **Important data:** `2,26`.
- **Dependencies / integration role:** Cross-check against `thread_siblings`; used by parser and topology consistency tests.
- **Risks / study notes:** Critical for detecting mismatches between mask parser and list parser implementations.

