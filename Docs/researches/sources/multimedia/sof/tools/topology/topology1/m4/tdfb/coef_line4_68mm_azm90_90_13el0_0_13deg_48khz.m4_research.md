# Research: sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_68mm_azm90_90_13el0_0_13deg_48khz.m4

Source group: `group-026185-9dce1803d510`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_28mm_azm90_90_13el0_0_13deg_48khz.m4`

- **Purpose**: Large precomputed TDFB (time-domain filter-bank / beamformer) private-blob for a **4-mic line array, 28 mm geometry**, azimuth/elevation scenario encoded in filename, at **48 kHz**.
- **Important symbols/config**:
  - `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)` wraps the payload.
  - Blob begins with `0x53 0x4f 0x46` (“SOF” signature).
  - Header length field appears as `0x25c4` (large table), with many repeated coefficient blocks.
  - Repeated control tuples at tail (e.g., mapping/lookup-like entries) indicate runtime parameter tables in addition to FIR/IIR taps.
- **Dependencies**:
  - Requires macro definitions for `CONTROLBYTES_PRIV` and `DEF_TDFB_PRIV` from surrounding SOF topology m4 framework.
  - Consumed by SOF topology compiler + firmware component expecting this exact binary layout.
- **Integration role**: Direction-specific 48 kHz coefficient pack used when this beamforming preset is selected in topology.
- **Risks**:
  - Opaque byte blob: manual edits are high-risk.
  - Geometry/rate mismatch (using with wrong array spacing or sample rate) can degrade spatial response badly.
  - Duplicated/repeated blocks make accidental truncation/offset errors hard to detect visually.
- **Study notes**:
  - Filename is the main semantic key (array spacing + look direction + rate).
  - Best handled as generated artifact; regenerate from source toolchain rather than hand-patching bytes.
  - Verify with blob-size consistency checks and runtime acoustic validation.

---

## `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_28mm_pm0_30_90deg_16khz.m4`

- **Purpose**: 16 kHz TDFB coefficient blob for **line4 / 28 mm** array, with look-angle preset encoded as `pm0_30_90deg`.
- **Important symbols/config**:
  - Same wrapper: `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)`.
  - SOF signature present.
  - Header size appears `0x0f54` (mid-sized dataset).
  - Multiple repeated coefficient sections (likely symmetric/paired channels or reused branches).
- **Dependencies**: Same SOF m4 macro/ABI dependencies as above; must align with firmware parser format.
- **Integration role**: Direction preset for 16 kHz pipeline variant.
- **Risks**:
  - Wrong-rate deployment (16 kHz blob in 48 kHz chain) invalidates filter behavior.
  - High duplication can hide copy/paste mistakes.
- **Study notes**:
  - This file and the 48 kHz sibling are structurally similar but not interchangeable.
  - Tail table entries likely bind coefficient sets to internal steering IDs.

---

## `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_28mm_pm0_30_90deg_48khz.m4`

- **Purpose**: 48 kHz variant of the same **28 mm pm0_30_90deg** beamforming preset.
- **Important symbols/config**:
  - Same macro wrapper/signature.
  - Same apparent size marker (`0x0f54`) as its 16 kHz counterpart, but coefficients differ.
  - Repeated block patterns indicate multi-stage filter/steering table structure.
- **Dependencies**: SOF topology/m4 + TDFB firmware ABI.
- **Integration role**: Selected for 48 kHz stream path under same directional preset family.
- **Risks**:
  - Naming-based confusion with 16 kHz sibling.
  - Silent regressions possible if bytes change but topology still compiles.
- **Study notes**:
  - Keep strict rate-specific pairing in topology includes.
  - Prefer binary diff + acoustic regression tests when updating.

---

## `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_28mm_pm90deg_16khz.m4`

- **Purpose**: Compact 16 kHz TDFB preset for **28 mm, pm90deg** direction.
- **Important symbols/config**:
  - `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)`, SOF magic present.
  - Size marker `0x0514` (smaller, fewer coefficient blocks than broader presets).
  - Includes terminal routing/lookup-style table entries, but shorter than pm0_30 variants.
- **Dependencies**: Same topology macro layer and firmware interpretation contract.
- **Integration role**: Narrower/simpler preset for 90° steering case at 16 kHz.
- **Risks**:
  - Small blob may be easier to mis-assume as generic/default; it is still direction-specific.
  - Any byte-level corruption can break parser alignment.
- **Study notes**:
  - Good candidate for quick parser sanity tests due to small size.
  - Cross-check against `pm90deg_48khz` for rate-specific deltas.

---

## `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_28mm_pm90deg_48khz.m4`

- **Purpose**: 48 kHz counterpart of `pm90deg` for 28 mm line4 geometry.
- **Important symbols/config**:
  - Same wrapper/signature and same apparent compact size (`0x0514`).
  - Coefficient bytes differ from 16 kHz version despite similar layout.
- **Dependencies**: Same SOF build/runtime chain.
- **Integration role**: 48 kHz steering preset in pm90 direction class.
- **Risks**:
  - Layout similarity with 16 kHz file increases accidental substitution risk.
- **Study notes**:
  - Treat filename as binding contract: geometry + direction + sample rate.
  - Maintain rate-explicit include logic in topology definitions.

---

## `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_68mm_azm90_90_13el0_0_13deg_16khz.m4`

- **Purpose**: Larger directional preset for **68 mm spacing** line4 array at **16 kHz**, azimuth/elevation encoded in filename.
- **Important symbols/config**:
  - Standard wrapper and SOF signature.
  - Size marker `0x1a64` (substantially larger than 28 mm pm90/pm0 compact sets).
  - Contains many staged coefficient tables plus terminal mapping/control entries.
- **Dependencies**:
  - Same m4/SOF ABI dependencies.
  - Additional semantic dependency: must match **68 mm physical microphone geometry**.
- **Integration role**: Geometry-specific beamformer table for 16 kHz with this look direction.
- **Risks**:
  - Using 68 mm set on 28 mm hardware (or vice versa) will mis-steer/null poorly.
  - Large blob increases maintenance burden and review difficulty.
- **Study notes**:
  - Geometry token (`68mm`) is as critical as sample rate token.
  - Validate with spatial-response measurements when updating.

---

## `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_68mm_azm90_90_13el0_0_13deg_48khz.m4`

- **Purpose**: 48 kHz high-detail directional preset for **68 mm line4** geometry.
- **Important symbols/config**:
  - `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)` with SOF header.
  - Very large size marker `0x32c4` (largest in this group), indicating dense multi-table coefficient content.
  - Extensive repeated sections and terminal control tables, consistent with complex steering/filter-bank definition.
- **Dependencies**: Same build/runtime ABI plus strict geometry/rate matching.
- **Integration role**: Primary 48 kHz directional beamforming data for 68 mm array in this angle preset.
- **Risks**:
  - Highest risk for unnoticed corruption/truncation due to sheer blob length.
  - Any parser-ABI change upstream can invalidate all embedded offsets.
- **Study notes**:
  - Strongly prefer generator-based provenance and checksum/version tracking.
  - Add automated checks: expected byte count, SOF magic, and known trailer pattern presence.

