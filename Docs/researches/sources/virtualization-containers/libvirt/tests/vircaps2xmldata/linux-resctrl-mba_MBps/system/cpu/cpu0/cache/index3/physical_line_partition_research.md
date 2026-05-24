# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/cache/index3/physical_line_partition

Source group: `group-030532-b84cbddd573f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` — `.../index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute `coherency_line_size` for `cpu0` `index3` (L3).
- **Key config:** `64` bytes cache line size.
- **Dependencies/integration:** Consumed with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` when libvirt test logic reconstructs cache geometry.
- **Risks/study notes:** Unit is implicit (bytes); parsers must treat as integer and avoid locale/unit assumptions.

### `id` — `.../index3/id`
- **Purpose:** Cache instance identifier in sysfs snapshot.
- **Key config:** `0`.
- **Dependencies/integration:** Used to distinguish cache IDs when multiple LLC domains exist.
- **Risks/study notes:** ID semantics are kernel/platform-dependent; tests should not over-interpret beyond stable fixture matching.

### `level` — `.../index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Key config:** `3` (L3 / LLC).
- **Dependencies/integration:** Aligns with resctrl-related capability modeling where LLC-level controls matter.
- **Risks/study notes:** Incorrect level would misclassify cache in generated capabilities XML.

### `number_of_sets` — `.../index3/number_of_sets`
- **Purpose:** Part of cache geometry definition.
- **Key config:** `32768` sets.
- **Dependencies/integration:** Multiplies with line size, associativity, and partition to derive total cache size.
- **Risks/study notes:** Large integer parsing/path assumptions should be validated in test consumers.

### `physical_line_partition` — `.../index3/physical_line_partition`
- **Purpose:** Sysfs cache partition factor for physical line.
- **Key config:** `1`.
- **Dependencies/integration:** Included in standard Linux cache size formula.
- **Risks/study notes:** Often constant on x86; parser still must handle non-`1` on other platforms.

### `shared_cpu_list` — `.../index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Key config:** `0,2,4,...,46` (24 logical CPUs, even IDs).
- **Dependencies/integration:** Cross-check target for topology/cacheshare parsing; should correspond to `shared_cpu_map`.
- **Risks/study notes:** Format supports ranges in other systems (`0-3`); parser robustness is important.

### `shared_cpu_map` — `.../index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key config:** `5555,55555555` (hex chunks).
- **Dependencies/integration:** Alternate representation of `shared_cpu_list`; used by software preferring bit operations.
- **Risks/study notes:** Endianness/chunk-order interpretation is a common bug source; keep logic aligned with kernel sysfs format.

### `size` — `.../index3/size`
- **Purpose:** Reported total cache size string.
- **Key config:** `30720K`.
- **Dependencies/integration:** Should match computed geometry (`64 * 32768 * 15 * 1 = 30 MiB = 30720 KiB`).
- **Risks/study notes:** Suffix parsing (`K`) must be binary-kibibyte aware in tests if converted to bytes.

### `type` — `.../index3/type`
- **Purpose:** Cache data/instruction scope classification.
- **Key config:** `Unified`.
- **Dependencies/integration:** Influences emitted cache descriptors in capability XML (vs `Data`/`Instruction`).
- **Risks/study notes:** String matching should tolerate kernel-exact capitalization expectations.

### `uevent` — `.../index3/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in fixture.
- **Key config:** Empty content.
- **Dependencies/integration:** Tests presence of file path with no payload.
- **Risks/study notes:** Consumers must handle empty files gracefully without treating as missing data.

### `ways_of_associativity` — `.../index3/ways_of_associativity`
- **Purpose:** Cache associativity value.
- **Key config:** `15` ways.
- **Dependencies/integration:** Critical term in cache size/shape derivation and capability reporting.
- **Risks/study notes:** Non-power-of-two associativity here is intentional test data; avoid assumptions that ways are always powers of two.

