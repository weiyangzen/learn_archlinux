# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu8/topology/thread_siblings_list

Source group: `group-031202-11a734855906`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu8/topology/core_id`
- **Purpose:** Test fixture value mirroring Linux sysfs `core_id` for logical CPU `8`.
- **Important symbol/config:** `2047` (intentionally large core ID).
- **Dependencies:** Consumed by libvirt host-CPU topology parsing tests that read synthetic sysfs trees.
- **Integration role:** Helps validate that parser logic handles high numeric topology IDs without truncation/sign issues.
- **Risks:** Incorrect integer width assumptions (`int16`, signed parsing bugs) could mis-map cores.
- **Study notes:** Check consistency with `thread_siblings_list` (`8-9`) to confirm CPU8 is one SMT thread of core `2047`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu8/topology/core_siblings_list`
- **Purpose:** Fixture for CPU package-level sibling mask/list in sysfs format.
- **Important symbol/config:** `8-15` (CPU8 shares package with logical CPUs 8 through 15).
- **Dependencies:** Range-list parsing code (CPU set/list parser) in host topology discovery path.
- **Integration role:** Verifies parsing of compact range syntax and package grouping for high-ID scenarios.
- **Risks:** Off-by-one or range parser bugs can break NUMA/package topology modeling.
- **Study notes:** Cross-check with `physical_package_id=6143`; all CPUs in this list should typically share that package ID.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu8/topology/physical_package_id`
- **Purpose:** Fixture for socket/package identifier for CPU8.
- **Important symbol/config:** `6143` (very high package ID).
- **Dependencies:** Host CPU topology ingestion and package grouping logic in tests.
- **Integration role:** Exercises robustness against large package IDs, not just dense low-numbered sockets.
- **Risks:** Assumptions that package IDs are small/contiguous may cause bad indexing or allocation sizing.
- **Study notes:** Pair with `core_siblings_list=8-15` to verify package-level grouping remains coherent.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu8/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/thread sibling relationship of CPU8.
- **Important symbol/config:** `8-9` (CPU8 and CPU9 are sibling threads of same core).
- **Dependencies:** CPU-list parser and topology builder that maps thread siblings.
- **Integration role:** Confirms thread-level grouping works alongside unusually large `core_id`/`package_id`.
- **Risks:** Misparsed thread sibling sets can corrupt vCPU pinning heuristics and topology exposure.
- **Study notes:** This is the strongest local consistency anchor in the set: CPU8 should map to one sibling pair despite high absolute IDs elsewhere.

