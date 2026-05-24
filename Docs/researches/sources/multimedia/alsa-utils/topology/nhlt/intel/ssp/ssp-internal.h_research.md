# Research: sources/multimedia/alsa-utils/topology/nhlt/intel/ssp/ssp-internal.h

Source group: `group-023257-347a3cb2aa91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/ssp/ssp-debug.c`

**Purpose**
- Debug-only dump helpers for SSP/NHLT state: both parsed internal config (`ssp_prm`) and calculated vendor blobs (legacy, v1.5, v3.0).
- Compiles to no-op stubs when `NHLT_DEBUG` is not defined.

**Important symbols/config**
- `ssp_print_blob10`, `ssp_print_blob15`, `ssp_print_blob30`: print version-specific blob layouts.
- `ssp_print_calculated`: prints per-HW-config calculated blob + aux extension raw words.
- `ssp_print_internal`: prints parsed high-level SSP and aux config fields.
- Uses `ssp->ssp_count` as active index and `enabled & BIT(...)` aux flags from `ssp-internal.h`.

**Dependencies**
- Types/macros from `ssp-debug.h`, `ssp-internal.h`, `ssp-intel.h`, `intel-nhlt.h`.
- Relies on `BIT`, blob version constants, aux flag constants, and structure layout consistency.

**Integration role**
- Called at end of `ssp_calculate()` in `ssp-process.c` to aid validation of generated NHLT SSP blobs.

**Risks**
- `tr` pointer assignment bug in `ssp_print_internal`: `tr` is assigned to `tr_start` and immediately overwritten with `tr_stop`, so both START/STOP print blocks use stop data.
- `aux_blob` dump casts every 4 bytes to `uint32_t` without explicit alignment guarantees.
- Debug output volume may be large for many DAIs/HW configs.

**Study notes**
- Good map for understanding how internal parsed fields correspond to register-level blob fields across blob versions.
- Useful for tracing aux TLV enablement and serialized payload content.

---

### FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/ssp/ssp-debug.h`

**Purpose**
- Public debug API declaration for SSP NHLT path.

**Important symbols/config**
- `ssp_print_internal(struct intel_ssp_params *ssp)`
- `ssp_print_calculated(struct intel_ssp_params *ssp)`

**Dependencies**
- Includes `ssp-internal.h` for `intel_ssp_params`.

**Integration role**
- Shared interface used by `ssp-process.c`; implementation is debug/no-op gated in `ssp-debug.c`.

**Risks**
- None significant; thin declaration layer.

**Study notes**
- Debug behavior is controlled by compile-time `NHLT_DEBUG` in implementation, not here.

---

### FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/ssp/ssp-intel.h`

**Purpose**
- Defines on-wire/vendor SSP blob structures and constants for Intel NHLT SSP endpoints.

**Important symbols/config**
- Blob versions: `SSP_BLOB_VER_1_5`, `SSP_BLOB_VER_3_0`.
- Core blob structs: `ssp_intel_config_data` (legacy), `_1_5`, `_3_0` (`__attribute__((packed))`).
- Direction arrays for v3.0: `I2SIPCMC`, `I2SOPCMC`, `ssp_rx_dir`, `ssp_tx_dir`.
- Aux TLV serialization structs: `ssp_intel_aux_tlv`, `ssp_intel_*_ctl`.

**Dependencies**
- `<stdint.h>` only; used by internal/process headers and code.

**Integration role**
- Canonical binary layout consumed by blob construction in `ssp-process.c` and debug print routines.

**Risks**
- Packed structs with flexible arrays require strict size/copy discipline.
- Any layout drift breaks firmware/driver interoperability.

**Study notes**
- v1.5/v3.0 split is key: fixed header + variable `mdivr[]` + optional aux extension blob.

---

### FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/ssp/ssp-internal.h`

**Purpose**
- Internal model for parsed SSP topology parameters and extensive bitfield macro definitions used to compute register blobs.

**Important symbols/config**
- Limits: `SSP_MAX_DAIS`, `SSP_MAX_HW_CONFIG`, `SSP_TDM_MAX_SLOT_MAP_COUNT`, FIFO constants.
- Parse-state structs: `ssp_config_dai`, `ssp_config_hw`, `ssp_config_aux`, `intel_ssp_params`.
- Aux feature bits: `SSP_MN_DIVIDER_CONTROLS` … `SSP_LINK_CLK_SOURCE`.
- Format encoding masks and values: `SSP_FMT_*`.
- Register bit macros: `SSCR*`, `SSPSP*`, `SSTSA*`, `SSRSA*`, `SSIOC*`, etc.
- Quirk flags: `SSP_INTEL_QUIRK_*`.

**Dependencies**
- Includes `ssp-intel.h`; relies on generic bit helper macros (`BIT`, `MASK`, `SET_BITS`, `SET_BIT`) from broader project headers.

**Integration role**
- Central contract between topology parsing (`ssp_set_*`), blob calculation, and debug printing.

**Risks**
- Macro-heavy logic is error-prone if ported across hardware generations.
- Fixed-size arrays can overflow if caller-side validation is incomplete.
- Some comments indicate platform-specific bit differences (ACE/cAVS), implying fragile compatibility boundaries.

**Study notes**
- This header is the semantic key: understand it before reading `ssp-process.c` calculations.

---

### FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/ssp/ssp-process.c`

**Purpose**
- End-to-end SSP NHLT pipeline: ingest parsed topology params, compute SSP register/blob values, build aux TLV extension, and export finalized vendor blobs.

**Important symbols/config**
- Core calculators:
- `ssp_calculate_intern`: computes legacy register blob fields with validation.
- `ssp_calculate_intern_ext`: serializes enabled aux controls into TLV blob.
- `ssp_calculate_intern_v15` / `_v30`: derive versioned blobs from legacy-calculated state.
- Public workflow:
- `ssp_init_params`, `ssp_set_params`, `ssp_hw_set_params`, aux setters (`ssp_mn_set_params`, etc.).
- Export/query API: `ssp_get_params`, `ssp_get_hw_params`, `ssp_get_dir`, `ssp_get_vendor_blob_*`, `ssp_calculate`.
- Key validation checks:
- Clock divisibility, BCLK/MCLK constraints, slot width limits, padding bounds, format/provider/inversion legality, sample width support.

**Dependencies**
- ALSA + NHLT headers (`intel-nhlt.h`, `nhlt.h`) and local SSP headers.
- Uses many macros/constants from `ssp-internal.h`/`ssp-intel.h`.

**Integration role**
- Main implementation used by topology parser and final NHLT endpoint builder to produce SSP-specific vendor payloads.

**Risks**
- Potential indexing bug pattern: many aux setters use `hwi = ssp_hw_config_count[di]` (current count), while `ssp_hw_set_params` increments count after writing; this may target next slot rather than last configured one depending on call order.
- Bounds checks are partial:
- `ssp_node_set_params` uses `if (count > SSP_MAX_DAIS)` instead of `>=`, so `count == SSP_MAX_DAIS` can overflow `nodes[]`.
- `ssp_calculate_intern_ext` writes into fixed `aux_blob[256]` without explicit total-size cap.
- `tr->format`, `clk->start/stop`, `ext->ext_data` are OR-assigned without explicit zeroing in function scope; currently safe only if backing storage is zero-initialized and not reused unexpectedly.
- `ssp_get_params` mutates caller-provided `direction` based on quirk and current value; correctness depends on caller initialization.

**Study notes**
- The legacy blob is the computational source of truth; v1.5/v3.0 are transformation layers.
- `ssp_count` is stateful cursor for DAI assembly and increments only after `ssp_calculate()`.

---

### FILE: `sources/multimedia/alsa-utils/topology/nhlt/intel/ssp/ssp-process.h`

**Purpose**
- Public API for SSP NHLT parameter ingestion, calculation, and vendor blob retrieval.

**Important symbols/config**
- Initialization: `ssp_init_params`.
- Topology setters: `ssp_set_params`, `ssp_hw_set_params`, aux setters.
- Finalization/export: `ssp_calculate`, `ssp_get_*`, `ssp_get_vendor_blob_*`.

**Dependencies**
- Includes `<stdint.h>`; expects `struct intel_nhlt_params` definition from includers.

**Integration role**
- Interface boundary used by parser/builder code outside this directory.

**Risks**
- Prototype typo: `hannel_config` in `ssp_tr_start_set_params` / `ssp_tr_stop_set_params` declarations (implementation uses `channel_config`); not ABI-breaking but maintenance-noise.
- No explicit documentation of required setter call order, which is critical given stateful indexing in implementation.

**Study notes**
- Treat this as a state-machine API: init -> set DAI params -> add HW configs/aux -> calculate -> query/export.

