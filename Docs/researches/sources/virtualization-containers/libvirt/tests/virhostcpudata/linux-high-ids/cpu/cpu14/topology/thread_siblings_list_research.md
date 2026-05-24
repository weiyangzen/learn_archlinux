# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu14/topology/thread_siblings_list

Source group: `group-031186-788bf3659ccd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu14/topology/core_id`
- **Purpose:** Fixture value for Linux CPU topology (`core_id`) for logical CPU 14 in the `linux-high-ids` test dataset.
- **Important symbol/config:** `8191` (very high core ID).
- **Dependencies:** Consumed by libvirt test logic that reads/parses host CPU topology data shaped like `/sys/devices/system/cpu/.../topology/*`.
- **Integration role:** Validates that topology parsing and internal mapping handle unusually large core identifiers without truncation/overflow assumptions.
- **Risks:** Code that assumes small/contiguous core IDs may mis-map cores or fail comparisons.
- **Study notes:** High IDs are intentional stress inputs; treat IDs as opaque numeric labels, not array indexes.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu14/topology/core_siblings_list`
- **Purpose:** Fixture for `core_siblings_list` (logical CPUs sharing package-level affinity with CPU 14).
- **Important symbol/config:** `12-15` (range syntax).
- **Dependencies:** Parser for Linux sibling list formats (ranges and lists).
- **Integration role:** Ensures list/range expansion works and package-level sibling grouping is preserved in host CPU model extraction.
- **Risks:** Incorrect range parsing can under/over-count siblings and break topology-derived scheduling/placement logic.
- **Study notes:** This is package-scope sibling data, broader than thread siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu14/topology/physical_package_id`
- **Purpose:** Fixture for socket/package identifier for CPU 14.
- **Important symbol/config:** `8191` (high package ID).
- **Dependencies:** Same topology ingestion path as other `topology/*` fields; compared with sibling lists for consistency checks.
- **Integration role:** Tests that package IDs can also be high, matching high-ID stress theme across topology dimensions.
- **Risks:** Small-ID assumptions for socket IDs may cause collisions or invalid normalization.
- **Study notes:** Pairing high `physical_package_id` with high `core_id` helps detect independent-field parsing bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu14/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread sibling set for CPU 14.
- **Important symbol/config:** `14-15` (CPU 14’s thread pair/range).
- **Dependencies:** Thread-sibling list parser and logic that derives core/thread relationships.
- **Integration role:** Confirms fine-grained sibling parsing (thread scope) alongside broader `core_siblings_list`, enabling validation of hierarchy consistency.
- **Risks:** Confusing thread-scope vs package-scope lists can produce wrong topology trees.
- **Study notes:** Compare with `core_siblings_list` (`12-15`) to verify expected subset/superset relationship in tests.

