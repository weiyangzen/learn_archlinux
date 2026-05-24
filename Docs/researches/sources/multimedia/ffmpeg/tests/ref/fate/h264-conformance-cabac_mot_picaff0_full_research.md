# Research: sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabac_mot_picaff0_full

Source group: `group-023656-34693b52e205`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-attachment-631`
- **Purpose & config:** Golden `framecrc`-style reference for an H.264 regression case (`attachment-631`), decoded to `rawvideo`, `720x480`, `SAR 8:9`, `tb 1/60`.
- **Important symbols:** Header metadata (`#tb/#codec_id/#dimensions/#sar`) plus long per-frame CRC list; timestamps mostly step by 4 ticks, with a late irregular step (`598 -> 603`).
- **Dependencies / integration / risks / study notes:** Used by FATE decode comparison; sensitive to any decode-path bit-exact change. The long sequence is good for drift detection; timestamp irregularity is a key thing to preserve.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-brokensps-2580`
- **Purpose & config:** Reference for broken-SPS handling; `rawvideo`, `192x144`, `tb 1001/30000`, `SAR 0/1`.
- **Important symbols:** Frame CRC list includes timestamp discontinuities (e.g., jump after `104` to `125`), indicating damaged/skip behavior expectations.
- **Dependencies / integration / risks / study notes:** Validates robust decode under malformed SPS; risks are false failures if parser recovery logic changes. Study focus: expected gaps vs true regression.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-bsf-dts2pts`
- **Purpose & config:** BSF timing test output for `h264-bsf-dts2pts.mov`; codec remains `h264`, `352x288`, `tb 1/1200000`, includes input file MD5/size and `#extradata`.
- **Important symbols:** Packet table has reordered DTS/PTS (initial negative DTS, non-monotonic relation), `F=0x0` flags.
- **Dependencies / integration / risks / study notes:** Exercises `dts2pts` bitstream-filter timestamp rewriting; fragile to mux/timing policy changes. Critical to check timestamp transform semantics, not just payload CRCs.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-bsf-mp4toannexb`
- **Purpose & config:** Minimal hash-only oracle for `mp4toannexb` BSF output.
- **Important symbols:** Single MD5 digest (`ff2551...`) means whole-output byte identity is asserted.
- **Dependencies / integration / risks / study notes:** Depends on exact Annex B conversion byte stream; very brittle to any extradata/start-code formatting changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-bsf-mp4toannexb-new-extradata`
- **Purpose & config:** Decode-side verification after mp4->AnnexB with new extradata path; `rawvideo`, `256x128`, `tb 1/25`, 4 frames.
- **Important symbols:** Compact CRC sequence for four frames.
- **Dependencies / integration / risks / study notes:** Checks that extradata migration still decodes identically. Short clip limits coverage; good for fast regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-bsf-redundant-pps-annexb`
- **Purpose & config:** Redundant-PPS BSF test on Annex B input (`.h264`), with source MD5/size plus decoded `rawvideo` reference (`176x144`, `tb 1/25`, 300 frames).
- **Important symbols:** Full frame CRC run from `0..299`.
- **Dependencies / integration / risks / study notes:** Validates PPS dedup/sanitization without visual change. Long sequence increases confidence; any parser/BSF PPS policy tweak will trip this.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-bsf-redundant-pps-mov`
- **Purpose & config:** Same redundant-PPS theme but MOV-origin stream, `640x360`, `tb 1001/24000`, 108 frames.
- **Important symbols:** Input MD5/size plus CRC list; repeated CRCs at some adjacent frames imply expected static/repeated pictures.
- **Dependencies / integration / risks / study notes:** Cross-container validation of redundant PPS cleanup. Timing base differs from AnnexB case, so timestamp handling is part of expected behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-bsf-redundant-pps-side-data`
- **Purpose & config:** Side-data path test (`.nut`) with `#extradata 34`, codec kept as `h264`, `1920x1080`, `tb 1/48000`.
- **Important symbols:** Packet-level table includes negative initial DTS and reordered PTS/DTS.
- **Dependencies / integration / risks / study notes:** Ensures PPS-related side data/extradata handling survives remux/filtering. High-res + timing reordering makes this a sensitive integration check.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-bsf-redundant-pps-side-data2`
- **Purpose & config:** Companion side-data test with tiny sample (`256x128`, `tb 1/25`, 4 frames) decoded to `rawvideo`.
- **Important symbols:** Input MD5/size preamble, then short CRC list.
- **Dependencies / integration / risks / study notes:** Fast smoke test for side-data behavior; low coverage but good for catching gross regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-aud_mw_e`
- **Purpose & config:** H.264 conformance reference (`aud_*` vector), `176x144`, `tb 1/25`, 100 frames.
- **Important symbols:** Standard header + per-frame CRCs.
- **Dependencies / integration / risks / study notes:** Decoder conformance oracle for AUD-related stream structure; checksum strictness catches even tiny decode differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-ba1_ft_c`
- **Purpose & config:** Conformance vector `ba1_ft_c`; `352x288`, unusual `tb 1/19`, 299 frames.
- **Important symbols:** Long CRC sequence and non-25fps time base.
- **Dependencies / integration / risks / study notes:** Good for time-base handling plus decode correctness; long run helps identify drift after parser changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-ba1_sony_d`
- **Purpose & config:** Short Sony conformance sample (`ba1`), `176x144`, `tb 1/25`, 17 frames.
- **Important symbols:** Brief CRC sequence.
- **Dependencies / integration / risks / study notes:** Quick sanity check for this bitstream class; short duration means limited stress.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-ba2_sony_f`
- **Purpose & config:** Larger Sony `ba2` vector, `176x144`, `tb 1/25`, 300 frames.
- **Important symbols:** Extended CRC list.
- **Dependencies / integration / risks / study notes:** Stronger long-form conformance guard than `ba1`; useful for catching cumulative decode-state issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-ba3_sva_c`
- **Purpose & config:** SVA `ba3` vector, `176x144`, `tb 1/25`, 33 frames.
- **Important symbols:** Mid-length CRC run.
- **Dependencies / integration / risks / study notes:** Cross-vendor coverage of same family; moderate length, balanced speed vs coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-ba_mw_d`
- **Purpose & config:** MW `ba` conformance case, `176x144`, `tb 1/25`, 100 frames.
- **Important symbols:** Standard frame CRC table.
- **Dependencies / integration / risks / study notes:** Vendor-specific stream behavior check; useful comparative baseline against other `ba*` vectors.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-bamq1_jvc_c`
- **Purpose & config:** JVC `bamq1` vector, `176x144`, 30 frames at `tb 1/25`.
- **Important symbols:** 30 CRC entries.
- **Dependencies / integration / risks / study notes:** Likely motion/quantization-focused variant; short but targeted conformance coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-bamq2_jvc_c`
- **Purpose & config:** JVC `bamq2` companion, same geometry/timebase, 30 frames.
- **Important symbols:** Distinct CRCs vs `bamq1`.
- **Dependencies / integration / risks / study notes:** Pairwise vector useful for regression bisect when only one `bamq*` fails.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-banm_mw_d`
- **Purpose & config:** MW `banm` variant, `176x144`, 100 frames.
- **Important symbols:** CRC stream mirrors `ba_mw_d` structure but with differing hashes.
- **Dependencies / integration / risks / study notes:** Detects behavior differences between close profile/tool variants; useful for parser/entropy changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-basqp1_sony_c`
- **Purpose & config:** Very short Sony `basqp1` sample, `176x144`, 4 frames.
- **Important symbols:** 4 CRC entries only.
- **Dependencies / integration / risks / study notes:** Fast smoke test; high risk of undercoverage, so failures are informative but passes are weak assurance.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-caba1_sony_d`
- **Purpose & config:** Sony `caba1` conformance clip, `176x144`, 50 frames.
- **Important symbols:** 50-frame CRC sequence.
- **Dependencies / integration / risks / study notes:** CABAC-family coverage with moderate length; useful for entropy decode regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-caba1_sva_b`
- **Purpose & config:** SVA counterpart to `caba1`, `176x144`, 17 frames.
- **Important symbols:** Compact CRC list.
- **Dependencies / integration / risks / study notes:** Cross-encoder diversity check; shorter stream limits deep state coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-caba2_sony_e`
- **Purpose & config:** Large Sony `caba2` vector, `176x144`, 300 frames.
- **Important symbols:** Long CRC run over many frame types.
- **Dependencies / integration / risks / study notes:** High-value regression oracle for CABAC decode stability over long GOP/state evolution.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-caba2_sva_b`
- **Purpose & config:** SVA `caba2` short form, `176x144`, 17 frames.
- **Important symbols:** 17 CRC entries.
- **Dependencies / integration / risks / study notes:** Vendor-different sanity clip; complements longer Sony test.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-caba3_sony_c`
- **Purpose & config:** Sony `caba3`, `176x144`, 300 frames.
- **Important symbols:** Long CRC table with broad variation.
- **Dependencies / integration / risks / study notes:** Another long CABAC reference; important for ensuring changes don’t only pass one `caba*` flavor.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-caba3_sva_b`
- **Purpose & config:** SVA `caba3`, `176x144`, 33 frames.
- **Important symbols:** Mid-size CRC sequence.
- **Dependencies / integration / risks / study notes:** Cross-vendor validation for `caba3` toolset; helps isolate vendor-specific failures.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-caba3_toshiba_e`
- **Purpose & config:** Toshiba `caba3` vector, `176x144`, 300 frames.
- **Important symbols:** Long CRC list; appears byte-for-byte aligned with other long 176x144 references in this batch.
- **Dependencies / integration / risks / study notes:** Useful duplicate-or-near-duplicate oracle for consistency, but duplication can reduce unique coverage if over-relied on.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabac_mot_fld0_full`
- **Purpose & config:** CABAC motion test (`fld0_full`), `720x480`, 30 frames.
- **Important symbols:** Field-oriented variant in filename; CRC baseline captures output.
- **Dependencies / integration / risks / study notes:** Exercises field-coded path; key risk area is interlaced handling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabac_mot_frm0_full`
- **Purpose & config:** CABAC motion frame-coded variant (`frm0_full`), `720x480`, 30 frames.
- **Important symbols:** Same dimensions as field/mbaff/picaff siblings with different hashes.
- **Dependencies / integration / risks / study notes:** Comparative anchor vs field/mbaff/picaff tests to catch mode-specific decode bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabac_mot_mbaff0_full`
- **Purpose & config:** CABAC motion MBAFF variant, `720x480`, 30 frames.
- **Important symbols:** `mbaff` in name identifies macroblock-adaptive frame/field coding path.
- **Dependencies / integration / risks / study notes:** Critical for interlaced macroblock decision logic; often fragile under parser/decoder refactors.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabac_mot_picaff0_full`
- **Purpose & config:** CABAC motion PicAFF variant, `720x480`, 30 frames.
- **Important symbols:** `picaff` mode encoded in filename.
- **Dependencies / integration / risks / study notes:** Completes interlace-mode matrix with `fld/frm/mbaff`; failures here can be mode-specific even when others pass.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabaci3_sony_b`
- **Purpose & config:** Sony `cabaci3` conformance sequence, `176x144`, 300 frames.
- **Important symbols:** Dense long CRC list.
- **Dependencies / integration / risks / study notes:** Strong long-run CABAC stress vector; good detector of entropy-state or reference-management regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabast3_sony_e`
- **Purpose & config:** Sony `cabast3` stream, `352x288`, 25 frames.
- **Important symbols:** Moderate resolution and short sequence.
- **Dependencies / integration / risks / study notes:** Useful targeted conformance clip; short length keeps runtime low but narrows temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabastbr3_sony_b`
- **Purpose & config:** `cabastbr3` sibling vector, `352x288`, 25 frames.
- **Important symbols:** Same envelope as `cabast3` with distinct CRC pattern.
- **Dependencies / integration / risks / study notes:** Pairwise comparison helps detect bitrate/bitstream-variation-specific decode differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cabref3_sand_d`
- **Purpose & config:** `cabref3` Sand reference stream, `352x288`, 50 frames.
- **Important symbols:** 50-frame CRC baseline.
- **Dependencies / integration / risks / study notes:** Likely reference-picture behavior coverage; medium length gives better predictor robustness than tiny clips.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cacqp3_sony_d`
- **Purpose & config:** Sony `cacqp3` vector, `176x144`, 50 frames.
- **Important symbols:** CRC sequence over 50 timestamps.
- **Dependencies / integration / risks / study notes:** Name suggests quantization/path variation; useful for checking decode fidelity under different coding pressure.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cafi1_sva_c`
- **Purpose & config:** SVA `cafi1` conformance clip, `720x480`, 33 frames.
- **Important symbols:** Higher-resolution CRC baseline.
- **Dependencies / integration / risks / study notes:** Good for SD-resolution pipeline coverage; short-to-mid length, so combine with longer vectors for stronger assurance.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cama1_sony_c`
- **Purpose & config:** Very short Sony `cama1` sample, `720x480`, 5 frames.
- **Important symbols:** Minimal CRC set.
- **Dependencies / integration / risks / study notes:** Fast gate for this vector family; low temporal depth means limited bug detection alone.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cama1_toshiba_b`
- **Purpose & config:** Toshiba `cama1` variant, `352x288`, 90 frames.
- **Important symbols:** Long-enough CRC run for medium stress.
- **Dependencies / integration / risks / study notes:** More substantial coverage than Sony’s 5-frame `cama1`; good for tool/parameter differences within same family.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cama1_vtc_c`
- **Purpose & config:** VTC `cama1` micro-clip, `720x480`, 4 frames.
- **Important symbols:** 4 CRC entries.
- **Dependencies / integration / risks / study notes:** Smoke-only scope; pass/fail useful but not comprehensive.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cama2_vtc_b`
- **Purpose & config:** VTC `cama2`, `720x576`, 4 frames.
- **Important symbols:** Different SD raster (`720x576`) from many `720x480` tests.
- **Dependencies / integration / risks / study notes:** Adds PAL-like dimension coverage; still very short.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cama3_sand_e`
- **Purpose & config:** Sand `cama3` sequence, `352x288`, 50 frames.
- **Important symbols:** 50 CRC lines.
- **Dependencies / integration / risks / study notes:** Balanced-length family member; useful for detecting family-specific drift not seen in tiny `cama1/2` samples.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-cama3_vtc_b`
- **Purpose & config:** VTC `cama3`, `720x576`, 4 frames.
- **Important symbols:** Tiny CRC baseline at larger raster.
- **Dependencies / integration / risks / study notes:** Quick mode/dimension check; weak for temporal-state regression coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-camaci3_sony_c`
- **Purpose & config:** Sony `camaci3`, `192x128`, 17 frames.
- **Important symbols:** Non-standard small raster + short CRC run.
- **Dependencies / integration / risks / study notes:** Good edge-case geometry test; short duration limits long-term decoder-state validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-camanl1_toshiba_b`
- **Purpose & config:** Toshiba `camanl1`, `352x288`, 90 frames.
- **Important symbols:** Consistent 0..89 CRC stream.
- **Dependencies / integration / risks / study notes:** Medium-length NAL-family coverage; useful baseline for comparing `camanl2` deltas.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-camanl2_toshiba_b`
- **Purpose & config:** Toshiba `camanl2` counterpart, same envelope (`352x288`, 90 frames).
- **Important symbols:** Similar structure with altered CRCs at selected frames.
- **Dependencies / integration / risks / study notes:** Differential pair with `camanl1` helps isolate sensitivity to specific syntax/tool changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-camanl3_sand_e`
- **Purpose & config:** Sand `camanl3`, `352x288`, 50 frames.
- **Important symbols:** Mid-length CRC list.
- **Dependencies / integration / risks / study notes:** Completes `camanl*` family coverage across vendors/variants; moderate stress depth.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-camasl3_sony_b`
- **Purpose & config:** Sony `camasl3`, `192x128`, 17 frames.
- **Important symbols:** Small-resolution short CRC sequence.
- **Dependencies / integration / risks / study notes:** Useful compact check for this stream class; geometry-specific edge behavior is likely the main value.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-camp_mot_mbaff_l30`
- **Purpose & config:** Motion/MBAFF conformance clip level `l30`, `720x480`, 30 frames.
- **Important symbols:** `mbaff` and `l30` encoded in filename; 30-frame CRC oracle.
- **Dependencies / integration / risks / study notes:** Tests MBAFF at one level constraint; key risk is interlace path regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-camp_mot_mbaff_l31`
- **Purpose & config:** Same family at level `l31`, `720x480`, 30 frames.
- **Important symbols:** Matching structure to `l30` with different CRCs.
- **Dependencies / integration / risks / study notes:** Level-variant pair catches issues triggered by level-specific constraints/bitstream properties.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canl1_sony_e`
- **Purpose & config:** Sony `canl1`, `176x144`, 50 frames.
- **Important symbols:** 50 CRC lines.
- **Dependencies / integration / risks / study notes:** Mid-length vendor baseline for `canl` family; useful cross-check against SVA/Toshiba versions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canl1_sva_b`
- **Purpose & config:** SVA `canl1`, `176x144`, 17 frames.
- **Important symbols:** Short CRC run.
- **Dependencies / integration / risks / study notes:** Fast variant check; lower temporal coverage than Sony/Toshiba counterparts.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-canl1_toshiba_g`
- **Purpose & config:** Toshiba `canl1`, `176x144`, long 300-frame reference.
- **Important symbols:** Extensive CRC stream (`0..299`).
- **Dependencies / integration / risks / study notes:** High-value long-form oracle for this family; best at detecting subtle cumulative decode regressions among the `canl1` set.

