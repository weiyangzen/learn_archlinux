# Research: sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_HIGH_TP_444_8BIT_RExt_Apple_2

Source group: `group-023662-244ab714d625`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RPS_B_qualcomm_5`
- Purpose: golden `framecrc` reference for HEVC **RPS** (reference picture set) behavior on a long 300-frame sequence.
- Key symbols/config: `#tb 1/25`, `416x240`, per-frame size `149760`, CRC-like hashes.
- Dependencies/integration/risk/study: validates decoder DPB/RPS logic via FATE byte-exact comparison; fragile to any decode-path drift, very good regression detector for temporal prediction changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RPS_C_ericsson_5`
- Purpose: shorter RPS conformance vector (40 frames), complementary vendor coverage.
- Key symbols/config: same 416x240/25fps layout and framecrc row format.
- Dependencies/integration/risk/study: catches RPS edge cases that do not appear in Qualcomm stream; small sample means fast CI, narrower motion-state coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RPS_D_ericsson_6`
- Purpose: RPS variant with 68 frames for another temporal structure.
- Key symbols/config: 416x240, `149760` byte raw frames, unique per-frame checksums.
- Dependencies/integration/risk/study: guards RPS transitions; useful when touching reference list construction or POC handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RPS_E_qualcomm_5`
- Purpose: second long-form Qualcomm RPS oracle (300 frames).
- Key symbols/config: identical container-level headers to RPS_B, different checksum sequence.
- Dependencies/integration/risk/study: broad temporal regression net; high sensitivity to subtle prediction/filter changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RPS_F_docomo_1`
- Purpose: Docomo-provided RPS case (50 frames).
- Key symbols/config: 416x240, 25fps, framecrc hashes.
- Dependencies/integration/risk/study: diversifies bitstream authoring assumptions; medium runtime with decent temporal complexity.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RQT_A_HHI_4`
- Purpose: validates **RQT** (residual quad-tree transform) path.
- Key symbols/config: 2 frames only, `832x480`, frame size `599040`.
- Dependencies/integration/risk/study: quick transform-path smoke check; low frame count limits coverage depth.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RQT_B_HHI_4`
- Purpose: second RQT conformance vector.
- Key symbols/config: same geometry/timebase as RQT_A, different hashes.
- Dependencies/integration/risk/study: catches transform partitioning differences across patterns.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RQT_C_HHI_4`
- Purpose: RQT variant C.
- Key symbols/config: 2-frame checksum baseline, 832x480.
- Dependencies/integration/risk/study: complements A/B for transform-branch coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RQT_D_HHI_4`
- Purpose: RQT variant D.
- Key symbols/config: same framecrc schema, different expected checksums.
- Dependencies/integration/risk/study: protects transform decode determinism.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RQT_E_HHI_4`
- Purpose: RQT variant E.
- Key symbols/config: 2-frame 832x480 reference.
- Dependencies/integration/risk/study: tiny but useful targeted guard for RQT logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RQT_F_HHI_4`
- Purpose: RQT variant F.
- Key symbols/config: same metadata, altered frame hashes.
- Dependencies/integration/risk/study: extra branch coverage for transform tree decisions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-RQT_G_HHI_4`
- Purpose: RQT variant G.
- Key symbols/config: 2-frame 832x480 oracle.
- Dependencies/integration/risk/study: broadens RQT pattern set despite minimal duration.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_A_MediaTek_4`
- Purpose: tests **SAO** filtering behavior.
- Key symbols/config: 60 frames at 416x240.
- Dependencies/integration/risk/study: sensitive to in-loop filter implementation details and SIMD rounding changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_A_RExt_MediaTek_1`
- Purpose: SAO in **RExt/high-resolution** context.
- Key symbols/config: 8 frames, very large `2560x1600`, frame size `24576000`.
- Dependencies/integration/risk/study: exercises high-throughput/high-bit-depth code paths; heavy memory bandwidth risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_B_MediaTek_5`
- Purpose: SAO variant B.
- Key symbols/config: 60 frames, `832x480`.
- Dependencies/integration/risk/study: medium-res filter regression coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_C_Samsung_4`
- Purpose: Samsung SAO case at low resolution.
- Key symbols/config: 60 frames, 416x240.
- Dependencies/integration/risk/study: useful for vendor-specific encoder bitstream style differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_C_Samsung_5`
- Purpose: SAO case at 1080p.
- Key symbols/config: 5 frames, `1920x1080`, size `3110400`.
- Dependencies/integration/risk/study: short but high-res check for SAO correctness/perf-sensitive paths.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_D_Samsung_4`
- Purpose: SAO variant D (60 frames).
- Key symbols/config: 416x240 framecrc reference.
- Dependencies/integration/risk/study: reinforces loop-filter stability across multiple streams.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_D_Samsung_5`
- Purpose: SAO D at 1080p.
- Key symbols/config: 5-frame 1920x1080 checksum set.
- Dependencies/integration/risk/study: short, high-res regression sentinel.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_E_Canon_4`
- Purpose: Canon SAO variant E.
- Key symbols/config: 16 frames at 416x240.
- Dependencies/integration/risk/study: modest-length SAO coverage with different encoder behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_F_Canon_3`
- Purpose: Canon SAO variant F.
- Key symbols/config: 16-frame framecrc pattern, 416x240.
- Dependencies/integration/risk/study: helps isolate SAO regressions not seen in Samsung/MediaTek vectors.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SAO_G_Canon_3`
- Purpose: Canon SAO variant G.
- Key symbols/config: same shape as SAO_F, different hashes.
- Dependencies/integration/risk/study: additional SAO feature-pattern coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SDH_A_Orange_3`
- Purpose: SDH conformance sample (2 frames).
- Key symbols/config: 1080p, frame size `3110400`.
- Dependencies/integration/risk/study: minimal runtime; good quick check but limited temporal stress.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SLICES_A_Rovi_3`
- Purpose: tests slice handling.
- Key symbols/config: 9 frames, `640x480`, `460800` bytes/frame.
- Dependencies/integration/risk/study: guards slice boundary decode and state carry-over.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SLIST_A_Sony_4`
- Purpose: tests short-term/long-term **reference list (SLIST)** behavior.
- Key symbols/config: 65 frames, 832x480.
- Dependencies/integration/risk/study: catches list-construction and reorder regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SLIST_B_Sony_8`
- Purpose: SLIST variant B.
- Key symbols/config: same 65-frame/832x480 shape, differing hash sequence.
- Dependencies/integration/risk/study: expands coverage of ref-list update patterns.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SLIST_C_Sony_3`
- Purpose: SLIST variant C.
- Key symbols/config: 65-frame checksum oracle.
- Dependencies/integration/risk/study: useful against subtle ref-list drift across GOP states.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SLIST_D_Sony_9`
- Purpose: SLIST variant D.
- Key symbols/config: 65 frames at 832x480.
- Dependencies/integration/risk/study: strengthens list-management regression detection.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SLPPLP_A_VIDYO_1`
- Purpose: Vidyo conformance case around SLP/PLP signaling.
- Key symbols/config: 33 frames, 416x240.
- Dependencies/integration/risk/study: baseline for this syntax area; compared exactly by framecrc.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-SLPPLP_A_VIDYO_2`
- Purpose: paired SLPPLP sample.
- Key symbols/config: same 33-frame checksum series as `_1`.
- Dependencies/integration/risk/study: likely duplicate-content variant for packaging/bitstream-level differences; confirms stable decoded output.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-STRUCT_A_Samsung_5`
- Purpose: structural conformance case (`STRUCT`) on stream organization.
- Key symbols/config: 60 frames, 416x240.
- Dependencies/integration/risk/study: guards parser/state-machine interactions beyond pure pixel tools.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-STRUCT_B_Samsung_4`
- Purpose: STRUCT variant B at 832x480.
- Key symbols/config: 60-frame framecrc reference.
- Dependencies/integration/risk/study: adds alternate structural patterns and temporal behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-STRUCT_B_Samsung_6`
- Purpose: additional STRUCT_B vector.
- Key symbols/config: 60 frames, notable repeated hashes in early frames (`0x10e6d882` repeated).
- Dependencies/integration/risk/study: repeated outputs are useful for detecting accidental state leakage between frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-TILES_A_Cisco_2`
- Purpose: validates HEVC **tiles** decoding.
- Key symbols/config: 100 frames, 1080p.
- Dependencies/integration/risk/study: stresses tile boundary processing and parallel-friendly decode paths.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-TILES_B_Cisco_1`
- Purpose: second tiles stream.
- Key symbols/config: 100 frames at 1920x1080.
- Dependencies/integration/risk/study: complements TILES_A for boundary and entropy-context transitions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-TMVP_A_MS_3`
- Purpose: tests **TMVP** (temporal motion vector prediction).
- Key symbols/config: 17 frames, 416x240.
- Dependencies/integration/risk/study: directly sensitive to motion vector predictor logic and colocated MV lookup.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-TSCL_A_VIDYO_5`
- Purpose: TSCL conformance case.
- Key symbols/config: 73 frames, 416x240.
- Dependencies/integration/risk/study: medium-length sequence for temporal/syntax interactions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-TSCL_B_VIDYO_4`
- Purpose: TSCL paired variant.
- Key symbols/config: 73 frames; shares first 33-frame pattern with some Vidyo streams, then diverges.
- Dependencies/integration/risk/study: good for detecting late-sequence divergence bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-TSKIP_A_MS_3`
- Purpose: tests transform-skip signaling/behavior.
- Key symbols/config: 17 frames, `1280x720`.
- Dependencies/integration/risk/study: protects transform bypass path; often affected by optimization changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-TUSIZE_A_Samsung_1`
- Purpose: tests transform-unit size handling.
- Key symbols/config: 5 frames, `2560x1600`, frame size `6144000`.
- Dependencies/integration/risk/study: high-res stress for TU partition/transform path.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-VPSID_A_VIDYO_1`
- Purpose: checks VPS ID handling in stream signaling.
- Key symbols/config: 33 frames, 416x240.
- Dependencies/integration/risk/study: confirms parameter-set selection doesn’t perturb decode output.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-VPSID_A_VIDYO_2`
- Purpose: paired VPSID sample.
- Key symbols/config: identical checksum sequence to `_1`.
- Dependencies/integration/risk/study: likely alternate encapsulation/bitstream organization with same decoded frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_A_ericsson_MAIN10_2`
- Purpose: tests **WPP** (wavefront parallel processing), Main10 profile.
- Key symbols/config: 48 frames, 416x240, frame size `299520` (10-bit 4:2:0).
- Dependencies/integration/risk/study: sensitive to row-parallel CABAC state propagation.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_A_ericsson_MAIN_2`
- Purpose: WPP on Main profile (8-bit counterpart to above).
- Key symbols/config: 48 frames, `149760` bytes/frame.
- Dependencies/integration/risk/study: compares profile-specific decode path behavior under same WPP tool.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_B_ericsson_MAIN10_2`
- Purpose: WPP variant B, Main10.
- Key symbols/config: 48 frames at 416x240.
- Dependencies/integration/risk/study: broadens wavefront edge-case coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_B_ericsson_MAIN_2`
- Purpose: WPP variant B, Main profile.
- Key symbols/config: matching geometry to MAIN10 version with 8-bit frame size.
- Dependencies/integration/risk/study: profile-pair regression triangulation.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_C_ericsson_MAIN10_2`
- Purpose: WPP variant C, Main10.
- Key symbols/config: 48-frame checksum oracle.
- Dependencies/integration/risk/study: wavefront state consistency check across another GOP structure.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_C_ericsson_MAIN_2`
- Purpose: WPP variant C, Main.
- Key symbols/config: 48 frames, 416x240.
- Dependencies/integration/risk/study: catches profile-specific WPP regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_D_ericsson_MAIN10_2`
- Purpose: WPP at narrow frame width (Main10).
- Key symbols/config: `64x240`, 48 frames, `46080` bytes/frame.
- Dependencies/integration/risk/study: narrow CTU-row geometry is valuable for boundary-condition bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_D_ericsson_MAIN_2`
- Purpose: WPP narrow-width Main profile.
- Key symbols/config: same `64x240`, 48 frames, `23040` bytes/frame.
- Dependencies/integration/risk/study: profile-pair check for narrow-frame handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_E_ericsson_MAIN10_2`
- Purpose: WPP variant E, Main10.
- Key symbols/config: `128x240`, 48 frames.
- Dependencies/integration/risk/study: intermediate narrow-width case, useful for row-start synchronization issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_E_ericsson_MAIN_2`
- Purpose: WPP variant E, Main.
- Key symbols/config: `128x240`, 48 frames, 8-bit frame size.
- Dependencies/integration/risk/study: complements Main10 for profile parity.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_F_ericsson_MAIN10_2`
- Purpose: WPP variant F, Main10.
- Key symbols/config: `192x240`, 48 frames.
- Dependencies/integration/risk/study: another geometry point to expose wavefront boundary bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_F_ericsson_MAIN_2`
- Purpose: WPP variant F, Main.
- Key symbols/config: `192x240`, 48 frames, `69120` bytes/frame.
- Dependencies/integration/risk/study: 8-bit counterpart for deterministic parity checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WPP_HIGH_TP_444_8BIT_RExt_Apple_2`
- Purpose: WPP + RExt high-throughput 4:4:4 8-bit path.
- Key symbols/config: 3 frames, `1024x768`, frame size `1179648` (matches 4:4:4).
- Dependencies/integration/risk/study: important for non-4:2:0 format support; easy to regress if code assumes subsampling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WP_A_MAIN10_Toshiba_3`
- Purpose: tests **weighted prediction** (WP) on Main10.
- Key symbols/config: long 256-frame sequence, 416x240, repeated hashes at some positions (intentional static/duplicate outputs).
- Dependencies/integration/risk/study: strong coverage for weighted pred arithmetic and rounding in 10-bit path.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WP_A_Toshiba_3`
- Purpose: WP A for Main profile.
- Key symbols/config: 256 frames, 416x240, analogous structure to MAIN10 variant.
- Dependencies/integration/risk/study: verifies weighted pred logic parity across bit depths.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WP_B_Toshiba_3`
- Purpose: WP B Main-profile vector.
- Key symbols/config: 256 frames, 416x240, rich checksum variation.
- Dependencies/integration/risk/study: expands weighted prediction branch coverage and long-run temporal stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-WP_MAIN10_B_Toshiba_3`
- Purpose: WP B Main10 counterpart.
- Key symbols/config: 256 frames, `299520` bytes/frame.
- Dependencies/integration/risk/study: catches 10-bit-specific weighting/offset regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-cip_B_NEC_3`
- Purpose: NEC CIP conformance sample.
- Key symbols/config: 5 frames at 416x240.
- Dependencies/integration/risk/study: short targeted check for this syntax/tool area.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ipcm_A_NEC_3`
- Purpose: tests **IPCM** decoding (variant A).
- Key symbols/config: single-frame checksum at 416x240.
- Dependencies/integration/risk/study: precise smoke test for raw PCM coding mode.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ipcm_B_NEC_3`
- Purpose: IPCM variant B.
- Key symbols/config: one-frame framecrc oracle.
- Dependencies/integration/risk/study: quick targeted parser/decoder validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ipcm_C_NEC_3`
- Purpose: IPCM variant C.
- Key symbols/config: one-frame checksum.
- Dependencies/integration/risk/study: complements A/B with minimal runtime.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ipcm_D_NEC_3`
- Purpose: IPCM variant D.
- Key symbols/config: single checksum row.
- Dependencies/integration/risk/study: small but strict oracle for PCM block handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ipcm_E_NEC_2`
- Purpose: IPCM variant E.
- Key symbols/config: one-frame 416x240 checksum.
- Dependencies/integration/risk/study: final lightweight IPCM coverage point.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-dv-rpu`
- Purpose: side-data dump reference for **Dolby Vision RPU** parsing from HEVC SEI/NAL data.
- Key symbols/config: frame blocks with `displaymatrix`, `Ambient viewing environment`, `Dolby Vision Metadata` fields (`rpu_type`, `mapping_idc`, polynomial/MMR coeffs, matrices, PQ range).
- Dependencies/integration/risk/study: integration point between HEVC decoder and metadata export APIs; highly brittle to metadata parser changes, essential for HDR workflow correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-extradata-reload`
- Purpose: validates decoder behavior when HEVC extradata/parameter sets are reloaded.
- Key symbols/config: `frame checksums` format with `MD5`, 4 frames at 128x128.
- Dependencies/integration/risk/study: protects parser state reset/update logic; hash type differs from framecrc tests.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-hdr-vivid-metadata`
- Purpose: validates extraction of **HDR Vivid (CUVA 005.1)** dynamic metadata plus mastering/content-light SEI.
- Key symbols/config: side-data types include mastering display, CLL, and detailed CUVA parameters (`tone_mapping_param_num`, spline and saturation gains).
- Dependencies/integration/risk/study: critical for metadata plumbing, not pixel decode; risk is schema/field-name drift in side-data serializers.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-hdr10-plus-metadata`
- Purpose: validates **HDR10+ (SMPTE 2094-40)** metadata parsing/output.
- Key symbols/config: mastering metadata + CLL + HDR10+ block (distribution percentiles, knee points, bezier anchors).
- Dependencies/integration/risk/study: ensures dynamic HDR metadata survives demux/decode pipeline.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-monochrome-crop`
- Purpose: verifies monochrome HEVC cropping and reported frame/stream dimensions.
- Key symbols/config: frame and stream both report `384x240`; includes unregistered SEI side data.
- Dependencies/integration/risk/study: guards crop-window application and monochrome format handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-mv-ltr`
- Purpose: tests motion vectors with **long-term references (LTR)**.
- Key symbols/config: 63 frames, `2048x1536`, `1/60` timebase.
- Dependencies/integration/risk/study: stresses DPB long-term marking/use; sensitive to POC/ref-list bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-mv-nuh-layer-id`
- Purpose: validates decode across NAL `nuh_layer_id` usage.
- Key symbols/config: 10 frames, 128x128.
- Dependencies/integration/risk/study: parser-level compliance check for layered signaling fields.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-mv-position`
- Purpose: checks motion-vector side-output position consistency.
- Key symbols/config: dual-stream framecrc output (`stream 0` and `stream 1`) at 1080p, 11 frame pairs.
- Dependencies/integration/risk/study: integration between decoded video and MV visualization/aux stream; stream-index mapping must remain stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-mv-switch`
- Purpose: tests runtime switching between full-res decode stream and MV-related auxiliary stream.
- Key symbols/config: two stream headers (`416x240` and `128x128`), interleaved rows with stream index switching across timeline.
- Dependencies/integration/risk/study: catches demux/decode stream-routing bugs and state corruption during stream toggles.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-paired-fields`
- Purpose: validates interlaced field pairing metadata.
- Key symbols/config: 4 `[FRAME]` blocks with `interlaced_frame=1`, alternating `top_field_first`.
- Dependencies/integration/risk/study: metadata-only correctness for field order signaling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-paramchange-yuv420p-yuv420p10`
- Purpose: validates parameter/pixfmt change handling across a long stream.
- Key symbols/config: 266-frame checksum list, unusual `1056x8440` output geometry, large frame size `13368960`.
- Dependencies/integration/risk/study: high-value regression test for dynamic format changes and reinit paths; unusual geometry makes assumptions about standard frame sizes risky.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-pir`
- Purpose: PIR (periodic intra refresh) conformance decode check.
- Key symbols/config: 10 frames at 1080p, `1/50` timebase, `sar 1/1`.
- Dependencies/integration/risk/study: validates gradual intra refresh behavior without full keyframe reliance.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-skiploopfilter`
- Purpose: validates decode output with loop-filter skipping behavior.
- Key symbols/config: `MD5` frame checksums, 5 frames, 1080p.
- Dependencies/integration/risk/study: targeted filter-control regression detector; hash mismatch can indicate filter flag handling bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-small422chroma`
- Purpose: sanity check for small sample in **4:2:2 chroma** path.
- Key symbols/config: single 4K frame (`3840x2160`) at `1/50`, large raw size `33177600`.
- Dependencies/integration/risk/study: important format-coverage sentinel; one-frame scope means low temporal coverage but strong pixel-format guard.

