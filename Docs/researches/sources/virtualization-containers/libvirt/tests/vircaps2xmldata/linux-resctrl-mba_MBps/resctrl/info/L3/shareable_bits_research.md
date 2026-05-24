# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3/shareable_bits

Source group: `group-030522-602474638bbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3/bit_usage`
- **Purpose:** Fixture copy of kernel `resctrl` L3 bit usage state for the `resctrl-mba_MBps` scenario (`0=...;1=...` per L3 domain).
- **Important symbols/config:** Encodes per-domain way states (`X`/`S` pattern), likely diagnostic/stateful CAT metadata.
- **Dependencies:** Only present through test file-wrapping (`/sys/fs/resctrl` prefix); no direct parser use found in `virresctrl.c`.
- **Integration role:** Realism/completeness of mocked `resctrl` tree, not currently transformed into capabilities XML.
- **Risks:** Unused by current code, so format/content regressions here may go undetected.
- **Study notes:** `rg` in `src/` and tests shows no references to `bit_usage`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3/cbm_mask`
- **Purpose:** Defines available L3 cache bitmask ways (`7fff`) for CAT allocation.
- **Important symbols/config:** Parsed by `virResctrlGetCacheInfo()` (`virFileReadValueString` + `virBitmapNewString` + `virBitmapCountBits`), producing `bits=15`.
- **Dependencies:** Combined with detected L3 cache size from sysfs cache topology; in this fixture it yields cache control granularity (`30 MiB / 15 = 2 MiB`) in expected caps XML.
- **Integration role:** Core input for `<cache><bank ...><control granularity='2' ... maxAllocs='15'/>`.
- **Risks:** Invalid/changed format is fatal (`Cannot parse cbm_mask...`), and mismatched cache-size assumptions can break capability generation.
- **Study notes:** This is one of the key L3 files actively consumed by libvirt resctrl capability parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3/min_cbm_bits`
- **Purpose:** Minimum number of cache ways allowed in an allocation (`1` here).
- **Important symbols/config:** Parsed into `i_type->min_cbm_bits`.
- **Dependencies:** Used with computed granularity; code only emits a non-default minimum when `min_cbm_bits != 1`.
- **Integration role:** Affects `<control min='...'>` behavior; with value `1`, no explicit min is expected in this fixture’s cache control XML.
- **Risks:** If this value increases, allocation minima and XML output change; bad values can make requested allocations unsatisfiable.
- **Study notes:** Parsed path is mandatory once `cbm_mask` is present; missing file is treated as error.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3/num_closids`
- **Purpose:** Declares maximum L3 allocation classes (`15`).
- **Important symbols/config:** Parsed into `control.max_allocation` (`maxAllocs` in XML).
- **Dependencies:** Read early in `virResctrlGetCacheInfo()`; paired with `cbm_mask`/`min_cbm_bits` for complete control capability.
- **Integration role:** Drives `<control ... maxAllocs='15'/>` for L3 banks in `vircaps-x86_64-resctrl-mba_MBps.xml`.
- **Risks:** Missing file is warned (non-fatal) but may leave incomplete/zeroed allocation limits, reducing capability fidelity.
- **Study notes:** Same numeric limit (`15`) also appears in MB controls in this scenario (from `info/MB/num_closids`, separate file).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3/shareable_bits`
- **Purpose:** Fixture value (`6000`) for shareable L3 ways mask.
- **Important symbols/config:** Hex mask-style field from kernel resctrl ABI.
- **Dependencies:** No parser references found in current libvirt source for this field.
- **Integration role:** Currently inert for capability XML/test assertions; mainly fixture completeness.
- **Risks:** Semantics are currently ignored, so future kernel/libvirt behavior around shareable ways is not validated by this test data.
- **Study notes:** Present in some fixture variants, absent in others, reinforcing that current parser does not rely on it.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L3/sparse_masks`
- **Purpose:** Indicates whether sparse CBM masks are supported (`0` = no).
- **Important symbols/config:** Boolean-like capability knob in resctrl ABI.
- **Dependencies:** No direct reads/usages found in `virresctrl.c` or related tests.
- **Integration role:** Not reflected in generated capabilities XML at present.
- **Risks:** Potential blind spot: mask-shape constraints (contiguous vs sparse) are not modeled in current capability path.
- **Study notes:** Value differs across fixtures (e.g., AMD fixture uses `1`), but this variance is presently unconsumed by parser logic.

