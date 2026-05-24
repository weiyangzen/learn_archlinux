# Research: sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cavlc_mot_picaff0_full_b

Source group: `group-023657-87f518fb7a7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canl2_sony_e`
- **Purpose:** Golden FATE reference for H.264 conformance stream `canl2` (Sony variant), long run (frames `0..299`).
- **Important symbols/config:** Standard ref schema (`#tb 1/25`, `rawvideo`, `176x144`, `sar 0/1`) plus per-frame packet tuple ending with checksum.
- **Dependencies/integration/risks:** Consumed by FFmpeg FATE compare pipeline; tightly coupled to decoder output and checksum algorithm. Any legit decoder change needs coordinated ref regen or this test will fail noisily.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canl2_sva_b`
- **Purpose:** Short conformance baseline for `canl2` (SVA variant), useful as a quick sanity clip.
- **Important symbols/config:** Same schema, `176x144`, `#tb 1/25`, 17 frames (`0..16`) with unique checksums.
- **Dependencies/integration/risks:** Guards variant-specific decode path; short length can miss late-frame drift, so it complements (not replaces) long vectors.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canl3_sony_c`
- **Purpose:** Golden output for `canl3` Sony stream across a long 300-frame decode.
- **Important symbols/config:** `rawvideo` at `176x144`, constant frame payload size (`38016`), CRC per frame.
- **Dependencies/integration/risks:** Acts as regression anchor for another conformance level/profile flavor; highly sensitive to motion compensation/deblock behavior changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canl3_sva_b`
- **Purpose:** SVA-side short conformance pair for `canl3`.
- **Important symbols/config:** `176x144`, `1/25` time base, 17 frames, per-frame checksum signatures.
- **Dependencies/integration/risks:** Fast to run and good for smoke tests, but limited temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canl4_sva_b`
- **Purpose:** `canl4` reference output for SVA conformance sample.
- **Important symbols/config:** `176x144` rawvideo with 33 decoded frames (`0..32`), stable packet-size field.
- **Dependencies/integration/risks:** Adds level/profile breadth; small sample means subtle long-GOP/state bugs may escape.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canlma2_sony_c`
- **Purpose:** Conformance reference for `canlma2` at SD resolution.
- **Important symbols/config:** `720x480`, `#tb 1/25`, 17 frames, packet size `518400`, CRC endpoint.
- **Dependencies/integration/risks:** Exercises higher-resolution decode path; stronger memory-stride and chroma handling coverage than QCIF clips.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canlma3_sony_c`
- **Purpose:** Companion `canlma3` SD reference stream.
- **Important symbols/config:** Same `720x480` schema, 17-frame checksum sequence distinct from `canlma2`.
- **Dependencies/integration/risks:** Useful A/B against `canlma2` to isolate profile/bitstream-tool differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-capa1_toshiba_b`
- **Purpose:** Toshiba conformance vector `capa1` with medium-length run.
- **Important symbols/config:** `352x288`, 90 frames (`0..89`), constant raw frame byte-count (`152064`).
- **Dependencies/integration/risks:** Broadens vendor corpus; any checksum change is usually real decode behavior change, not formatting noise.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-capama3_sand_f`
- **Purpose:** Sand-labeled `capama3` reference clip for conformance coverage.
- **Important symbols/config:** `352x288`, 50-frame sequence, standard FATE ref row format.
- **Dependencies/integration/risks:** Medium-length stream catches drift better than very short vectors; still limited for long-term reference-frame behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-capcm1_sand_e`
- **Purpose:** `capcm1` checksum baseline (Sand variant).
- **Important symbols/config:** `352x288`, 30 frames, standard header + per-frame CRC.
- **Dependencies/integration/risks:** Good for quick decode-path validation; limited stress on reordering/stateful edge cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-capcmnl1_sand_e`
- **Purpose:** `capcmnl1` companion baseline likely targeting a near-lossless/nonlinear variant.
- **Important symbols/config:** `352x288`, 30-frame list, same structural schema as `capcm1` but different checksums.
- **Dependencies/integration/risks:** Pairwise comparison with `capcm1` helps detect tool-specific decoding regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-capm3_sony_d`
- **Purpose:** Long Sony `capm3` reference (300 frames) for sustained decoder correctness.
- **Important symbols/config:** `176x144`, `1/25`, constant payload size `38016`, dense checksum progression.
- **Dependencies/integration/risks:** Strong temporal regression detector; expensive compared to short vectors but high value for stateful bug detection.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-caqp1_sony_b`
- **Purpose:** `caqp1` reference emphasizing QP-related behavior.
- **Important symbols/config:** `176x144`, 50 frames, standard CRC-per-frame signature.
- **Dependencies/integration/risks:** Useful for quantization-path stability; short/medium length limits late-frame confidence.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cavlc_mot_fld0_full_b`
- **Purpose:** CAVLC + field-motion conformance baseline.
- **Important symbols/config:** `720x480`, 30 frames, SD payload size (`518400`) and per-frame CRC.
- **Dependencies/integration/risks:** Targets field-coded motion handling; complements frame/MBAFF/PAFF variants.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cavlc_mot_frm0_full_b`
- **Purpose:** CAVLC + frame-motion variant baseline.
- **Important symbols/config:** `720x480`, 30 frames; same schema, distinct checksum curve vs field-coded case.
- **Dependencies/integration/risks:** Helps isolate frame-vs-field decode regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cavlc_mot_mbaff0_full_b`
- **Purpose:** CAVLC + MBAFF motion conformance reference.
- **Important symbols/config:** `720x480`, 30-frame checksum ledger.
- **Dependencies/integration/risks:** Critical for macroblock-adaptive field/frame logic; fragile area for decoder refactors.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cavlc_mot_picaff0_full_b`
- **Purpose:** CAVLC + picture-adaptive field/frame (PAFF/PicAFF) baseline.
- **Important symbols/config:** `720x480`, 30 frames, standard FATE tuple with CRC.
- **Dependencies/integration/risks:** Completes interlace-mode matrix; combined with other `cavlc_mot_*` files gives focused motion/interlace coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cawp1_toshiba_e`
- **Purpose:** Toshiba `cawp1` weighted-prediction-style conformance reference.
- **Important symbols/config:** `352x288`, 90 frames, fixed frame byte size (`152064`).
- **Dependencies/integration/risks:** Medium/long clip improves confidence in weighted prediction behavior over time.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cawp5_toshiba_e`
- **Purpose:** `cawp5` companion to `cawp1`, likely another WP setting/profile.
- **Important symbols/config:** `352x288`, 90-frame checksum sequence.
- **Dependencies/integration/risks:** Pair-test value is high; duplicated/near-duplicated vectors across namespaces can cause maintenance drift if only one is updated.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-ci1_ft_b`
- **Purpose:** `ci1` conformance stream baseline (`ft` source), long run.
- **Important symbols/config:** `352x288`, 291 frames (`0..290`), extensive checksum timeline.
- **Dependencies/integration/risks:** Strong regression detector for sustained decode-state correctness; expensive but high signal.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-ci_mw_d`
- **Purpose:** `ci_mw` long-form conformance checksum reference.
- **Important symbols/config:** `176x144`, 300 frames, standard row fields with CRC.
- **Dependencies/integration/risks:** Good stress for small-resolution but long-sequence state handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvbs3_sony_c`
- **Purpose:** `cvbs3` Sony long sequence baseline.
- **Important symbols/config:** `176x144`, 300 frames, constant payload (`38016`) and evolving checksums.
- **Dependencies/integration/risks:** Valuable for broad CV* conformance coverage; checksum drift pinpoints even tiny pixel-level decode changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvcanlma2_sony_c`
- **Purpose:** CV-prefixed alias/reference for `canlma2` behavior.
- **Important symbols/config:** `720x480`, 17 frames; checksum list matches `canlma2_sony_c` content.
- **Dependencies/integration/risks:** Alias duplication increases maintenance risk (must keep both synced if regenerated).

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvfc1_sony_c`
- **Purpose:** `cvfc1` reference at nonstandard `300x168` dimensions.
- **Important symbols/config:** 50 frames, payload `75600`, standard per-frame CRC tuple.
- **Dependencies/integration/risks:** Nonstandard geometry helps catch stride/cropping assumptions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvfi1_sony_d`
- **Purpose:** `cvfi1` Sony SD interlace-related baseline.
- **Important symbols/config:** `720x480`, 17 frames, `518400` payload.
- **Dependencies/integration/risks:** Works with other `cvfi*` vectors to validate field/interlace decode modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvfi1_sva_c`
- **Purpose:** SVA counterpart of `cvfi1`.
- **Important symbols/config:** `720x480`, only 7 frames (`0..6`), same schema.
- **Dependencies/integration/risks:** Very short; good smoke target but weak late-state coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvfi2_sony_h`
- **Purpose:** `cvfi2` Sony variant baseline.
- **Important symbols/config:** `720x480`, 17 frames, distinct CRC path from `cvfi1`.
- **Dependencies/integration/risks:** Expands vendor/profile mix within field-interlace family.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvfi2_sva_c`
- **Purpose:** SVA counterpart for `cvfi2`.
- **Important symbols/config:** `720x480`, 13 frames (`0..12`), standard row contract.
- **Dependencies/integration/risks:** Cross-vendor parity check; still relatively short.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvma1_sony_d`
- **Purpose:** Minimal `cvma1` Sony SD conformance sample.
- **Important symbols/config:** `720x480`, 5 frames only, per-frame checksum list.
- **Dependencies/integration/risks:** Extremely short; useful for targeted decode-path check, not robust regression coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvma1_toshiba_b`
- **Purpose:** Toshiba `cvma1` at `352x288`, longer clip than Sony version.
- **Important symbols/config:** 90 frames, stable payload `152064`, CRC sequence.
- **Dependencies/integration/risks:** Better temporal depth; useful cross-vendor contrast with `cvma1_sony_d`.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvmanl1_toshiba_b`
- **Purpose:** `cvmanl1` Toshiba baseline.
- **Important symbols/config:** `352x288`, 90 frames, standard FATE checksum rows.
- **Dependencies/integration/risks:** Pair with `cvmanl2` to isolate bitstream-tool toggles.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvmanl2_toshiba_b`
- **Purpose:** `cvmanl2` Toshiba companion vector.
- **Important symbols/config:** Same `352x288`, 90 frames, different checksum trajectory from `cvmanl1`.
- **Dependencies/integration/risks:** Differential pair is useful for pinpointing tool-specific decode regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvmapaqp3_sony_e`
- **Purpose:** `cvmapaqp3` short SD conformance sample.
- **Important symbols/config:** `720x480`, 8 frames, per-frame CRC.
- **Dependencies/integration/risks:** Narrow clip; targeted only, not comprehensive.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvmaqp2_sony_g`
- **Purpose:** `cvmaqp2` QP-focused baseline at `192x128`.
- **Important symbols/config:** 17 frames, payload `36864`, standard checksum tuple.
- **Dependencies/integration/risks:** Small geometry and short run emphasize focused correctness over broad stress.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvmaqp3_sony_d`
- **Purpose:** `cvmaqp3` companion to `cvmaqp2`.
- **Important symbols/config:** `192x128`, 17 frames, distinct CRCs; first/last-frame relation useful for pair comparison.
- **Dependencies/integration/risks:** Pairwise analysis helps detect QP/tooling sensitivity regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvmp_mot_fld_l30_b`
- **Purpose:** Motion test with field coding (`l30`) at SD.
- **Important symbols/config:** `720x480`, 30 frames, standard per-frame signatures.
- **Dependencies/integration/risks:** Targets field-motion code paths; should be read alongside frame-coded sibling.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvmp_mot_frm_l31_b`
- **Purpose:** Motion test with frame coding (`l31`) counterpart.
- **Important symbols/config:** `720x480`, 30 frames, independent CRC track.
- **Dependencies/integration/risks:** Frame-vs-field pair is high value for motion-compensation regression triage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvnlfi1_sony_c`
- **Purpose:** `cvnlfi1` Sony SD baseline.
- **Important symbols/config:** `720x480`, 17 frames, standard schema with CRC.
- **Dependencies/integration/risks:** Likely near-lossless/field-related branch coverage; short but useful.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvnlfi2_sony_h`
- **Purpose:** `cvnlfi2` Sony companion stream.
- **Important symbols/config:** `720x480`, 17 frames, different checksum line from `cvnlfi1`.
- **Dependencies/integration/risks:** Pairwise comparison aids decoding-tool change localization.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvpa1_toshiba_b`
- **Purpose:** Toshiba `cvpa1` conformance baseline.
- **Important symbols/config:** `352x288`, 90 frames, fixed `152064` payload, CRC list.
- **Dependencies/integration/risks:** Medium/long duration gives decent temporal confidence across P/B prediction behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvpcmnl1_sva_c`
- **Purpose:** SVA `cvpcmnl1` baseline.
- **Important symbols/config:** `352x288`, 30 frames, standard row schema.
- **Dependencies/integration/risks:** Short/medium targeted vector; complements larger or higher-res PCM/NL variants.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvpcmnl2_sva_c`
- **Purpose:** High-res `cvpcmnl2` spot-check sample.
- **Important symbols/config:** `1280x720`, only 2 frames, payload `1382400`.
- **Dependencies/integration/risks:** Great for large-frame decode plumbing; almost no temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvwp1_toshiba_e`
- **Purpose:** Toshiba `cvwp1` weighted-prediction family baseline.
- **Important symbols/config:** `352x288`, 90 frames, standard checksummed frame ledger.
- **Dependencies/integration/risks:** Longer clip helps validate WP behavior stability over many predictions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvwp2_toshiba_e`
- **Purpose:** `cvwp2` companion in weighted-prediction family.
- **Important symbols/config:** `352x288`, 90 frames, unique CRC sequence.
- **Dependencies/integration/risks:** Along with `cvwp1/3/5` provides a useful multi-vector matrix for WP regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvwp3_toshiba_e`
- **Purpose:** Third weighted-prediction vector in same family.
- **Important symbols/config:** `352x288`, 90-frame run, standard tuple layout.
- **Dependencies/integration/risks:** Good comparative diagnostic point when only specific WP mode breaks.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cvwp5_toshiba_e`
- **Purpose:** `cvwp5` CV-prefixed reference.
- **Important symbols/config:** `352x288`, 90 frames; contents appear duplicated with `cawp5_toshiba_e`.
- **Dependencies/integration/risks:** Duplicate content is useful for namespace compatibility but can create sync debt.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-fi1_sony_e`
- **Purpose:** `fi1` small-resolution baseline (`192x128`).
- **Important symbols/config:** 17 frames, payload `36864`, standard CRC schema.
- **Dependencies/integration/risks:** Compact but targeted; good fast regression signal for that bitstream class.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-alphaconformanceg`
- **Purpose:** FRExt conformance vector (`alpha...`) at larger frame size.
- **Important symbols/config:** `960x544`, 43 frames, payload `783360`.
- **Dependencies/integration/risks:** Valuable for High/FRExt feature paths and non-SD geometry; moderate temporal depth.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-bcrm_freh10`
- **Purpose:** FRExt/BRCM `freh10` reference.
- **Important symbols/config:** `352x288`, 100 frames (`0..99`), stable row contract with CRC.
- **Dependencies/integration/risks:** One of several closely related `freh*` vectors; high diagnostic value when compared as a set.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-brcm_freh11`
- **Purpose:** FRExt/BRCM `freh11` companion.
- **Important symbols/config:** `352x288`, 100 frames, unique checksum progression.
- **Dependencies/integration/risks:** Pair/set comparison with `freh10/3/4/5/8/9/...` helps isolate exact FRExt tool regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-brcm_freh3`
- **Purpose:** FRExt/BRCM `freh3` baseline.
- **Important symbols/config:** `352x288`, 100-frame checksum table.
- **Dependencies/integration/risks:** Maintains breadth across BRCM-generated FRExt streams; easy to break with subtle transform/quant changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-brcm_freh4`
- **Purpose:** FRExt/BRCM `freh4` vector.
- **Important symbols/config:** `352x288`, 100 frames, standard headers and frame checksums.
- **Dependencies/integration/risks:** Must stay synchronized with decoder behavior and checksum generation tooling.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-brcm_freh5`
- **Purpose:** FRExt/BRCM `freh5` long baseline.
- **Important symbols/config:** `352x288`, 100 frames, fixed payload + CRC track.
- **Dependencies/integration/risks:** Adds redundancy and robustness in FRExt regression suite; update churn risk across many sibling refs.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-brcm_freh8`
- **Purpose:** FRExt/BRCM `freh8` reference.
- **Important symbols/config:** `352x288`, 100 frames, same schema.
- **Dependencies/integration/risks:** Another member of FRExt matrix; useful for cross-vector failure pattern analysis.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-brcm_freh9`
- **Purpose:** FRExt/BRCM `freh9` reference stream.
- **Important symbols/config:** `352x288`, 100-frame checksum output.
- **Dependencies/integration/risks:** Complements nearby `freh*` vectors; together they reduce false confidence from single-stream pass.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-freh12_b`
- **Purpose:** FRExt `freh12_b` baseline.
- **Important symbols/config:** `352x288`, 100 frames, standard FATE row structure.
- **Dependencies/integration/risks:** Another FRExt variant ensuring broad tool coverage; high maintenance volume due to many sibling files.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-freh1_b`
- **Purpose:** FRExt `freh1_b` reference.
- **Important symbols/config:** `352x288`, 100 frames, CRC per decoded frame.
- **Dependencies/integration/risks:** Useful early member in FRExt series; sensitive to any pixel-level output shifts.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-freh2_b`
- **Purpose:** FRExt `freh2_b` companion stream.
- **Important symbols/config:** `352x288`, 100 frames, canonical metadata lines plus checksum rows.
- **Dependencies/integration/risks:** Pairwise with `freh1_b` helps identify bitstream-tool-specific decode effects.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-frext-freh6`
- **Purpose:** FRExt `freh6` reference baseline.
- **Important symbols/config:** `352x288`, 100 frames (`0..99`), constant payload `152064`.
- **Dependencies/integration/risks:** Part of dense FRExt coverage set; biggest operational risk is stale/unsynchronized refs after intentional decoder changes.



