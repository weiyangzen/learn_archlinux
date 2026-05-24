# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu3/topology/thread_siblings_list

Source group: `group-032211-cbcf98806ae2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu3/topology/book_id`
- **Purpose:** Fixture value for Linux CPU topology `book_id` for `cpu3`.
- **Important symbol/config:** `1` (CPU 3 belongs to book 1 in this synthetic host dataset).
- **Dependencies:** Consumed with sibling/topology files under the same `cpu3/topology` tree.
- **Integration role:** Lets libvirt tests validate parsing of architecture-specific hierarchy levels beyond core/socket.
- **Risks:** `book_id` is arch-specific; code/tests must tolerate absence on non-supporting platforms.
- **Study notes:** Correlate with `book_siblings*` to ensure ID membership is coherent.

### FILE: `.../cpu3/topology/book_siblings`
- **Purpose:** Hex CPU mask describing CPUs in the same book as `cpu3`.
- **Important symbol/config:** `...000000ff` (low 8 CPUs set).
- **Dependencies:** Should match `book_siblings_list`.
- **Integration role:** Exercises mask parsing logic (comma-separated 32-bit chunks).
- **Risks:** Endianness/chunk-order misunderstandings can produce wrong CPU sets.
- **Study notes:** Here it implies CPUs `0-7` share the same book.

### FILE: `.../cpu3/topology/book_siblings_list`
- **Purpose:** Human-readable CPU range for same-book siblings.
- **Important symbol/config:** `0-7`.
- **Dependencies:** Redundant representation of `book_siblings` mask.
- **Integration role:** Tests list-form parser and cross-consistency with mask-form parser.
- **Risks:** If list and mask diverge, tests may pass one path and fail another.
- **Study notes:** This value is consistent with mask `...ff`.

### FILE: `.../cpu3/topology/core_id`
- **Purpose:** Core identifier for `cpu3`.
- **Important symbol/config:** `1`.
- **Dependencies:** Interpreted together with `thread_siblings_list`.
- **Integration role:** Used to group SMT threads into cores in host CPU modeling.
- **Risks:** `core_id` scope can be package-local; assuming global uniqueness is unsafe.
- **Study notes:** With `thread_siblings_list=2-3`, CPU2/CPU3 likely form core 1.

### FILE: `.../cpu3/topology/core_siblings_list`
- **Purpose:** CPUs considered core siblings at package scope (Linux naming convention).
- **Important symbol/config:** `0-7`.
- **Dependencies:** Related to `physical_package_id`.
- **Integration role:** Validates that libvirt maps package-level sharing correctly.
- **Risks:** Naming is easy to misread as “same core”; in Linux it often means same package.
- **Study notes:** Same range as book/drawer siblings in this fixture.

### FILE: `.../cpu3/topology/drawer_id`
- **Purpose:** Fixture for `drawer_id` hierarchy level for `cpu3`.
- **Important symbol/config:** `4`.
- **Dependencies:** Meant to align with `drawer_siblings*`.
- **Integration role:** Tests handling of deeper topology levels (common on IBM/mainframe-like layouts).
- **Risks:** Not universally present across architectures/kernels.
- **Study notes:** Distinct numeric level from `book_id` and `physical_package_id` confirms multi-level topology.

### FILE: `.../cpu3/topology/drawer_siblings`
- **Purpose:** Hex mask of CPUs in the same drawer.
- **Important symbol/config:** `...000000ff`.
- **Dependencies:** Should match `drawer_siblings_list`.
- **Integration role:** Another mask-format input for parser robustness.
- **Risks:** Duplicate-looking masks across levels can hide parser bugs if only one level is asserted.
- **Study notes:** Indicates drawer includes CPUs `0-7` in this test dataset.

### FILE: `.../cpu3/topology/drawer_siblings_list`
- **Purpose:** Range list of drawer siblings.
- **Important symbol/config:** `0-7`.
- **Dependencies:** Text equivalent of `drawer_siblings`.
- **Integration role:** Ensures list/mask parity checks across topology levels.
- **Risks:** Incomplete validation may ignore disagreement between representations.
- **Study notes:** Matches mask and mirrors book/core-sibling ranges here.

### FILE: `.../cpu3/topology/physical_package_id`
- **Purpose:** Socket/package ID for `cpu3`.
- **Important symbol/config:** `2`.
- **Dependencies:** Context for interpreting `core_id` and `core_siblings_list`.
- **Integration role:** Core input for libvirt host CPU topology and NUMA-adjacent placement logic.
- **Risks:** Assumptions of contiguous package numbering can break on real hosts.
- **Study notes:** CPU3 is modeled as package 2 while still sharing sibling range `0-7` in this fixture.

### FILE: `.../cpu3/topology/thread_siblings_list`
- **Purpose:** SMT thread peers for `cpu3`.
- **Important symbol/config:** `2-3`.
- **Dependencies:** Should align with `core_id` grouping.
- **Integration role:** Critical for deriving threads-per-core and pinning-aware scheduling behavior in tests.
- **Risks:** Misparse of ranges can corrupt vCPU affinity/topology exposure.
- **Study notes:** Implies 2-way SMT for this core (CPUs 2 and 3).

