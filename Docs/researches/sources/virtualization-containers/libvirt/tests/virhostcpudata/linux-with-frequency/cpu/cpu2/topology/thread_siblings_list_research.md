# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/thread_siblings_list

Source group: `group-032209-9ca43351fbcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/book_id`
- **Purpose:** Test fixture value for Linux CPU topology attribute `book_id` of `cpu2`.
- **Important symbols/config:** Value is `1` (book grouping identifier).
- **Dependencies:** Consumed by libvirt host-CPU-data parsing tests reading sysfs-like topology files.
- **Integration role:** Helps validate parsing/preservation of non-core/package topology layers.
- **Risks:** `book_*` semantics are architecture-specific; misuse on non-supporting arches can cause brittle assumptions.
- **Study notes:** Should be interpreted together with `book_siblings*` for consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/book_siblings`
- **Purpose:** Fixture cpumask for CPUs in the same `book` as `cpu2`.
- **Important symbols/config:** Hex mask ends with `000000ff`, indicating CPUs `0-7`.
- **Dependencies:** Requires parser support for comma-separated kernel cpumask format.
- **Integration role:** Verifies mask decoding logic for topology-group membership.
- **Risks:** Mask-width/endianness parsing bugs can silently mis-map membership.
- **Study notes:** Cross-checks with `book_siblings_list` (`0-7`) and should match exactly.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/book_siblings_list`
- **Purpose:** Human-readable list form of `book` siblings for `cpu2`.
- **Important symbols/config:** `0-7`.
- **Dependencies:** List-range parser (`N-M`) behavior in test consumers.
- **Integration role:** Secondary representation used to validate consistent handling vs mask form.
- **Risks:** Divergence from `book_siblings` would indicate fixture or parser inconsistency.
- **Study notes:** Here it aligns with mask `...ff` (8 CPUs).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/core_id`
- **Purpose:** Fixture core identifier for `cpu2`.
- **Important symbols/config:** Value `1`.
- **Dependencies:** Core/thread mapping logic in host topology parser.
- **Integration role:** Used to group SMT threads under same core ID.
- **Risks:** Core-ID uniqueness is per package context, not globally unique.
- **Study notes:** Likely paired with `cpu3` due to `thread_siblings_list` (`2-3`).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/core_siblings_list`
- **Purpose:** CPUs sharing package-level core-sibling domain with `cpu2`.
- **Important symbols/config:** `0-7`.
- **Dependencies:** CPU list parsing and package/domain interpretation.
- **Integration role:** Confirms parser can ingest package sibling ranges.
- **Risks:** Terminology confusion (`core_siblings` often package-level) can lead to incorrect grouping.
- **Study notes:** Indicates `cpu2` is in an 8-CPU sibling domain.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/drawer_id`
- **Purpose:** Fixture value for `drawer_id` of `cpu2`.
- **Important symbols/config:** Value `4`.
- **Dependencies:** Support for extended topology levels beyond package/core/thread.
- **Integration role:** Exercises parsing of less-common topology attributes.
- **Risks:** Highly platform-specific field; assumptions may not generalize.
- **Study notes:** Should be read with `drawer_siblings*` as one domain.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/drawer_siblings`
- **Purpose:** Cpumask fixture for CPUs in same drawer as `cpu2`.
- **Important symbols/config:** Ends in `000000ff` => CPUs `0-7`.
- **Dependencies:** Same cpumask decoding path as other sibling masks.
- **Integration role:** Validates extended-domain sibling mask parsing.
- **Risks:** Parsing errors in long comma-separated masks can misclassify topology.
- **Study notes:** Must match `drawer_siblings_list` (`0-7`), which it does.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/drawer_siblings_list`
- **Purpose:** List-format drawer sibling domain for `cpu2`.
- **Important symbols/config:** `0-7`.
- **Dependencies:** Range-list parser.
- **Integration role:** Paired check against mask-format drawer sibling data.
- **Risks:** Fixture mismatch with mask would reduce test signal quality.
- **Study notes:** Consistent with mask `...ff`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/physical_package_id`
- **Purpose:** Fixture package/socket identifier for `cpu2`.
- **Important symbols/config:** Value `2`.
- **Dependencies:** Package grouping logic in topology collector.
- **Integration role:** Anchors per-package interpretation of core/thread IDs.
- **Risks:** Treating package IDs as dense/zero-based can break on real systems.
- **Study notes:** Explains why `core_siblings_list` can be broad within this package domain.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu2/topology/thread_siblings_list`
- **Purpose:** SMT thread sibling list for logical CPU `2`.
- **Important symbols/config:** `2-3` (two hardware threads on one core).
- **Dependencies:** Thread-level sibling parser and SMT topology modeling.
- **Integration role:** Critical for validating core/thread decomposition in host CPU data.
- **Risks:** If parser assumes singleton threads, SMT-aware scheduling/placement logic may degrade.
- **Study notes:** Strong consistency signal with `core_id=1` for `cpu2`; sibling `cpu3` should share that core ID in related fixtures.

