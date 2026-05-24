# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/thread_siblings_list

Source group: `group-030645-5cfc246b9b55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/cluster_cpus`
- **Purpose:** Hex CPU mask for CPUs in `cpu23`’s cluster.
- **Important symbols/config:** `8000,00800000` (multiword cpumask format).
- **Dependencies:** Should match `cluster_cpus_list` (`23,47`).
- **Integration role:** Input fixture for libvirt capability/topology parsing in `vircaps2xmldata`.
- **Risks:** Mask-word ordering bugs can mis-map CPUs if parser assumes wrong endian/group order.
- **Study notes:** Validate mask↔list conversion against kernel cpumask conventions used by libvirt tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the same cluster scope as `cluster_cpus`.
- **Important symbols/config:** `23,47`.
- **Dependencies:** Must be consistent with `cluster_cpus`, `core_cpus_list`, `thread_siblings_list`.
- **Integration role:** Gives deterministic textual topology input for parsers preferring list form.
- **Risks:** Any drift from corresponding hex mask causes fixture inconsistency.
- **Study notes:** Treat as canonical cross-check target for mask fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu23`.
- **Important symbols/config:** `140`.
- **Dependencies:** Related to cluster membership files, but not derivable from mask alone.
- **Integration role:** Exercises ID parsing/serialization paths in capability generation.
- **Risks:** Assumptions that IDs are small/contiguous can break on values like `140`.
- **Study notes:** Keep parser tolerant of arbitrary integer IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/core_cpus`
- **Purpose:** Hex mask for CPUs sharing the same core as `cpu23`.
- **Important symbols/config:** `8000,00800000`.
- **Dependencies:** Mirrors `core_cpus_list` and aligns with `thread_siblings`.
- **Integration role:** Provides SMT/core grouping fixture data.
- **Risks:** Misinterpreting this as package-level mask would collapse topology granularity.
- **Study notes:** Here, “core peers” appears to be a 2-CPU set (`23,47`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/core_cpus_list`
- **Purpose:** List form of CPUs in `cpu23` core.
- **Important symbols/config:** `23,47`.
- **Dependencies:** Must equal semantics of `core_cpus` mask.
- **Integration role:** Used by tests that verify list parsing and sibling reporting.
- **Risks:** Inconsistent list/mask can hide parser regressions or create false failures.
- **Study notes:** Same pairing as thread siblings indicates two hardware threads per core in fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/core_id`
- **Purpose:** Core index/identifier for `cpu23`.
- **Important symbols/config:** `6`.
- **Dependencies:** Interpreted alongside `physical_package_id`, `die_id`, and sibling masks.
- **Integration role:** Tests topology ID extraction into libvirt capabilities.
- **Risks:** Code assuming core IDs unique globally (instead of within package/die) may mis-handle.
- **Study notes:** Keep scope assumptions explicit in downstream logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/core_siblings`
- **Purpose:** Hex mask for CPUs considered package-level core siblings.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `core_siblings_list`.
- **Integration role:** Exercises wider sibling-domain parsing beyond immediate core/thread pair.
- **Risks:** Patterned masks can expose off-by-one and bit-order bugs.
- **Study notes:** This mask corresponds to odd CPUs listed in companion file.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/core_siblings_list`
- **Purpose:** List form of package-level core siblings.
- **Important symbols/config:** `1,3,5,...,47` (odd CPUs).
- **Dependencies:** Should be equivalent to `core_siblings` mask and align with die/package masks.
- **Integration role:** Validates list parsing for large sibling sets.
- **Risks:** Parser bugs in range/comma handling become visible with long explicit lists.
- **Study notes:** Useful fixture for testing non-contiguous sibling membership.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/die_cpus`
- **Purpose:** Hex mask of CPUs in the same die as `cpu23`.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `die_cpus_list`; equals package/core-siblings mask in this fixture.
- **Integration role:** Tests die-level topology extraction.
- **Risks:** If code expects die mask to differ from package mask, this case checks that assumption.
- **Study notes:** Fixture intentionally reuses same domain membership across multiple levels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/die_cpus_list`
- **Purpose:** List version of die membership.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Equivalent to `die_cpus`.
- **Integration role:** Supports cross-validation of mask/list parsing at die scope.
- **Risks:** Long list parsing errors can distort die topology in generated capabilities.
- **Study notes:** Compare directly with `package_cpus_list` for expected equality in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/die_id`
- **Purpose:** Die identifier containing `cpu23`.
- **Important symbols/config:** `1`.
- **Dependencies:** Interacts with `physical_package_id` and die membership masks.
- **Integration role:** Verifies die ID ingestion in capability modeling.
- **Risks:** Hardcoded zero-based assumptions can fail on non-zero IDs like this.
- **Study notes:** Keep ID parsing generic; do not infer cardinality from ID value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/package_cpus`
- **Purpose:** Hex mask of CPUs in same physical package/socket.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `package_cpus_list`.
- **Integration role:** Package-level topology fixture for vircaps conversion tests.
- **Risks:** Incorrect package grouping impacts NUMA/scheduling capability output.
- **Study notes:** Here package scope equals die/core-siblings scope by design.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/package_cpus_list`
- **Purpose:** List form of package CPU membership.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Equivalent to `package_cpus`.
- **Integration role:** Ensures list-based package parsing stays consistent with mask-based parsing.
- **Risks:** Any mismatch with mask file undermines test fixture validity.
- **Study notes:** Useful for parser regression tests involving large explicit cpulists.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/physical_package_id`
- **Purpose:** Physical package/socket ID for `cpu23`.
- **Important symbols/config:** `1`.
- **Dependencies:** Should be coherent with `package_cpus*` membership files.
- **Integration role:** Feeds socket/package metadata in libvirt capabilities.
- **Risks:** Code assuming single-socket (`0`) environments may mis-handle this fixture.
- **Study notes:** Distinguish package ID from die/core IDs in downstream models.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/thread_siblings`
- **Purpose:** Hex mask of SMT thread siblings for `cpu23`.
- **Important symbols/config:** `8000,00800000`.
- **Dependencies:** Must match `thread_siblings_list`; aligns with `core_cpus`.
- **Integration role:** Critical for hyperthread topology representation in generated caps.
- **Risks:** Misread sibling masks can cause incorrect vCPU pinning/topology exposure.
- **Study notes:** Two-bit mask indicates a 2-thread sibling set in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu23/topology/thread_siblings_list`
- **Purpose:** List form of thread siblings.
- **Important symbols/config:** `23,47`.
- **Dependencies:** Equivalent to `thread_siblings` and consistent with `core_cpus_list`.
- **Integration role:** Textual sibling fixture for parsers/tests.
- **Risks:** If list and mask diverge, test outcomes become ambiguous (parser vs fixture bug).
- **Study notes:** This file is a key sanity check when validating CPU23 SMT relationships.

