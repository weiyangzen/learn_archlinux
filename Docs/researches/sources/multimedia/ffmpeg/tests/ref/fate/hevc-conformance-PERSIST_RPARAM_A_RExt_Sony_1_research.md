# Research: sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PERSIST_RPARAM_A_RExt_Sony_1

Source group: `group-023661-cdc812a97f88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DSLICE_A_HHI_5`
- Purpose: Golden `framemd5`-style reference for HEVC conformance case `DSLICE_A_HHI_5`.
- Key config/symbols: `#tb 1/25`, `1920x1080`, single video stream, 50 frames (`0..49`), constant frame payload `3110400`.
- Dependencies/integration: Used by FATE HEVC decode regression; compared against decoder output checksums.
- Risks/study notes: Very checksum-sensitive; likely targets dependent-slice behavior (inferred from `DSLICE` name).

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DSLICE_B_HHI_5`
- Purpose: Reference digest for `DSLICE_B_HHI_5`.
- Key config/symbols: `1/25`, `1920x1080`, 50 frames, payload `3110400`.
- Dependencies/integration: Same FATE oracle role for HEVC conformance decode path.
- Risks/study notes: Variant B checksum track should diverge from A/C after early frames; useful for slice-edge regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DSLICE_C_HHI_5`
- Purpose: Reference digest for `DSLICE_C_HHI_5`.
- Key config/symbols: `1/25`, `1920x1080`, 50 frames, payload `3110400`.
- Dependencies/integration: Consumed by HEVC FATE target for bit-exact validation.
- Risks/study notes: Third variant of dependent-slice scenario; helpful for branch coverage across slice partitioning.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ENTP_A_Qualcomm_1`
- Purpose: Golden output for `ENTP_A_Qualcomm_1`.
- Key config/symbols: `1/25`, `1920x1080`, 24 frames (`0..23`), payload `3110400`.
- Dependencies/integration: FATE compares per-frame CRC/checksum to detect entropy decode regressions.
- Risks/study notes: Shorter sequence than DSLICE set; likely entropy-coding feature focus (`ENTP` inferred).

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ENTP_B_Qualcomm_1`
- Purpose: Reference digest for `ENTP_B_Qualcomm_1`.
- Key config/symbols: `1/25`, `1920x1080`, 24 frames, payload `3110400`.
- Dependencies/integration: Same HEVC conformance harness integration.
- Risks/study notes: B variant isolates different entropy path/parameterization (name-inferred).

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ENTP_C_Qualcomm_1`
- Purpose: Reference digest for `ENTP_C_Qualcomm_1`.
- Key config/symbols: `1/25`, `1920x1080`, 24 frames, payload `3110400`.
- Dependencies/integration: Decoder output oracle in FATE.
- Risks/study notes: C variant broadens entropy-feature coverage; checksum drift indicates real bitstream/decoder mismatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-EXT_A_ericsson_4`
- Purpose: Golden output for `EXT_A_ericsson_4`.
- Key config/symbols: `1/25`, `416x240`, 3 frames, payload `149760`.
- Dependencies/integration: Tiny conformance sample for fast path check in FATE.
- Risks/study notes: Extremely short; good for syntax/initialization regressions, weak for temporal behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-FILLER_A_Sony_1`
- Purpose: Reference for filler-data related HEVC conformance sample.
- Key config/symbols: `#tb 1001/30000` (~29.97fps), `416x240`, 60 frames, payload `149760`.
- Dependencies/integration: Ensures decoder ignores/handles filler semantics while preserving output.
- Risks/study notes: Non-`1/25` timebase is important; timestamp/timebase mishandling can fail test despite correct pixels.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-HRD_A_Fujitsu_2`
- Purpose: Golden output for HRD-focused sample (`_2` variant).
- Key config/symbols: `#tb 1/50`, `416x240`, 96 frames (`0..95`), payload `149760`.
- Dependencies/integration: Validates decode determinism under HRD-related stream constraints.
- Risks/study notes: 50fps timebase and long run make this useful for buffering/timing side effects.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-HRD_A_Fujitsu_3`
- Purpose: Golden output for HRD sample (`_3` variant).
- Key config/symbols: `1/50`, `416x240`, 96 frames, payload `149760`.
- Dependencies/integration: Companion oracle to Fujitsu_2 for alternate bitstream conditions.
- Risks/study notes: Pairwise diff between `_2`/`_3` helps detect subtle HRD-path regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-INITQP_A_Sony_1`
- Purpose: Reference for initial-QP behavior sample A.
- Key config/symbols: `1001/30000`, `416x240`, 60 frames, payload `149760`.
- Dependencies/integration: Ensures decode output stability across QP initialization signaling.
- Risks/study notes: Timebase + quantization feature interaction can expose parser/state bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-INITQP_B_Sony_1`
- Purpose: Reference for initial-QP sample B.
- Key config/symbols: `1001/30000`, `416x240`, 90 frames (`0..89`), payload `299520` (larger than A).
- Dependencies/integration: Extends INITQP coverage with different raw frame size/pixfmt footprint.
- Risks/study notes: Payload doubling suggests different chroma/depth layout; pixfmt assumptions are a common failure source.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-IPCM_A_RExt_NEC`
- Purpose: Reference for RExt IPCM sample A.
- Key config/symbols: `1/25`, `416x240`, single frame, payload `399360`.
- Dependencies/integration: Quick oracle for IPCM path in Range Extensions.
- Risks/study notes: One-frame test catches syntax/pixfmt decode issues but not temporal reference behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-IPCM_B_RExt_NEC`
- Purpose: Reference for RExt IPCM sample B.
- Key config/symbols: `1/25`, `416x240`, single frame, payload `599040`.
- Dependencies/integration: Companion to IPCM_A; validates alternate output format/depth path.
- Risks/study notes: Different payload than A likely means different component packing; useful for format mapping regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-IPRED_A_docomo_2`
- Purpose: Reference for intra prediction sample A.
- Key config/symbols: `1/25`, `832x480`, 20 frames, payload `599040`.
- Dependencies/integration: FATE oracle for IPRED decode correctness.
- Risks/study notes: Mid-length run gives some temporal confidence while focusing on intra tools.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-IPRED_B_Nokia_3`
- Purpose: Reference for intra prediction sample B.
- Key config/symbols: `1/25`, `1920x1080`, single frame, payload `3110400`.
- Dependencies/integration: High-resolution one-shot conformance checkpoint.
- Risks/study notes: Good for resolution-scale issues; weak temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-IPRED_C_Mitsubishi_3`
- Purpose: Reference for intra prediction sample C.
- Key config/symbols: `1/25`, `832x480`, 4 frames, payload `599040`.
- Dependencies/integration: Additional IPRED variant in FATE matrix.
- Risks/study notes: Short run; mostly parser + early prediction tool validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-LS_A_Orange_2`
- Purpose: Reference for loop/LS-related sample A (name-inferred).
- Key config/symbols: `1/25`, `416x240`, 9 frames, payload `149760`.
- Dependencies/integration: Small oracle in HEVC conformance suite.
- Risks/study notes: Very short sequence; detects gross errors quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-LS_B_ORANGE_4`
- Purpose: Reference for LS sample B.
- Key config/symbols: `1/25`, `832x480`, 25 frames, payload `599040`.
- Dependencies/integration: Companion to LS_A with larger resolution and longer run.
- Risks/study notes: Better temporal coverage than A; useful for tool-state persistence issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-LTRPSPS_A_Qualcomm_1`
- Purpose: Reference for long-term reference picture signaling sample.
- Key config/symbols: `1/25`, `416x240`, 96 frames, payload `149760`.
- Dependencies/integration: Validates LTRP/LT RPS interactions in decoder reference management.
- Risks/study notes: Long sequence is valuable for DPB/reference bookkeeping regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MERGE_A_TI_3`
- Purpose: Reference for merge mode sample A.
- Key config/symbols: `1/25`, `416x240`, 8 frames, payload `149760`.
- Dependencies/integration: FATE oracle for inter merge candidate behavior.
- Risks/study notes: Frame 0 checksum shared across MERGE A-E indicates common starting access unit.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MERGE_B_TI_3`
- Purpose: Reference for merge mode sample B.
- Key config/symbols: `1/25`, `416x240`, 8 frames, payload `149760`.
- Dependencies/integration: Companion variation for merge path coverage.
- Risks/study notes: Diverges from A after frame 0; good for branch-specific merge logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MERGE_C_TI_3`
- Purpose: Reference for merge mode sample C.
- Key config/symbols: `1/25`, `416x240`, 8 frames.
- Dependencies/integration: Additional merge variant in conformance matrix.
- Risks/study notes: Use together with A/B/D/E to localize merge-candidate regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MERGE_D_TI_3`
- Purpose: Reference for merge mode sample D.
- Key config/symbols: `1/25`, `416x240`, 8 frames.
- Dependencies/integration: Same FATE role as MERGE siblings.
- Risks/study notes: Identical frame 0 baseline enables easier diff-based triage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MERGE_E_TI_3`
- Purpose: Reference for merge mode sample E.
- Key config/symbols: `1/25`, `416x240`, 8 frames.
- Dependencies/integration: Last TI merge variant in this subset.
- Risks/study notes: Closely related to `PMERGE_A`; verify accidental duplication handling in manifests.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MERGE_F_MTK_4`
- Purpose: Reference for merge mode sample F (MTK).
- Key config/symbols: `1/25`, `416x240`, 41 frames (`0..40`), payload `149760`.
- Dependencies/integration: Longer merge test, different vendor stream.
- Risks/study notes: Better coverage of reference evolution than 8-frame TI cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MERGE_G_HHI_4`
- Purpose: Reference for merge mode sample G.
- Key config/symbols: `1/25`, `832x480`, 2 frames, payload `599040`.
- Dependencies/integration: Minimal HHI merge checkpoint.
- Risks/study notes: Good smoke test; not sufficient for long-reference behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MVCLIP_A_qualcomm_3`
- Purpose: Reference for motion-vector clipping case.
- Key config/symbols: `1/25`, `416x240`, 5 frames.
- Dependencies/integration: Decoder MV boundary handling oracle.
- Risks/study notes: Edge-case-heavy; failures often indicate bounds/clamp math bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MVDL1ZERO_A_docomo_3`
- Purpose: Reference for `MVDL1ZERO` scenario.
- Key config/symbols: `1/25`, `832x480`, 500 frames (`0..499`), payload `599040`.
- Dependencies/integration: Long-run regression oracle for motion-delta/list handling.
- Risks/study notes: One of the heaviest files here; excellent for state drift and rare-frame failures.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MVEDGE_A_qualcomm_3`
- Purpose: Reference for motion-vector edge case stream.
- Key config/symbols: `1/25`, `416x240`, 17 frames.
- Dependencies/integration: Verifies MV edge constraints and interpolation boundary logic.
- Risks/study notes: Medium length, primarily edge-condition coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MVHEVCS_A`
- Purpose: Reference for multiview HEVC stream A.
- Key config/symbols: Two video streams (`stream 0/1`), both `1024x768`, `#tb 1/1200000`, 48 frames each interleaved, payload `1179648`.
- Dependencies/integration: Exercises multi-stream HEVC demux/decode and per-stream checksum matching.
- Risks/study notes: High-precision timebase and dual-stream ordering are common fragility points.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MVHEVCS_B`
- Purpose: Reference for multiview HEVC stream B.
- Key config/symbols: Two `1024x768` streams, `1/1200000`, 64 frames each interleaved.
- Dependencies/integration: Companion MVHEVCS case with longer sequence.
- Risks/study notes: Interleaving/PTS sync bugs may only appear in this longer dual-stream run.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MVHEVCS_E`
- Purpose: Reference for multiview HEVC stream E.
- Key config/symbols: Two `1024x768` streams, `1/1200000`, 48 frames each.
- Dependencies/integration: Additional MVHEVCS variant; checks alternate bitstream content.
- Risks/study notes: Shares early checksums with A then diverges, useful for pinpointing transition-point regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-MVHEVCS_F`
- Purpose: Reference for multiview HEVC stream F.
- Key config/symbols: Two streams, `1024x768`, `1/1200000`, 48 frames each.
- Dependencies/integration: MVHEVCS E/F pair validates closely-related bitstreams.
- Risks/study notes: Stream-0 divergence with stream-1 stability patterns can reveal per-layer decode bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-Main_422_10_A_RExt_Sony_1`
- Purpose: Reference for RExt Main 4:2:2 10-bit profile sample A.
- Key config/symbols: `1/25`, `1920x1080`, 24 frames, payload `8294400`.
- Dependencies/integration: Validates high bit-depth/chroma decode paths.
- Risks/study notes: Large payload indicates non-8-bit format; endian/packing mistakes are high-risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-Main_422_10_B_RExt_Sony_1`
- Purpose: Reference for RExt Main 4:2:2 10-bit sample B.
- Key config/symbols: `1/25`, `2560x1600`, 17 frames, payload `16384000`.
- Dependencies/integration: Stresses high-resolution RExt decode and memory bandwidth paths.
- Risks/study notes: Very large frames magnify stride/alignment bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-NUT_A_ericsson_5`
- Purpose: Reference for `NUT_A_ericsson_5` conformance sample.
- Key config/symbols: `1/25`, `416x240`, 34 frames.
- Dependencies/integration: Standard HEVC FATE checksum oracle.
- Risks/study notes: Medium duration; useful for non-trivial temporal validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-NoOutPrior_A_Qualcomm_1`
- Purpose: Reference for no-output-prior-pics flag scenario A.
- Key config/symbols: `1/25`, `832x480`, 40 frames.
- Dependencies/integration: Tests output-order rules around RAP/DPB state.
- Risks/study notes: Behavioral bugs can pass pixel checks on some frames but fail sequence alignment.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-NoOutPrior_B_Qualcomm_1`
- Purpose: Reference for no-output-prior-pics scenario B.
- Key config/symbols: `1/25`, `832x480`, 47 frames.
- Dependencies/integration: Companion to A with modified middle segment.
- Risks/study notes: A/B diff around frame 22+ is useful for output suppression logic debugging.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-OPFLAG_A_Qualcomm_1`
- Purpose: Reference for output-flag related behavior sample A.
- Key config/symbols: `1/25`, `416x240`, 500 frames, payload `149760`.
- Dependencies/integration: Long-run conformance oracle for output-flag/DPB interactions.
- Risks/study notes: Heavy sequence catches rare state machine bugs; expensive but high value.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-OPFLAG_B_Qualcomm_1`
- Purpose: Reference for output-flag sample B.
- Key config/symbols: `1/25`, `832x480`, 98 frames.
- Dependencies/integration: Alternative OPFLAG coverage at higher resolution.
- Risks/study notes: Different resolution/time length from A improves cross-path confidence.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-OPFLAG_C_Qualcomm_1`
- Purpose: Reference for output-flag sample C.
- Key config/symbols: `1/25`, `832x480`, 96 frames.
- Dependencies/integration: Third OPFLAG variant for sequence-control logic.
- Risks/study notes: Shares long prefixes with NoOutPrior family; useful to isolate flag-specific deltas.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PERSIST_RPARAM_A_RExt_Sony_1`
- Purpose: Reference for persistent RPARAM behavior sample.
- Key config/symbols: `1/25`, `400x384`, 2 frames, payload `921600`.
- Dependencies/integration: Minimal RExt persistence-state checkpoint.
- Risks/study notes: Very short; mostly validates parameter persistence across adjacent frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PERSIST_RPARAM_A_RExt_Sony_3`
- Purpose: Duplicate-named variant reference for persistent RPARAM.
- Key config/symbols: Same as `_Sony_1`: `1/25`, `400x384`, 2 frames, same checksums.
- Dependencies/integration: Likely mapped by a distinct FATE target/bitstream alias.
- Risks/study notes: Identical content can mask wiring mistakes if wrong file is referenced.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PICSIZE_A_Bossen_1`
- Purpose: Reference for extreme picture size orientation A.
- Key config/symbols: `1/25`, `1056x8440`, 10 frames, payload `13368960`.
- Dependencies/integration: Tests unusual aspect/CTU traversal at very tall resolution.
- Risks/study notes: Good detector for dimension overflow and stride calculations.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PICSIZE_B_Bossen_1`
- Purpose: Reference for picture size orientation B.
- Key config/symbols: `1/25`, `8440x1056`, 10 frames, payload `13368960`.
- Dependencies/integration: Horizontal counterpart to PICSIZE_A.
- Risks/study notes: A/B pair helps uncover width/height transposition bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PICSIZE_C_Bossen_1`
- Purpose: Reference for picture size orientation C.
- Key config/symbols: `1/25`, `528x4216`, 10 frames, payload `3339072`.
- Dependencies/integration: Mid-scale tall-frame stress case.
- Risks/study notes: Complements A/B with smaller but still unusual dimensions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PICSIZE_D_Bossen_1`
- Purpose: Reference for picture size orientation D.
- Key config/symbols: `1/25`, `4216x528`, 10 frames, payload `3339072`.
- Dependencies/integration: Pair to C for orientation flip coverage.
- Risks/study notes: C/D checks together validate symmetry in dimension handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PMERGE_A_TI_3`
- Purpose: Reference for predictive merge sample A.
- Key config/symbols: `1/25`, `416x240`, 8 frames.
- Dependencies/integration: PMERGE-specific oracle in HEVC conformance set.
- Risks/study notes: Content matches `MERGE_E_TI_3`; duplicate checksum sets should be tracked intentionally.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PMERGE_B_TI_3`
- Purpose: Reference for predictive merge sample B.
- Key config/symbols: `1/25`, `416x240`, 8 frames.
- Dependencies/integration: Variant coverage for PMERGE behavior.
- Risks/study notes: Compare against A/C/D/E to isolate candidate-list handling issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PMERGE_C_TI_3`
- Purpose: Reference for predictive merge sample C.
- Key config/symbols: `1/25`, `416x240`, 8 frames.
- Dependencies/integration: Companion PMERGE oracle.
- Risks/study notes: Shared frame-0 checksum aids triage of divergence point.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PMERGE_D_TI_3`
- Purpose: Reference for predictive merge sample D.
- Key config/symbols: `1/25`, `416x240`, 8 frames.
- Dependencies/integration: Same PMERGE test harness role.
- Risks/study notes: Helps catch merge-candidate ranking/selection regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PMERGE_E_TI_3`
- Purpose: Reference for predictive merge sample E.
- Key config/symbols: `1/25`, `416x240`, 8 frames.
- Dependencies/integration: Fifth PMERGE variant in this set.
- Risks/study notes: Completes TI PMERGE matrix; useful for exhaustive merge-path checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-POC_A_Bossen_3`
- Purpose: Reference for POC behavior sample A.
- Key config/symbols: `1/25`, `416x240`, 5 frames.
- Dependencies/integration: Validates picture order count interpretation.
- Risks/study notes: Short but targeted; POC bugs often manifest as wrong output sequence.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PPS_A_qualcomm_7`
- Purpose: Reference for PPS-focused sample A.
- Key config/symbols: `1/25`, `832x480`, 81 frames (`0..80`), payload `599040`.
- Dependencies/integration: Decoder behavior under PPS signaling variations.
- Risks/study notes: Medium-long sequence increases confidence in PPS persistence and updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PS_A_VIDYO_3`
- Purpose: Reference for parameter-set sample A.
- Key config/symbols: `1/25`, `416x240`, 25 frames.
- Dependencies/integration: PS signaling regression oracle.
- Risks/study notes: Baseline appears identical to PS_B, so target wiring correctness matters.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-PS_B_VIDYO_3`
- Purpose: Reference for parameter-set sample B.
- Key config/symbols: `1/25`, `416x240`, 25 frames; checksums identical to PS_A.
- Dependencies/integration: Separate FATE case using same expected decoded output.
- Risks/study notes: Identical refs can hide accidental cross-linking unless input bitstreams are also verified.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-QMATRIX_A_RExt_Sony_1`
- Purpose: Reference for custom quant matrix (RExt) sample.
- Key config/symbols: `1/25`, `1280x720`, 20 frames, payload `2764800`.
- Dependencies/integration: Validates scaling-list/qmatrix application in decoder.
- Risks/study notes: Failures here often point to transform/quant table handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RAP_A_docomo_4`
- Purpose: Reference for random access point sample A.
- Key config/symbols: `1/25`, `416x240`, 86 frames (`0..85`).
- Dependencies/integration: Ensures correct decode around RAP transitions.
- Risks/study notes: Good for DPB flush/re-init behavior validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RAP_B_Bossen_1`
- Purpose: Reference for random access point sample B.
- Key config/symbols: `1/25`, `416x240`, 80 frames.
- Dependencies/integration: Companion RAP scenario with different GOP/reference structure.
- Risks/study notes: A/B comparison can isolate RAP-specific vs stream-specific failures.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RPLM_A_qualcomm_4`
- Purpose: Reference for reference picture list modification sample A.
- Key config/symbols: `1/25`, `416x240`, 300 frames, payload `149760`.
- Dependencies/integration: Long-run oracle for RPLM parsing and reference mapping.
- Risks/study notes: High-value for catching rare reference-index/state bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RPLM_B_qualcomm_4`
- Purpose: Reference for RPLM sample B.
- Key config/symbols: `1/25`, `416x240`, 300 frames, payload `149760`.
- Dependencies/integration: Alternate long-run RPLM stress case.
- Risks/study notes: A/B pair provides strong coverage for reference list mutation logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RPS_A_docomo_4`
- Purpose: Reference for reference picture set sample A.
- Key config/symbols: `1/25`, `416x240`, 44 frames (`0..43`).
- Dependencies/integration: Validates RPS signaling and DPB use in decoder.
- Risks/study notes: Mid-length sequence; useful bridge between short syntax tests and long stateful tests.

