# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/cpus_list

Source group: `group-030038-6f3a3422320d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/cpus`
- **Purpose:** Fixture for resctrl CPU mask discovery in libvirt `vircaps2xml` tests (AMD scenario).
- **Important symbols/config:** `ffffffff,ffffffff` is a 64-bit CPU bitmap split in two 32-bit hex groups; effectively CPUs 0–63 enabled.
- **Dependencies:** Consumed by test code that emulates/parses Linux `resctrl` filesystem files.
- **Integration role:** Must agree with `cpus_list` so capabilities output is internally consistent.
- **Risks:** Bitmap/list mismatch would produce misleading capability parsing behavior.
- **Study notes:** This file and `cpus_list` are a paired consistency check.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/cpus_list`
- **Purpose:** Human-readable CPU range counterpart to `cpus` bitmap.
- **Important symbols/config:** `0-63` indicates a contiguous 64-CPU allocation.
- **Dependencies:** Same parser/harness path as `cpus`; likely validated together.
- **Integration role:** Helps verify both bitmap and range parsing paths in test coverage.
- **Risks:** If only one of `cpus`/`cpus_list` changes, tests may assert wrong topology assumptions.
- **Study notes:** Current value is consistent with `ffffffff,ffffffff`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/mode`
- **Purpose:** Captures resctrl operating mode for the fixture.
- **Important symbols/config:** `shareable` indicates non-exclusive allocation semantics.
- **Dependencies:** Mode parsing logic in libvirt capability generation.
- **Integration role:** Influences how resource allocation capabilities are represented in generated XML.
- **Risks:** Mode strings are enum-like; typo or unsupported value can break parse paths.
- **Study notes:** Keep aligned with expected kernel-mode vocabulary used by the test parser.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/schemata`
- **Purpose:** Fixture for parsed resctrl allocation schemata per resource/domain.
- **Important symbols/config:**  
  `SMBA` and `MB` domains `0,2,4,...,14` each set to `2048`; `L3` same domains set to `ffff`.
- **Dependencies:** Relies on parser supporting multi-line, per-resource domain/value pairs.
- **Integration role:** Exercises translation of bandwidth/cache control data into capabilities.
- **Risks:** Domain IDs must stay consistent with `size`; formatting/spacing changes may affect strict text parsing in tests.
- **Study notes:** Values look intentionally uniform across domains to isolate parser behavior from policy complexity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/size`
- **Purpose:** Provides capacity/size context for resources listed in `schemata`.
- **Important symbols/config:**  
  `SMBA`/`MB` domains set to `2048`; `L3` domains set to `16777216` (16 MiB).
- **Dependencies:** Parsed alongside `schemata` to derive resource limits and granularity.
- **Integration role:** Completes capability modeling by pairing allocation setting with actual resource size.
- **Risks:** Inconsistent domains or resource names vs `schemata` can create partial/invalid modeled capabilities.
- **Study notes:** Domain set exactly matches `schemata`, which is a key fixture integrity property.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/tasks`
- **Purpose:** Represents task assignments in resctrl group.
- **Important symbols/config:** Empty file (no task PIDs listed).
- **Dependencies:** Parser must handle empty content gracefully.
- **Integration role:** Ensures capability conversion path does not require active tasks to parse resource metadata.
- **Risks:** Code paths that assume at least one task could regress on this fixture.
- **Study notes:** Useful edge case fixture for “configured resources, no attached tasks.”

