# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/physical_line_partition

Source group: `group-030613-8271152642a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache metadata consumed by `vircaps2xml` tests.
- **Important config:** `64` (bytes per cache line).
- **Dependencies / integration:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry in generated capability XML.
- **Risks / study notes:** Parser must treat this as numeric bytes; unit confusion (bytes vs bits) would break cache-size consistency checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/id`
- **Purpose:** Captures kernel-exposed cache ID for this cache index.
- **Important config:** `6`.
- **Dependencies / integration:** Used alongside `shared_cpu_list/map` to correlate shared cache instances across logical CPUs.
- **Risks / study notes:** ID stability can vary by platform/kernel; tests depending on exact ID are host-specific by design in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/level`
- **Purpose:** Indicates cache hierarchy level.
- **Important config:** `1` (L1).
- **Dependencies / integration:** Combined with `type=Data` to represent L1D in capability output.
- **Risks / study notes:** Incorrect level parsing would misclassify cache topology and downstream scheduling/feature reporting.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/number_of_sets`
- **Purpose:** Supplies set count for cache geometry.
- **Important config:** `64`.
- **Dependencies / integration:** Works with line size and associativity (`64 * 12 * 64 = 49152 bytes`) matching `48K`.
- **Risks / study notes:** Must parse as integer; any silent fallback/defaulting can hide geometry mismatches.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/physical_line_partition`
- **Purpose:** Exposes partition factor used in cache-size formula.
- **Important config:** `1`.
- **Dependencies / integration:** Included in computed size formula (`sets * ways * line_size * partition`).
- **Risks / study notes:** Many systems use `1`; parser bugs may stay latent unless fixtures include non-1 values.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important config:** `2,26`.
- **Dependencies / integration:** Cross-check target with `shared_cpu_map`; informs cache-sharing topology in XML.
- **Risks / study notes:** List-format parsing (`ranges`, commas) is error-prone; this sample is simple pair form.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config:** `0000,04000004`.
- **Dependencies / integration:** Should correspond to CPUs in `shared_cpu_list` (2 and 26), validating list/map consistency logic.
- **Risks / study notes:** Endianness/chunk-order handling is a common pitfall when converting masks to CPU IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/size`
- **Purpose:** Kernel-reported cache size string for this index.
- **Important config:** `48K`.
- **Dependencies / integration:** Should match computed geometry from sibling fields (49,152 bytes = 48 KiB).
- **Risks / study notes:** Needs robust unit parsing (`K/M` suffixes); decimal-vs-binary interpretation must stay consistent with expected XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/type`
- **Purpose:** Identifies cache function.
- **Important config:** `Data`.
- **Dependencies / integration:** Together with `level=1`, maps to L1 data cache entry in capabilities output.
- **Risks / study notes:** String enum parsing should tolerate expected kernel vocabulary (`Data`, `Instruction`, `Unified`) only.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in this fixture tree.
- **Important config:** Empty content.
- **Dependencies / integration:** Confirms parser/test path tolerates empty optional sysfs files.
- **Risks / study notes:** Code that assumes non-empty reads may fail; empty-file handling is part of fixture realism.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu2/cache/index0/ways_of_associativity`
- **Purpose:** Captures cache associativity.
- **Important config:** `12` ways.
- **Dependencies / integration:** Critical input to cache-size consistency with sets/line size/partition.
- **Risks / study notes:** Non-power-of-two associativity (12) is valid and useful for catching simplistic assumptions in parsers.

