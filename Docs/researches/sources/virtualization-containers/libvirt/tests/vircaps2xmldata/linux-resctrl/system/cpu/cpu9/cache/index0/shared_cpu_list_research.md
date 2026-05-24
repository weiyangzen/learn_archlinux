# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index0/shared_cpu_list

Source group: `group-030962-c72a8ad9ac4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index0/id`
- **Purpose:** Fixture for sysfs cache metadata used by libvirt `vircaps2xmldata` tests (linux-resctrl scenario).
- **Important value:** `11` (cache ID), likely grouping this cache instance with the same physical cache object across CPUs.
- **Dependencies:** Interpreted alongside `level`, `type`, `size`, `shared_cpu_list`, and `shared_cpu_map` in the same `index0` directory.
- **Integration role:** Helps verify libvirt’s cache topology parsing and XML emission fidelity from sysfs-like input.
- **Risks:** If ID conflicts with sharing fields, tests may pass/fail for the wrong reason (topology mismatch).
- **Study notes:** Confirm whether libvirt treats cache `id` as authoritative or advisory when building cache-sharing relationships.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index0/level`
- **Purpose:** Encodes cache hierarchy depth for CPU9 cache index0 in the test fixture.
- **Important value:** `1` (L1 cache).
- **Dependencies:** Must align with `type=Data` and `size=32K` to represent a plausible L1D cache entry.
- **Integration role:** Drives expected XML fields for cache level during capability conversion.
- **Risks:** Incorrect level can distort topology (e.g., L1 vs L2 expectations) and invalidate test intent.
- **Study notes:** Check neighboring fixture CPUs/indexes to ensure L1 instruction/data split is represented consistently.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache object.
- **Important value:** `9` (cache shared only with CPU9, effectively private).
- **Dependencies:** Should match `shared_cpu_map=200` and be coherent with cache `id`.
- **Integration role:** Used to test parser handling of CPU-list formatted affinity/sharing data.
- **Risks:** Divergence from bitmap form can expose parser precedence bugs or create ambiguous expected output.
- **Study notes:** Verify test coverage for single-CPU vs multi-CPU shared lists.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index0/shared_cpu_map`
- **Purpose:** Bitmap-form CPU sharing set for the same cache entry.
- **Important value:** `200` (hex-style sysfs bitmap string; corresponds to CPU9 bit set).
- **Dependencies:** Must be equivalent to `shared_cpu_list=9`.
- **Integration role:** Validates libvirt parsing of map/bitmap representation, not just list representation.
- **Risks:** Parsing assumptions about radix/endianness/width can break topology derivation.
- **Study notes:** Good candidate for edge-case tests with wider masks and comma-separated bitmap segments.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index0/size`
- **Purpose:** Cache capacity fixture value for CPU9 index0.
- **Important value:** `32K`.
- **Dependencies:** Should align with `level=1` and `type=Data` for realistic L1D characteristics.
- **Integration role:** Ensures size string normalization/parsing in caps-to-XML transformation.
- **Risks:** Unit parsing bugs (`K` handling) may silently skew reported cache sizes.
- **Study notes:** Compare with other fixture entries for unit diversity (`K`, `M`) and conversion consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index0/type`
- **Purpose:** Declares cache kind for this index.
- **Important value:** `Data` (L1D, not instruction/unified).
- **Dependencies:** Semantically tied to `level=1` and expected sibling cache index for instruction cache (if present elsewhere).
- **Integration role:** Influences emitted cache type in libvirt capabilities XML and topology semantics.
- **Risks:** Wrong type can misrepresent CPU capabilities and break consumers expecting data/instruction distinctions.
- **Study notes:** Confirm whether parser is case-sensitive and whether fixture suite includes `Instruction` and `Unified` variants.

