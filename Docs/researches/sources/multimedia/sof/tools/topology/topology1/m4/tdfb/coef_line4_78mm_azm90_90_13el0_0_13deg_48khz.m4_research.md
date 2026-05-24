# Research: sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_78mm_azm90_90_13el0_0_13deg_48khz.m4

Source group: `group-026186-e63415299578`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_68mm_pm0_30_90deg_16khz.m4`
- **Purpose**: Encodes a full TDFB private-coefficient blob for a `line4` mic geometry at **16 kHz**, with steering/profile hinted by `68mm_pm0_30_90deg`.
- **Important symbols/config**:
  - `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)` wraps opaque DSP bytes.
  - Starts with SOF-style magic `0x53 0x4f 0x46 0x00`.
  - Header length fields are `0x0f54` (large payload), with repeated structured blocks and coefficient sections.
- **Dependencies**:
  - Consumed by SOF topology m4 expansion and later by the TDFB firmware component.
  - Depends on ABI/layout expectations of `DEF_TDFB_PRIV`.
- **Integration role**: One selectable beamforming preset among line4 variants; paired with 48 kHz sibling for rate-specific loading.
- **Risks**:
  - Opaque hex blob is hard to review; small edit mistakes can silently break runtime behavior.
  - Wrong sample-rate pairing (using 16 kHz blob at 48 kHz path) likely causes degraded beamforming.
- **Study notes**:
  - Many duplicated coefficient blocks suggest symmetric channels/branches.
  - Tail includes routing/index-like tables (repeated `0,1,2,3` patterns), useful for reverse-mapping topology expectations.

---

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_68mm_pm0_30_90deg_48khz.m4`
- **Purpose**: Same profile family as above but tuned for **48 kHz**.
- **Important symbols/config**:
  - Same wrapper/magic and same `0x0f54`-class payload size.
  - Different coefficient values and sequencing versus 16 kHz file; includes more dense high-rate tuning content.
- **Dependencies**:
  - Same SOF m4 + TDFB ABI dependency chain.
- **Integration role**: 48 kHz runtime companion preset; should be selected by sample-rate-specific topology path.
- **Risks**:
  - Copy/paste confusion between 16 kHz and 48 kHz files is a practical maintenance hazard.
  - Large repeated numeric sections make drift/regression hard to detect without tooling diffs.
- **Study notes**:
  - Structural layout mirrors the 16 kHz variant (good for automated structural validation).
  - Coefficient blocks show mirrored/reused sections, indicating reused beam branches.

---

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_78mm_azm90_90_13el0_0_13deg_16khz.m4`
- **Purpose**: Multi-angle/multi-branch TDFB preset for `line4` with `78mm` geometry at **16 kHz**; filename indicates azimuth/elevation steering set.
- **Important symbols/config**:
  - Wrapper is identical (`CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)`), but payload is much larger (`0x1da4` header size class).
  - Header contains `0x0d` where other files use smaller branch counts, matching the “13” naming cue.
  - Tail includes a clear stepped table (incremental values) that likely maps beam indices/angle steps.
- **Dependencies**:
  - Strongly dependent on TDFB interpretation of this larger multi-beam layout.
- **Integration role**: Directional beam set preset, likely selected when topology needs richer steering than simple pm0 profile.
- **Risks**:
  - Highest complexity in this group; easiest place for ABI mismatch or offset-table misalignment.
  - Filename semantics (azimuth/elevation grid) must stay consistent with whichever selector logic uses this preset.
- **Study notes**:
  - Repetition pattern is “blocky” and appears intentionally grouped per beam/branch.
  - End tables are more interpretable than raw taps; good entry point for reverse engineering.

---

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_78mm_azm90_90_13el0_0_13deg_48khz.m4`
- **Purpose**: 48 kHz counterpart of the 78 mm azimuth/elevation multi-branch preset.
- **Important symbols/config**:
  - Same format; much larger payload (`0x3604` size class), reflecting more data at high rate.
  - Preserves the multi-branch/table-heavy structure, including index/step tables at the end.
- **Dependencies**:
  - Same SOF private-bytes ABI; additionally sensitive to memory footprint due to size.
- **Integration role**: High-rate directional beam set for the same steering family as the 16 kHz version.
- **Risks**:
  - Large binary blob increases maintenance cost and diff noise.
  - Any tooling that assumes smaller coefficient blobs may fail or truncate.
- **Study notes**:
  - Good candidate for script-based parsing/validation (block sizes, branch count, table consistency).
  - Compare against the 16 kHz sibling structurally, not by raw values.

---

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_78mm_pm0_30_90deg_16khz.m4`
- **Purpose**: 16 kHz preset for `line4` / `78mm` / `pm0_30_90deg` profile.
- **Important symbols/config**:
  - Same private-bytes wrapper and `0x0f54` payload class as other pm files.
  - Contains repeated branch-like blocks plus terminal index/routing-style tables.
- **Dependencies**:
  - Same topology m4 inclusion + TDFB runtime decode.
- **Integration role**: Alternative 78 mm geometry preset distinct from 68 mm and azimuth/elevation families.
- **Risks**:
  - Geometry-specific naming must align with actual hardware mic spacing/profile selection logic.
- **Study notes**:
  - Structural parity with other `*_pm0_30_90deg_*` files suggests these can be validated via common tooling templates.

---

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_78mm_pm0_30_90deg_48khz.m4`
- **Purpose**: 48 kHz version of the 78 mm pm0 profile above.
- **Important symbols/config**:
  - Same wrapper/format and large, repeated coefficient blocks.
  - Uses similar tail metadata tables as its 16 kHz sibling.
- **Dependencies**:
  - Same ABI constraints; sample-rate binding is critical.
- **Integration role**: 48 kHz runtime preset for the 78 mm pm0 profile.
- **Risks**:
  - Incorrect rate-specific inclusion can silently degrade spatial response.
  - Hard to inspect manually due to opaque raw hex.
- **Study notes**:
  - Best reviewed with binary-aware diff/parser scripts, not line-by-line text diff.

---

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line4_pass.m4`
- **Purpose**: Minimal **pass/bypass-like** TDFB private config.
- **Important symbols/config**:
  - Tiny payload (`0x34`), same `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, ...)` envelope.
  - Contains compact channel/index style values (`1,2,3` and small power-of-two-like entries), unlike heavy coefficient blobs.
- **Dependencies**:
  - Same topology macro path, but with minimal runtime DSP data footprint.
- **Integration role**: Baseline/no-beamforming (or identity-path) option useful for fallback, debug, or neutral pipeline mode.
- **Risks**:
  - If selected unintentionally, beamforming behavior may appear “missing” while pipeline still functions.
- **Study notes**:
  - Good reference specimen for decoding header fields because content is small and less noisy.

