# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu18/topology/thread_siblings_list

Source group: `group-030128-ce84177a9b59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose**: Sysfs-style CPU mask snapshot for `cpu18` cluster membership in a libvirt `vircaps2xmldata` AMD topology fixture.
- **Important value**: `00040000,00040000` (hex cpumask) matches CPUs `18,50`.
- **Dependencies/Integration**: Should align with `cluster_cpus_list`, `core_cpus`, and `thread_siblings` for this SMT pair.
- **Risks/Study notes**: Mask parsing (word order/endianness) is easy to misread; tests depend on exact text formatting.

### `cluster_cpus_list`
- **Purpose**: Human-readable list form of `cluster_cpus`.
- **Important value**: `18,50` indicates two logical CPUs grouped in one cluster-like unit.
- **Dependencies/Integration**: Cross-check target for mask/list conversion logic in libvirt topology ingestion.
- **Risks/Study notes**: Any mismatch vs `cluster_cpus` would indicate fixture inconsistency or parser bug.

### `cluster_id`
- **Purpose**: Cluster identifier exposed for `cpu18`.
- **Important value**: `65535` (commonly used as sentinel/unsupported value in Linux topology exports).
- **Dependencies/Integration**: Consumers must tolerate non-normal IDs and not assume dense numbering.
- **Risks/Study notes**: Treating `65535` as a real cluster can produce bogus topology grouping.

### `core_cpus`
- **Purpose**: Hex cpumask for CPUs in the same core as `cpu18`.
- **Important value**: `00040000,00040000` => same pair `18,50`.
- **Dependencies/Integration**: Should match `core_cpus_list` and `thread_siblings` in SMT topology.
- **Risks/Study notes**: Reinforces that fixture models a 2-thread core; parser should not collapse distinct fields.

### `core_cpus_list`
- **Purpose**: List-format representation of `core_cpus`.
- **Important value**: `18,50`.
- **Dependencies/Integration**: Used to validate consistency between list and mask representations.
- **Risks/Study notes**: Parsing commas/ranges must be shared and stable across similar sysfs files.

### `core_id`
- **Purpose**: Core index for `cpu18` within package topology.
- **Important value**: `2`.
- **Dependencies/Integration**: Interpreted together with `physical_package_id=1` and sibling masks.
- **Risks/Study notes**: Core IDs are package-local, not globally unique.

### `core_siblings`
- **Purpose**: Package-level sibling cpumask for `cpu18`.
- **Important value**: `ffff0000,ffff0000` => CPUs `16-31,48-63`.
- **Dependencies/Integration**: Should mirror `package_cpus`; drives package/NUMA-like grouping in capability conversion.
- **Risks/Study notes**: Large masks test multi-word mask parsing and range expansion correctness.

### `core_siblings_list`
- **Purpose**: List form of `core_siblings`.
- **Important value**: `16-31,48-63`.
- **Dependencies/Integration**: Sanity anchor for cpumask parser output in tests.
- **Risks/Study notes**: Off-by-one/range parsing bugs would distort package width.

### `die_cpus`
- **Purpose**: Die-local cpumask for `cpu18`.
- **Important value**: `000f0000,000f0000` => CPUs `16-19,48-51`.
- **Dependencies/Integration**: Must align with `die_cpus_list` and `die_id=4`.
- **Risks/Study notes**: Distinguishing die scope from package/core scope is critical in topology modeling.

### `die_cpus_list`
- **Purpose**: List representation of die membership.
- **Important value**: `16-19,48-51`.
- **Dependencies/Integration**: Used by fixtures to verify die granularity extraction.
- **Risks/Study notes**: Helps detect accidental reuse of package mask where die mask is expected.

### `die_id`
- **Purpose**: Die identifier for `cpu18`.
- **Important value**: `4`.
- **Dependencies/Integration**: Combined with `physical_package_id` for hierarchical placement.
- **Risks/Study notes**: IDs may be sparse/non-zero-based; code should not normalize blindly.

### `package_cpus`
- **Purpose**: Package cpumask for `cpu18`.
- **Important value**: `ffff0000,ffff0000`.
- **Dependencies/Integration**: Matches `core_siblings`, confirming package-wide sibling set in this fixture.
- **Risks/Study notes**: Duplication across files is intentional in Linux exports; avoid treating as inconsistency.

### `package_cpus_list`
- **Purpose**: List form of package cpumask.
- **Important value**: `16-31,48-63`.
- **Dependencies/Integration**: Verifies package scope expansion logic in test conversion pipeline.
- **Risks/Study notes**: Any divergence from `core_siblings_list` here would be suspicious for this dataset.

### `physical_package_id`
- **Purpose**: Socket/package ID containing `cpu18`.
- **Important value**: `1`.
- **Dependencies/Integration**: Top-level grouping key for CPU placement in generated capabilities XML.
- **Risks/Study notes**: Must be handled as integer label, not assumed contiguous from zero across all fixtures.

### `ppin`
- **Purpose**: Processor/package identifier string from topology sysfs snapshot.
- **Important value**: `0x2b63d75919c401b`.
- **Dependencies/Integration**: Mostly metadata; may be ignored/redacted by some tooling depending on support/privacy.
- **Risks/Study notes**: PPIN availability is platform/security-policy dependent; tests should not over-assume presence elsewhere.

### `thread_siblings`
- **Purpose**: SMT thread sibling mask for `cpu18`.
- **Important value**: `00040000,00040000` => CPUs `18,50`.
- **Dependencies/Integration**: Should be consistent with `thread_siblings_list`, `core_cpus`, and `cluster_cpus`.
- **Risks/Study notes**: Critical for correct threads-per-core detection.

### `thread_siblings_list`
- **Purpose**: Human-readable SMT sibling list.
- **Important value**: `18,50`.
- **Dependencies/Integration**: Directly validates sibling mapping used by libvirt capability generation tests.
- **Risks/Study notes**: If parser mishandles this, guest pinning/topology exposure can be wrong even if other masks parse correctly.

