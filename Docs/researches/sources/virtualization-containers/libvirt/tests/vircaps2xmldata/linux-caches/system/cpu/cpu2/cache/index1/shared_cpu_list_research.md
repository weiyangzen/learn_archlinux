# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index1/shared_cpu_list

Source group: `group-029873-60b7214f3dc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index1/id`
- **Purpose:** Test fixture leaf representing cache identifier for `cpu2/cache/index1`.
- **Important value:** `1` (cache ID as exposed by Linux sysfs for this cache object).
- **Dependencies:** Interpreted alongside sibling cache attributes (`level`, `type`, `size`, sharing fields) under the same `index1` directory.
- **Integration role:** Helps `vircaps2xmldata` tests verify stable mapping of Linux cache metadata into libvirt capabilities XML.
- **Risks:** ID semantics can vary by kernel/platform; tests may become brittle if fixture expectations assume globally consistent ID meaning.
- **Study notes:** Confirm whether libvirt treats cache `id` as opaque vs. topology-significant in XML output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index1/level`
- **Purpose:** Declares cache hierarchy level for this cache entry.
- **Important value:** `1` (L1 cache).
- **Dependencies:** Must be coherent with `type=Instruction` and `size=32K` for realistic L1I modeling.
- **Integration role:** Drives XML cache-level fields during host capability conversion tests.
- **Risks:** Level numbering is expected numeric text; parser robustness should handle formatting strictly.
- **Study notes:** Check paired `index*` entries for same CPU to ensure full L1D/L1I representation is covered in fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important value:** `2-3` (cache shared by logical CPUs 2 and 3).
- **Dependencies:** Should match `shared_cpu_map` bitmask (`0c`) and be consistent with CPU topology fixtures.
- **Integration role:** Validates libvirt’s parsing of CPU-list syntax into cache-sharing topology in XML.
- **Risks:** Range parsing edge cases (`N-M`, comma mixes) can cause silent topology errors.
- **Study notes:** Compare with other CPUs’ cache entries to ensure reciprocal sharing relationships are represented.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0c` (binary `1100`, corresponding to CPUs 2 and 3).
- **Dependencies:** Must align with `shared_cpu_list=2-3`; both are alternative kernel encodings of the same set.
- **Integration role:** Exercises bitmask parsing path in capability generation tests.
- **Risks:** Endianness/bit-order assumptions or hex-width handling can break decoding across larger CPU counts.
- **Study notes:** Verify whether test logic prefers list or map when both are present and how conflicts are handled.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index1/size`
- **Purpose:** Cache capacity fixture for this cache object.
- **Important value:** `32K`.
- **Dependencies:** Unit-suffixed string must be parsed with `K` semantics; tied to `level=1`/`type=Instruction`.
- **Integration role:** Confirms size normalization and XML emission for cache size fields.
- **Risks:** Unit parsing (`K`, `M`) and integer conversion bugs can cause wrong reported cache sizes.
- **Study notes:** Check whether output XML stores raw string, KiB-normalized number, or bytes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index1/type`
- **Purpose:** Defines cache functional type in fixture data.
- **Important value:** `Instruction` (instruction cache, typically L1I).
- **Dependencies:** Interpreted with `level` and `size`; expected enum mapping to libvirt internal cache-type representation.
- **Integration role:** Ensures correct translation of Linux textual cache type into capabilities XML type attributes/elements.
- **Risks:** Enum mapping fragility if kernel strings differ (`Instruction`, `Data`, `Unified`) or case handling is strict.
- **Study notes:** Validate test coverage for all cache type variants and mixed-type same-level caches.

