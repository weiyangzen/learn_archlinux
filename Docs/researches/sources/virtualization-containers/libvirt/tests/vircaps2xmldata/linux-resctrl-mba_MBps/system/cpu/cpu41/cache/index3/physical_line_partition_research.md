# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/physical_line_partition

Source group: `group-030784-5735638e3b4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache metadata used by libvirt capability parsing tests.
- **Important config/symbol:** `64` (bytes per cache line).
- **Dependencies/integration:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry parsing.
- **Risks:** Unit confusion (bytes vs KB) can cause wrong derived cache size checks.
- **Study note:** `64B` is typical for x86 L3; good anchor for fixture realism.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/id`
- **Purpose:** Identifies cache instance in sysfs fixture.
- **Important config/symbol:** `1` (cache ID).
- **Dependencies/integration:** Should be consistent across CPUs sharing the same last-level cache.
- **Risks:** If mismatched across sibling CPUs, topology grouping logic in tests may become ambiguous.
- **Study note:** Treat as grouping key, not cache level.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this index.
- **Important config/symbol:** `3` (L3 / LLC).
- **Dependencies/integration:** Works with `type=Unified` and shared CPU mask/list to model LLC topology.
- **Risks:** Wrong level value would invalidate assumptions in capability XML generation.
- **Study note:** `index3` name is directory index, while `level` is the semantic hierarchy.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/number_of_sets`
- **Purpose:** Cache geometry component in fixture.
- **Important config/symbol:** `32768` sets.
- **Dependencies/integration:** Combines with line size and associativity for size consistency.
- **Risks:** Large integer parsing bugs (or overflow in smaller types) could break computed-size logic.
- **Study note:** With other fields, it matches `30720K` exactly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/physical_line_partition`
- **Purpose:** Sysfs cache partition factor fixture.
- **Important config/symbol:** `1` (no extra partition multiplier).
- **Dependencies/integration:** Part of standard Linux cache size formula inputs.
- **Risks:** Often ignored in simplistic parsers; harmless here but important for correctness generally.
- **Study note:** Value `1` keeps geometry straightforward.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important config/symbol:** `1,3,5,...,47` (24 logical CPUs, odd-numbered set).
- **Dependencies/integration:** Should align with `shared_cpu_map`; drives cache-sharing topology in generated capabilities.
- **Risks:** Parser handling of long comma lists and ordering assumptions.
- **Study note:** Pattern suggests one SMT/thread class or one socket subset in fixture topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbol:** `aaaa,aaaaaaaa`.
- **Dependencies/integration:** Alternative to `shared_cpu_list`; parsers may accept one or both representations.
- **Risks:** Endianness/bit-order interpretation mistakes are common when converting maps to lists.
- **Study note:** Hex `a` pattern (`1010`) matches odd-CPU sharing pattern from `shared_cpu_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/size`
- **Purpose:** Declared cache capacity in fixture.
- **Important config/symbol:** `30720K`.
- **Dependencies/integration:** Cross-check target for geometry fields.
- **Risks:** `K` suffix parsing differences (KiB vs KB assumptions) can cause subtle test failures.
- **Study note:** `64 * 32768 * 15 = 31,457,280 bytes = 30,720 KiB`, internally consistent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/type`
- **Purpose:** Cache type classification for fixture.
- **Important config/symbol:** `Unified`.
- **Dependencies/integration:** Affects capability output semantics versus `Data`/`Instruction` cache types.
- **Risks:** Case-sensitive string matching in parsers.
- **Study note:** Expected for modern L3/LLC representation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important config/symbol:** Empty content.
- **Dependencies/integration:** Usually non-essential for libvirt CPU cache capability extraction.
- **Risks:** Parsers that assume non-empty files may fail on realistic empty fixtures.
- **Study note:** Good edge-case coverage for robust file-reading logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/cache/index3/ways_of_associativity`
- **Purpose:** Associativity component of cache geometry.
- **Important config/symbol:** `15` ways.
- **Dependencies/integration:** Used with line size/sets/partition to verify `size`.
- **Risks:** Non-power-of-two associativity can expose assumptions in parser/validator code.
- **Study note:** Value is atypical but valid for fixtures and useful for catching hardcoded expectations.

