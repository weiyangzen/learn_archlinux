# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/physical_line_partition

Source group: `group-030614-39f2bcc7820b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for cache line size of `cpu2/cache/index1`.
- **Important config/symbol:** `64` bytes per line.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry validation.
- **Integration role:** Input to libvirt capability parsing tests (sysfs-to-XML path).
- **Risks:** Unit confusion (bytes vs bits) would corrupt derived cache sizing.
- **Study notes:** With current fixture, this matches typical L1I line size assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/id`
- **Purpose:** Cache instance identifier in sysfs snapshot.
- **Important config/symbol:** `6`.
- **Dependencies:** Related to kernel cache indexing/identification conventions; consumed alongside `level` and `type`.
- **Integration role:** Helps parser preserve per-cache identity in generated capabilities.
- **Risks:** ID semantics are platform-specific; tests should avoid over-assuming global meaning.
- **Study notes:** Treat as opaque identifier in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config/symbol:** `1` (L1 cache).
- **Dependencies:** Must align with `type=Instruction` and `size=32K` for realistic topology.
- **Integration role:** Drives XML/cache topology level fields.
- **Risks:** Wrong level would misrepresent cache hierarchy in capabilities output.
- **Study notes:** Confirms this fixture models an L1 instruction cache.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/number_of_sets`
- **Purpose:** Cache set count for geometry.
- **Important config/symbol:** `64` sets.
- **Dependencies:** Coupled with line size and associativity; expected size = sets × ways × line × partition.
- **Integration role:** Used by parser or validation logic for cache detail reporting.
- **Risks:** Inconsistent geometry across files can make fixture internally invalid.
- **Study notes:** Current values are internally consistent with `32K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/physical_line_partition`
- **Purpose:** Physical line partition factor.
- **Important config/symbol:** `1`.
- **Dependencies:** Multiplies into total cache-size calculation with sets/ways/line size.
- **Integration role:** Part of full cache geometry surface exposed by sysfs.
- **Risks:** Non-1 values are rare and easy for parsers to mishandle if untested.
- **Study notes:** Here it is neutral (`1`), simplifying size consistency checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important config/symbol:** `2,26`.
- **Dependencies:** Should correspond to bitmask in `shared_cpu_map`.
- **Integration role:** Lets capability logic model cache sharing across SMT siblings/paired CPUs.
- **Risks:** List/map mismatch can reveal parser bugs or bad fixture data.
- **Study notes:** Indicates this cache is shared by CPUs 2 and 26.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbol:** `0000,04000004`.
- **Dependencies:** Must encode same CPUs as `shared_cpu_list` (`2,26`).
- **Integration role:** Machine-parseable source for CPU-sharing topology.
- **Risks:** Endianness/format parsing errors are common with comma-separated hex masks.
- **Study notes:** Good target for parser tests that reconcile list vs map representations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/size`
- **Purpose:** Total cache capacity string.
- **Important config/symbol:** `32K`.
- **Dependencies:** Should match derived geometry from sets/ways/line/partition.
- **Integration role:** Directly mapped into capabilities output and often user-visible.
- **Risks:** Parser must handle unit suffixes (`K`) correctly.
- **Study notes:** Derived size check passes: `64 * 8 * 64 * 1 = 32768` bytes (`32K`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/type`
- **Purpose:** Cache functional type.
- **Important config/symbol:** `Instruction`.
- **Dependencies:** Interpreted with `level` and sharing fields to classify cache node.
- **Integration role:** Distinguishes I-cache vs D-cache/unified in generated topology.
- **Risks:** String normalization/case sensitivity can break parsing in strict code paths.
- **Study notes:** Confirms `index1` in this fixture is L1I, not data/unified.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file.
- **Important config/symbol:** Empty content.
- **Dependencies:** Generally optional for cache parsing in this test context.
- **Integration role:** Ensures parser tolerates empty sysfs files where not required.
- **Risks:** Code that assumes non-empty uevent data could fail unexpectedly.
- **Study notes:** Valuable negative/robustness fixture signal.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index1/ways_of_associativity`
- **Purpose:** Cache associativity width.
- **Important config/symbol:** `8` ways.
- **Dependencies:** Combines with sets and line size to define total capacity and behavior profile.
- **Integration role:** Exported cache-detail attribute in capabilities transformation.
- **Risks:** Misread as fully-associative sentinel on some platforms if parser logic is simplistic.
- **Study notes:** In this fixture it is a concrete numeric associativity consistent with `32K` geometry.

