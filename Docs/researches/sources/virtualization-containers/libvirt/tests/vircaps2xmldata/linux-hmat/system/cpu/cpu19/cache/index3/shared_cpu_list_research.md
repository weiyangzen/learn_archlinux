# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu19/cache/index3/shared_cpu_list

Source group: `group-029963-8bc2e23d9cc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu19/cache/index3/id`
- **Purpose:** Fixture value for cache identifier of CPU 19, cache `index3`.
- **Important symbol/config:** `19` (cache ID).
- **Dependencies:** Read together with sibling cache files (`level`, `type`, `size`, `shared_cpu_list`) by the test-side capability parser.
- **Integration role:** Helps libvirt tests reconstruct cache topology from Linux-like sysfs input.
- **Risks:** If `id` is inconsistent with directory/CPU layout, expected XML topology can drift.
- **Study notes:** Check how parser treats cache `id` uniqueness/scope (per-CPU vs global).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu19/cache/index3/level`
- **Purpose:** Encodes cache hierarchy level for this cache entry.
- **Important symbol/config:** `3` (L3 cache level).
- **Dependencies:** Interpreted with `type` and `size` to classify this cache node.
- **Integration role:** Drives level-specific XML output fields in vircaps2xml test generation.
- **Risks:** Wrong level changes topology semantics (e.g., L2 vs L3) and can invalidate HMAT-related expectations.
- **Study notes:** Compare with other `index*` entries under `cpu19/cache/` for full hierarchy modeling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu19/cache/index3/shared_cpu_list`
- **Purpose:** Declares CPUs sharing this cache.
- **Important symbol/config:** `19` (only CPU 19 shares it in this fixture).
- **Dependencies:** Must align with CPU directory and cache-sharing assumptions in test expectations.
- **Integration role:** Affects inferred cache sharing topology in generated capabilities XML.
- **Risks:** Mismatch with intended shared topology (e.g., multi-core share) can cause subtle parser/expected-output divergence.
- **Study notes:** Review parser handling of list/range formats; this fixture uses the simplest single-CPU case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu19/cache/index3/size`
- **Purpose:** Provides cache capacity string for this cache entry.
- **Important symbol/config:** `16384K` (16 MiB in KiB notation).
- **Dependencies:** Parsed alongside `level` and `type`; depends on parser’s size-unit normalization rules.
- **Integration role:** Feeds cache size fields in output XML for capability comparison tests.
- **Risks:** Unit-format parsing bugs (`K` suffix handling) can produce wrong numeric size in output.
- **Study notes:** Validate whether libvirt converts to bytes/KiB internally and how rounding/units are represented in XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu19/cache/index3/type`
- **Purpose:** Specifies cache data/instruction behavior class.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Combined with `level` to define cache characteristics in topology export.
- **Integration role:** Determines cache type attribute in generated capabilities XML.
- **Risks:** Type token mismatches (`Unified` vs parser-expected enum strings) can break parsing or alter expected output.
- **Study notes:** Cross-check accepted type vocabulary (`Data`, `Instruction`, `Unified`) in vircaps parsing code/tests.

