# Research: sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-pph422i5_panasonic_a

Source group: `group-023658-e6e5d4ef9154`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `h264-conformance-frext-freh7_b`
- **Purpose:** Golden FATE reference output for one H.264 FRExt conformance stream (`freh7_b`).
- **Config/symbols:** `#tb 1/25`, `video/rawvideo`, `352x288`, `sar 0/1`; 100 frames (`0..99`), each frame size `152064`, per-frame CRC/hash in last column.
- **Dependencies/integration:** Consumed by FATE comparison logic against decoder output for the matching test target.
- **Risks/study notes:** Hash-only oracle is strict but brittle to intentional decode-path/output-format changes.

### `h264-conformance-frext-frext01_jvc_d`
- **Purpose:** Reference checksums for FRExt JVC variant `frext01`.
- **Config/symbols:** Same header pattern; 16 frames; constant size `152064`.
- **Dependencies/integration:** Paired with a specific JVC conformance bitstream + FATE rule.
- **Risks/study notes:** Short clip, so regressions outside first 16 frames are not covered.

### `h264-conformance-frext-frext02_jvc_c`
- **Purpose:** Reference for JVC variant `frext02`.
- **Config/symbols:** Same as above; 16 frames, size `152064`.
- **Dependencies/integration:** Same harness role as `frext01`.
- **Risks/study notes:** Checksum sequence is identical to `frext01_jvc_d` here; likely duplicate coverage (intentional alias or redundant vector).

### `h264-conformance-frext-frext1_panasonic_c`
- **Purpose:** Panasonic FRExt conformance reference (`frext1`).
- **Config/symbols:** 8 frames only; size `152064`.
- **Dependencies/integration:** Decoder regression oracle in FATE.
- **Risks/study notes:** Very short duration; good for quick failures, weak for long-run state bugs.

### `h264-conformance-frext-frext2_panasonic_b`
- **Purpose:** Panasonic FRExt reference (`frext2`).
- **Config/symbols:** 15 frames; `352x288`, size `152064`.
- **Dependencies/integration:** Used by FATE conformance target for this stream.
- **Risks/study notes:** Frame-count/config consistency matters; accidental trim/append would invalidate all hashes.

### `h264-conformance-frext-frext3_panasonic_d`
- **Purpose:** Panasonic FRExt reference (`frext3`).
- **Config/symbols:** 11 frames; size `152064`.
- **Dependencies/integration:** Golden output for automated decode verification.
- **Risks/study notes:** Limited sequence length; mainly tests early decode behavior.

### `h264-conformance-frext-frext4_panasonic_a`
- **Purpose:** Panasonic FRExt reference (`frext4`).
- **Config/symbols:** 10 frames; size `152064`.
- **Dependencies/integration:** FATE expected output file.
- **Risks/study notes:** Same structural caveats as other short refs.

### `h264-conformance-frext-frext_mmco4_sony_b`
- **Purpose:** Sony FRExt vector focused by name on MMCO behavior (`mmco4`).
- **Config/symbols:** 60 frames; size `152064`.
- **Dependencies/integration:** Validates decoder reference-picture management via final raw-frame hashes.
- **Risks/study notes:** Better temporal depth than short vectors, but still hash-only (no semantic diagnostics).

### `h264-conformance-frext-hcaff1_hhi_b`
- **Purpose:** HHI FRExt conformance reference (`hcaff1`).
- **Config/symbols:** 10 frames; size `152064`.
- **Dependencies/integration:** One test-point in HHI conformance subset.
- **Risks/study notes:** Small sample; likely complements related `hcafr*`/`hcamff*` files.

### `h264-conformance-frext-hcafr1_hhi_c`
- **Purpose:** HHI FRExt reference (`hcafr1`).
- **Config/symbols:** 10 frames; size `152064`.
- **Dependencies/integration:** Decoder output oracle in FATE.
- **Risks/study notes:** Designed as a variant set with other `hcafr*` names; compare together.

### `h264-conformance-frext-hcafr2_hhi_a`
- **Purpose:** HHI FRExt reference (`hcafr2`).
- **Config/symbols:** 10 frames; size `152064`.
- **Dependencies/integration:** Same conformance harness pattern.
- **Risks/study notes:** Use diff-vs-`hcafr3` to isolate variant-specific frame hash divergences.

### `h264-conformance-frext-hcafr3_hhi_a`
- **Purpose:** HHI FRExt reference (`hcafr3`).
- **Config/symbols:** 10 frames; same header/size as `hcafr2`.
- **Dependencies/integration:** Separate vector in same family.
- **Risks/study notes:** Shares some frame hashes with `hcafr2` but not all, useful for subtle mode differences.

### `h264-conformance-frext-hcafr4_hhi_a`
- **Purpose:** HHI FRExt reference (`hcafr4`).
- **Config/symbols:** 10 frames; size `152064`.
- **Dependencies/integration:** Another distinct expected-output file in HHI suite.
- **Risks/study notes:** Family-level coverage is better than any single file alone.

### `h264-conformance-frext-hcamff1_hhi_b`
- **Purpose:** HHI FRExt reference (`hcamff1`).
- **Config/symbols:** 10 frames; size `152064`.
- **Dependencies/integration:** Used by FATE to catch decode regressions on this bitstream class.
- **Risks/study notes:** Keep aligned with exact bitstream revision; hashes are content-locked.

### `h264-conformance-frext-hi422fr10_sony_b`
- **Purpose:** Sony High 4:2:2 FRExt reference (`fr10`).
- **Config/symbols:** 5 frames; size `202752` (larger than 4:2:0 refs).
- **Dependencies/integration:** Validates higher-fidelity profile decode path.
- **Risks/study notes:** Very short; mainly sanity-checks profile/pixel-format handling.

### `h264-conformance-frext-hi422fr13_sony_b`
- **Purpose:** Sony High 4:2:2 FRExt reference (`fr13`).
- **Config/symbols:** 5 frames; size `405504` (double `fr10` file’s frame bytes).
- **Dependencies/integration:** Exercises another precision/packing path.
- **Risks/study notes:** Large frame payload relative to other 352x288 refs hints format sensitivity.

### `h264-conformance-frext-hi422fr1_sony_a`
- **Purpose:** Sony High 4:2:2 reference (`fr1`).
- **Config/symbols:** 5 frames; size `202752`.
- **Dependencies/integration:** Companion to other `hi422fr*` vectors.
- **Risks/study notes:** Use as cross-check with `fr10`/`fr6`/`fr13` when pixel-format regressions appear.

### `h264-conformance-frext-hi422fr6_sony_a`
- **Purpose:** Sony High 4:2:2 reference (`fr6`).
- **Config/symbols:** 5 frames; size `405504`.
- **Dependencies/integration:** Part of 4:2:2 FRExt profile coverage.
- **Risks/study notes:** Distinguish decode bugs from format-conversion bugs before updating hashes.

### `h264-conformance-frext-hpca_brcm_c`
- **Purpose:** Broadcom FRExt reference (`hpca`), long-run conformance vector.
- **Config/symbols:** 300 frames (`0..299`), size `152064`.
- **Dependencies/integration:** Heavy regression anchor for long temporal behavior.
- **Risks/study notes:** High maintenance cost if output semantics intentionally change; very sensitive oracle.

### `h264-conformance-frext-hpcadq_brcm_b`
- **Purpose:** Broadcom variant (`hpcadq`) reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Separate FATE target for same family.
- **Risks/study notes:** Hash sequence matches `hpcalq_brcm_b` in this dataset; check for intended duplication.

### `h264-conformance-frext-hpcafl_bcrm_c`
- **Purpose:** Broadcom/BRCM FRExt reference (`hpcafl`).
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Long-sequence oracle for this profile/mode.
- **Risks/study notes:** Filename token uses `bcrm` (not `brcm`); possible naming inconsistency to track.

### `h264-conformance-frext-hpcaflnl_bcrm_c`
- **Purpose:** `hpcafl` non-linear/variant by name (`...flnl`) reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Additional long-vector differential against `hpcafl`.
- **Risks/study notes:** Also uses `bcrm` token; naming typo risk in tooling/scripts.

### `h264-conformance-frext-hpcalq_brcm_b`
- **Purpose:** Broadcom variant (`hpcalq`) reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Independent FATE check target.
- **Risks/study notes:** Content appears identical to `hpcadq_brcm_b`; verify redundancy intent.

### `h264-conformance-frext-hpcamapalq_bcrm_b`
- **Purpose:** Broadcom variant (`hpcamapalq`) reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Long-form conformance checksum baseline.
- **Risks/study notes:** Good stress for stateful decode paths; expensive to regenerate/validate manually.

### `h264-conformance-frext-hpcamolq_brcm_b`
- **Purpose:** Broadcom variant (`hpcamolq`) reference.
- **Config/symbols:** 100 frames; size `152064`.
- **Dependencies/integration:** Mid-length FATE oracle.
- **Risks/study notes:** Shorter than other `hpca*` vectors; balances coverage/runtime.

### `h264-conformance-frext-hpcanl_brcm_c`
- **Purpose:** Broadcom variant (`hpcanl`) reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Long-sequence verification target.
- **Risks/study notes:** Hash sequence matches `hpcvnl_brcm_a` here, indicating mirrored test content.

### `h264-conformance-frext-hpcaq2lq_brcm_b`
- **Purpose:** Broadcom variant (`hpcaq2lq`) reference.
- **Config/symbols:** 100 frames; size `152064`.
- **Dependencies/integration:** Distinct stream variant in same family.
- **Risks/study notes:** Useful for quantizer/quality-mode regressions (inferred from name only).

### `h264-conformance-frext-hpcv_brcm_a`
- **Purpose:** Broadcom `hpcv` reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Long-vector expected output.
- **Risks/study notes:** Checksum sequence is identical to `hpca_brcm_c` in this manifest.

### `h264-conformance-frext-hpcvfl_bcrm_a`
- **Purpose:** Broadcom `hpcvfl` reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Companion to `hpcv` family tests.
- **Risks/study notes:** Sequence matches `hpcafl_bcrm_c`; likely paired alias.

### `h264-conformance-frext-hpcvflnl_bcrm_a`
- **Purpose:** Broadcom `hpcvflnl` reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Another long-vector variant in `hpcv` branch.
- **Risks/study notes:** Sequence matches `hpcaflnl_bcrm_c`.

### `h264-conformance-frext-hpcvmolq_brcm_b`
- **Purpose:** Broadcom `hpcvmolq` reference.
- **Config/symbols:** 100 frames; size `152064`.
- **Dependencies/integration:** Mid-length expected output for this mode.
- **Risks/study notes:** Distinct from `hpcamolq`; helps split branch-specific behavior.

### `h264-conformance-frext-hpcvnl_brcm_a`
- **Purpose:** Broadcom `hpcvnl` reference.
- **Config/symbols:** 300 frames; size `152064`.
- **Dependencies/integration:** Long-run conformance comparator.
- **Risks/study notes:** Same checksum stream as `hpcanl_brcm_c` in provided data.

### `h264-conformance-frext-pph10i1_panasonic_a`
- **Purpose:** Panasonic high-resolution FRExt reference (`pph10i1`).
- **Config/symbols:** `1280x720`; 10 frames; per-frame size `2764800`.
- **Dependencies/integration:** Validates decoder output for larger-frame profile/format.
- **Risks/study notes:** High data volume; file integrity and deterministic pipeline are critical.

### `h264-conformance-frext-pph10i2_panasonic_a`
- **Purpose:** Panasonic `pph10i2` high-res reference.
- **Config/symbols:** `1280x720`, 10 frames, size `2764800`.
- **Dependencies/integration:** Companion case in `pph10i*` series.
- **Risks/study notes:** Similar geometry, different hashes; good variant sensitivity.

### `h264-conformance-frext-pph10i3_panasonic_a`
- **Purpose:** Panasonic `pph10i3` high-res reference.
- **Config/symbols:** `1280x720`, 10 frames, size `2764800`.
- **Dependencies/integration:** Third variant in same test family.
- **Risks/study notes:** Keep grouped with `pph10i1/2` during triage.

### `h264-conformance-frext-pph10i4_panasonic_a`
- **Purpose:** Panasonic `pph10i4` Full-HD reference.
- **Config/symbols:** `1920x1080`, 10 frames, size `6220800`.
- **Dependencies/integration:** Extends `pph10i*` coverage to 1080p.
- **Risks/study notes:** Larger buffers can expose allocator/stride issues.

### `h264-conformance-frext-pph10i5_panasonic_a`
- **Purpose:** Panasonic `pph10i5` Full-HD reference.
- **Config/symbols:** `1920x1080`, 10 frames, size `6220800`.
- **Dependencies/integration:** Variant in same 1080p subset.
- **Risks/study notes:** Hash drift often points to chroma/bit-depth path differences at scale.

### `h264-conformance-frext-pph10i6_panasonic_a`
- **Purpose:** Panasonic `pph10i6` Full-HD reference.
- **Config/symbols:** `1920x1080`, 10 frames, size `6220800`.
- **Dependencies/integration:** Additional deterministic oracle for high-res decode.
- **Risks/study notes:** High memory throughput may make latent race/UB bugs visible.

### `h264-conformance-frext-pph10i7_panasonic_a`
- **Purpose:** Panasonic `pph10i7` Full-HD reference.
- **Config/symbols:** `1920x1080`, 10 frames, size `6220800`.
- **Dependencies/integration:** Final variant in this `pph10i*` group.
- **Risks/study notes:** Treat group as matrix; isolate regressions by first differing frame index.

### `h264-conformance-frext-pph422i1_panasonic_a`
- **Purpose:** Panasonic 4:2:2 high-res reference (`pph422i1`).
- **Config/symbols:** `1280x720`, 10 frames, size `3686400`.
- **Dependencies/integration:** Tests a heavier pixel format path than `pph10i*`.
- **Risks/study notes:** Byte size suggests different chroma/packing; format correctness is key.

### `h264-conformance-frext-pph422i2_panasonic_a`
- **Purpose:** Panasonic `pph422i2` reference.
- **Config/symbols:** `1280x720`, 10 frames, size `3686400`.
- **Dependencies/integration:** Same profile family, variant stream.
- **Risks/study notes:** Compare with `pph422i1/3` to distinguish per-stream from systemic issues.

### `h264-conformance-frext-pph422i3_panasonic_a`
- **Purpose:** Panasonic `pph422i3` reference.
- **Config/symbols:** `1280x720`, 10 frames, size `3686400`.
- **Dependencies/integration:** Third 720p case in 4:2:2 family.
- **Risks/study notes:** Consistent headers aid scripted validation.

### `h264-conformance-frext-pph422i4_panasonic_a`
- **Purpose:** Panasonic `pph422i4` Full-HD 4:2:2 reference.
- **Config/symbols:** `1920x1080`, 10 frames, size `8294400`.
- **Dependencies/integration:** 1080p extension for `pph422i*`.
- **Risks/study notes:** Very large frame payload; resource-pressure-sensitive.

### `h264-conformance-frext-pph422i5_panasonic_a`
- **Purpose:** Panasonic `pph422i5` Full-HD 4:2:2 reference.
- **Config/symbols:** `1920x1080`, 10 frames, size `8294400`.
- **Dependencies/integration:** Variant in same 1080p subset.
- **Risks/study notes:** Good candidate when debugging high-bitdepth chroma regressions.

### `h264-conformance-frext-pph422i6_panasonic_a`
- **Purpose:** Panasonic `pph422i6` Full-HD 4:2:2 reference.
- **Config/symbols:** `1920x1080`, 10 frames, size `8294400`.
- **Dependencies/integration:** Deterministic expected-output vector.
- **Risks/study notes:** Large per-frame sizes increase I/O cost in local validation loops.

### `h264-conformance-frext-pph422i7_panasonic_a`
- **Purpose:** Panasonic `pph422i7` Full-HD 4:2:2 reference.
- **Config/symbols:** `1920x1080`, 10 frames, size `8294400`.
- **Dependencies/integration:** Completes `pph422i*` family.
- **Risks/study notes:** Family-level comparison can reveal one-off bitstream anomalies.

### `h264-conformance-hcbp2_hhi_a`
- **Purpose:** HHI conformance reference (`hcbp2`), non-`frext` filename but same FATE ref format.
- **Config/symbols:** `352x288`, 250 frames (`0..249`), size `152064`.
- **Dependencies/integration:** Long baseline/reference oracle likely tied to a different profile class.
- **Risks/study notes:** Long clip gives stronger temporal coverage; hash updates should be rare and justified.

