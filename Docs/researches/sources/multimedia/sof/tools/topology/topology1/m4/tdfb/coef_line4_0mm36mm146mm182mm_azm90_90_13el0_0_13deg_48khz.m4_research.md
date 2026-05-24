# Research: sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_0mm36mm146mm182mm_azm90_90_13el0_0_13deg_48khz.m4

Source group: `group-026184-f2e03338235d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_68mm_azm90_90_13el0_0_13deg_16khz.m4`
- **Purpose:** TDFB bytes payload for a 2-mic line array (`68mm`) at `16kHz`, with azimuth sweep preset (`azm90_90...13deg`) and elevation `0`.
- **Important symbols/config:** `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)`, SOF ABI magic `0x53,0x4f,0x46,0x00`, payload size word `0x0b04`, recurring block length markers `0x28`, and a trailing control table-like region.
- **Dependencies:** Relies on SOF topology M4 byte-control macros and firmware-side TDFB ABI parser for `DEF_TDFB_PRIV`.
- **Integration role:** Provides the runtime coefficient blob selected by topology for this geometry/rate beamformer profile.
- **Risks:** Dense raw hex; single-byte edits can corrupt ABI structure, channel/beam indexing, or filter taps. Symmetric/repeated regions suggest directional pairing that is easy to desync.
- **Study notes:** Compare against the 48kHz sibling for same steering scheme with different resolution/tap structure.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_68mm_azm90_90_13el0_0_13deg_48khz.m4`
- **Purpose:** Same steering family as above, but for `48kHz`.
- **Important symbols/config:** Same wrapper/magic; larger payload (`0x0fe4`), longer repeated coefficient subblocks (`0x40` markers) and similar final lookup-style table.
- **Dependencies:** Same SOF bytes-control and TDFB ABI contract as 16k version.
- **Integration role:** High-rate companion preset; topology can swap by pipeline sample rate.
- **Risks:** 16k/48k mismatch is a practical failure mode (wrong blob at wrong Fs changes beam/null placement badly).
- **Study notes:** Structurally mirrors 16k file but with expanded tap data; useful baseline for understanding rate scaling.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_68mm_pm0_30_90deg_16khz.m4`
- **Purpose:** 2-mic `16kHz` preset for named PM directions (`pm0_30_90deg`) rather than dense azimuth sweep.
- **Important symbols/config:** Payload `0x07c4`; header control words differ from azm variant (notably a smaller steering-count-like field `0x03` vs `0x0d` pattern seen in azm files).
- **Dependencies:** Same `DEF_TDFB_PRIV` path and firmware ABI.
- **Integration role:** Direction-limited preset set (likely lower steering cardinality / lower runtime selection complexity).
- **Risks:** Large zero regions appear intentional; removing/normalizing them could break index mapping.
- **Study notes:** Good contrast file for “few fixed beams” vs “many azimuth bins.”

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_68mm_pm0_30_90deg_48khz.m4`
- **Purpose:** `48kHz` companion to the above PM line2 preset.
- **Important symbols/config:** Same wrapper and PM naming; header still indicates reduced steering set relative to azm family.
- **Dependencies:** Same SOF bytes-control ABI path.
- **Integration role:** 48k profile for the same PM steering concept in higher-rate pipelines.
- **Risks:** Multiple repeated blocks are easy to edit inconsistently; keep mirrored chunks aligned.
- **Study notes:** Shares many motifs with other 48k line2 blobs; differences are mostly steering-set metadata and coefficient banks.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_pass.m4`
- **Purpose:** Minimal pass/bypass-style TDFB config.
- **Important symbols/config:** Very small payload (`0x0028`), no large FIR banks, only compact control words.
- **Dependencies:** Still uses `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)` and must satisfy SOF ABI header expectations.
- **Integration role:** Safe neutral profile for testing, fallback, or “beamformer disabled but graph intact” behavior.
- **Risks:** Easy to assume this is generic “empty bytes”; changing fields can still invalidate ABI.
- **Study notes:** Use as structural reference when reverse-checking required header/control minimums.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_0mm36mm146mm182mm_azm90_90_13el0_0_13deg_16khz.m4`
- **Purpose:** 4-mic non-uniform linear geometry (`0/36/146/182mm`) azimuth sweep profile at `16kHz`.
- **Important symbols/config:** Payload `0x1584`; control words differ from line2 (4-channel class), recurring `0x28` coefficient blocks, and long mirrored directional banks.
- **Dependencies:** Same `DEF_TDFB_PRIV` ABI plus topology selection logic that matches this exact geometry.
- **Integration role:** Main 4-mic directional preset for 16k capture pipelines.
- **Risks:** Non-uniform spacing means coefficients are geometry-specific; reusing with other arrays is invalid even if channel count matches.
- **Study notes:** Useful file to inspect how larger arrays encode many steering points and symmetry.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_0mm36mm146mm182mm_azm90_90_13el0_0_13deg_48khz.m4`
- **Purpose:** 48kHz version of the same 4-mic non-uniform azimuth sweep profile.
- **Important symbols/config:** Much larger payload (`0x25c4`) and longer subblock markers (`0x50`) than 16k counterpart, with extended coefficient density.
- **Dependencies:** Same ABI/macro path; strict rate/geometry coupling.
- **Integration role:** High-rate production preset for this 4-mic layout.
- **Risks:** File is highly repetitive; accidental partial edits can break only some steering bins, creating hard-to-debug directional asymmetry.
- **Study notes:** Compare with 16k to see how tap budget expands with Fs while keeping naming/steering semantics.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_0mm36mm146mm182mm_pm0_30_90deg_16khz.m4`
- **Purpose:** 4-mic `16kHz` PM preset set (`0/30/90deg` naming).
- **Important symbols/config:** Payload `0x0f54`; header words indicate a reduced steering preset set versus azm files; many repeated `0x40` blocks and a compact mapping section at tail.
- **Dependencies:** Same SOF TDFB bytes ABI and topology control path.
- **Integration role:** Direction-limited 4-mic preset alternative to full azimuth sweep.
- **Risks:** Tail control/mapping table is compact but critical; index drift there can select wrong beam bank.
- **Study notes:** This is the clearest 4-mic example for “preset count metadata differs while ABI shell stays the same.”

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_0mm36mm146mm182mm_pm0_30deg_48khz.m4`
- **Purpose:** 4-mic `48kHz` PM preset with narrower naming scope (`pm0_30deg`).
- **Important symbols/config:** Payload `0x0f2c`; longer per-block marker (`0x64`) than other PM/16k variants, suggesting larger tap groups at this rate.
- **Dependencies:** Same TDFB bytes-control ABI.
- **Integration role:** 48k direction-limited preset for this geometry.
- **Risks:** Name differs (`pm0_30deg` vs `pm0_30_90deg`); wrong file selection by naming convention is a realistic integration bug.
- **Study notes:** Good candidate for checking how preset-count metadata changes with naming variants.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_28mm_azm90_90_13el0_0_13deg_16khz.m4`
- **Purpose:** 4-mic line-array azimuth sweep at `16kHz` for `28mm` spacing geometry.
- **Important symbols/config:** Payload `0x1584` (same size class as other 16k line4 azm), with distinct coefficient banks tied to this spacing and trailing steering/mapping entries.
- **Dependencies:** Same macro/ABI path; geometry-specific coefficient semantics.
- **Integration role:** Alternate 4-mic azimuth profile for a different physical array spacing.
- **Risks:** Despite similar size/shape to other line4 azm blobs, coefficients are not interchangeable across geometries.
- **Study notes:** Compare directly with `0mm36mm146mm182mm` file to isolate geometry-only impact while keeping rate and steering family constant.

