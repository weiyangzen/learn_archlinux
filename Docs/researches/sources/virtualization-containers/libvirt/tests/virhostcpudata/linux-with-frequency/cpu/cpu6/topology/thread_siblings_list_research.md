# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/thread_siblings_list

Source group: `group-032217-50e1eafcad2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/book_id`
- Purpose: Captures CPU6’s Linux topology `book_id` value (`1`) in a test fixture.
- Important symbols/config: `book_id=1` (s390-style hierarchy level above cores).
- Dependencies: Consumed with sibling/mask files under the same `topology/` directory.
- Integration role: Lets libvirt tests verify host CPU discovery preserves architecture-specific topology IDs.
- Risks/study notes: `book_*` is arch-specific; parsers must tolerate presence/absence across platforms.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/book_siblings`
- Purpose: Provides cpumask for CPUs sharing CPU6’s book.
- Important symbols/config: Hex mask ends in `000000ff` (CPUs 0-7 in same group).
- Dependencies: Should align with `book_siblings_list`.
- Integration role: Validates cpumask parsing logic (hex bitmap form).
- Risks/study notes: Mask/list mismatch is a common fixture break; bitmap width/endianness handling is critical.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/book_siblings_list`
- Purpose: Human-readable sibling list for book sharing.
- Important symbols/config: `0-7`.
- Dependencies: Must match `book_siblings` bitmap.
- Integration role: Cross-check path for parsers preferring list format over mask.
- Risks/study notes: Range parsing (`0-7`) must be normalized consistently with bitmap-derived sets.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/core_id`
- Purpose: Declares CPU6’s core identifier.
- Important symbols/config: `core_id=3`.
- Dependencies: Interpreted alongside `thread_siblings_list` and core sibling metadata.
- Integration role: Supports validation of core/thread topology assembly in host CPU data.
- Risks/study notes: `core_id` is package-local on many systems; uniqueness assumptions across sockets are unsafe.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/core_siblings_list`
- Purpose: Lists CPUs considered core siblings for CPU6.
- Important symbols/config: `0-7`.
- Dependencies: Should be coherent with package and (if present) `core_siblings` mask data.
- Integration role: Exercises logic that groups CPUs at socket/package scope.
- Risks/study notes: Naming can be confusing: Linux `core_siblings` often represents package-level siblings, not SMT siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/drawer_id`
- Purpose: Stores CPU6’s `drawer_id` in fixture data.
- Important symbols/config: `drawer_id=4`.
- Dependencies: Related to `drawer_siblings*`.
- Integration role: Ensures libvirt test coverage includes deeper IBM Z topology layers.
- Risks/study notes: Drawer/book semantics are platform-specific; generic code paths should degrade gracefully when unavailable.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/drawer_siblings`
- Purpose: Bitmap of CPUs sharing CPU6’s drawer.
- Important symbols/config: Ends with `000000ff` (same 0-7 grouping).
- Dependencies: Must match `drawer_siblings_list`.
- Integration role: Verifies parser support for drawer-level cpumasks.
- Risks/study notes: Reused masks across hierarchy levels may hide bugs unless IDs are also validated.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/drawer_siblings_list`
- Purpose: Range list representation of drawer siblings.
- Important symbols/config: `0-7`.
- Dependencies: Paired with `drawer_siblings`.
- Integration role: Provides alternate input format for same topology relation.
- Risks/study notes: Consistency checks across `book`/`drawer`/`core` lists are useful to catch fixture drift.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/physical_package_id`
- Purpose: Captures socket/package ID for CPU6.
- Important symbols/config: `physical_package_id=2`.
- Dependencies: Interacts with core IDs and sibling sets when constructing full topology.
- Integration role: Key field for host capability reporting and CPU pinning decisions in higher layers.
- Risks/study notes: Package numbering is not guaranteed contiguous; code should not assume zero-based dense IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu6/topology/thread_siblings_list`
- Purpose: SMT sibling list for CPU6.
- Important symbols/config: `6-7` indicates CPU6 and CPU7 are two threads of one core.
- Dependencies: Should be coherent with `core_id=3` and broader sibling group files.
- Integration role: Critical for validating hyperthread awareness in topology parsing and scheduling decisions.
- Risks/study notes: Incorrect SMT grouping can mislead pinning/placement logic; this file is a high-signal correctness check.

