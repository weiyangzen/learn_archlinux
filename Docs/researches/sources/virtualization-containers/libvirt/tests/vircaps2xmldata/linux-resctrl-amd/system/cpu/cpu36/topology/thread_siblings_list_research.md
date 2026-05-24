# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu36/topology/thread_siblings_list

Source group: `group-030268-7ded39ad8f7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose:** Sysfs-style CPU mask fixture for `cpu36` cluster membership in libvirt `vircaps2xml` AMD test data.
- **Important symbols/config:** `00000010,00000010` (hex cpumask form).
- **Dependencies/integration:** Should match `cluster_cpus_list`; consumed by topology parsing logic during capability generation tests.
- **Risks/study notes:** Mask parsing is comma-separated multiword; easy place for bit-order/word-order bugs.

### `cluster_cpus_list`
- **Purpose:** Human-readable list-form of the same cluster membership.
- **Important symbols/config:** `4,36`.
- **Dependencies/integration:** Must be consistent with `cluster_cpus`; used to validate parser handling of list syntax.
- **Risks/study notes:** Cross-check indicates sibling CPUs across two numbering regions (likely SMT pair representation in fixture).

### `cluster_id`
- **Purpose:** Cluster identifier for this logical CPU in topology fixture.
- **Important symbols/config:** `65535`.
- **Dependencies/integration:** Works with cluster membership files above.
- **Risks/study notes:** `65535` is commonly a sentinel-like value; test likely checks behavior when cluster ID is effectively “not meaningful/unspecified”.

### `core_cpus`
- **Purpose:** Core membership mask for `cpu36`.
- **Important symbols/config:** `00000010,00000010`.
- **Dependencies/integration:** Should align with `core_cpus_list` and `thread_siblings*` in this dataset.
- **Risks/study notes:** Same value as cluster/thread masks in this fixture; parser must not assume these files differ semantically.

### `core_cpus_list`
- **Purpose:** List-form core membership.
- **Important symbols/config:** `4,36`.
- **Dependencies/integration:** Paired with `core_cpus`; contributes to core/thread topology reconstruction.
- **Risks/study notes:** Consistency across all paired mask/list files is central to fixture correctness.

### `core_id`
- **Purpose:** Core numeric ID for the logical CPU.
- **Important symbols/config:** `16`.
- **Dependencies/integration:** Interpreted alongside `thread_siblings*` to group SMT threads.
- **Risks/study notes:** Core ID is not equal to CPU index; tests parser logic that must not conflate them.

### `core_siblings`
- **Purpose:** Package-level sibling mask (Linux `core_siblings` semantics).
- **Important symbols/config:** `0000ffff,0000ffff`.
- **Dependencies/integration:** Should match `core_siblings_list` and package files.
- **Risks/study notes:** Large mask checks broader-scope grouping vs per-core grouping.

### `core_siblings_list`
- **Purpose:** List-form package-level siblings.
- **Important symbols/config:** `0-15,32-47`.
- **Dependencies/integration:** Must mirror `core_siblings`; used by parser for full package peer set.
- **Risks/study notes:** Discontiguous ranges exercise range parser behavior.

### `die_cpus`
- **Purpose:** Die membership mask for `cpu36`.
- **Important symbols/config:** `000000f0,000000f0`.
- **Dependencies/integration:** Pairs with `die_cpus_list` and `die_id`.
- **Risks/study notes:** Intermediate-scope grouping (between core and package) is important for modern AMD topology modeling.

### `die_cpus_list`
- **Purpose:** List-form die membership.
- **Important symbols/config:** `4-7,36-39`.
- **Dependencies/integration:** Must equal `die_cpus` semantics.
- **Risks/study notes:** Range parsing plus split regions tests robust cpuset normalization.

### `die_id`
- **Purpose:** Die identifier.
- **Important symbols/config:** `2`.
- **Dependencies/integration:** Interpreted with `die_cpus*` for die-level topology output.
- **Risks/study notes:** Nonzero die ID helps ensure parser isn’t hardcoded to single-die assumptions.

### `package_cpus`
- **Purpose:** Package membership mask.
- **Important symbols/config:** `0000ffff,0000ffff`.
- **Dependencies/integration:** Mirrors package scope used in capability XML generation.
- **Risks/study notes:** Same value as `core_siblings` here; code should rely on file semantics, not uniqueness of values.

### `package_cpus_list`
- **Purpose:** List-form package membership.
- **Important symbols/config:** `0-15,32-47`.
- **Dependencies/integration:** Paired with `package_cpus`; expected to match package/core-sibling scope in this fixture.
- **Risks/study notes:** Equality with `core_siblings_list` reflects kernel topology conventions on this synthetic setup.

### `physical_package_id`
- **Purpose:** Socket/package ID.
- **Important symbols/config:** `0`.
- **Dependencies/integration:** Combined with package masks/lists to place CPU in socket topology.
- **Risks/study notes:** Single-package fixture value; complementary files provide the meaningful spread.

### `ppin`
- **Purpose:** Processor-internal identifier fixture entry.
- **Important symbols/config:** `0x2b63d75919c4014`.
- **Dependencies/integration:** Included in per-CPU topology directory; may be read or ignored depending on build/runtime support.
- **Risks/study notes:** PPIN-like values can be sensitive in real captures; for fixtures, stability matters more than realism.

### `thread_siblings`
- **Purpose:** SMT thread sibling mask for `cpu36`.
- **Important symbols/config:** `00000010,00000010`.
- **Dependencies/integration:** Should align with `thread_siblings_list` and usually with `core_cpus*` in SMT systems.
- **Risks/study notes:** Correct SMT pairing is critical for vCPU pinning and topology exposure logic.

### `thread_siblings_list`
- **Purpose:** List-form SMT sibling set.
- **Important symbols/config:** `4,36`.
- **Dependencies/integration:** Paired with `thread_siblings`; contributes to core/thread mapping in generated capabilities.
- **Risks/study notes:** This fixture strongly implies 2-thread SMT pairing across CPU IDs; useful for validating non-contiguous sibling handling.

