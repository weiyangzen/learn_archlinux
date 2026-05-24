# Research: sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ADJUST_IPRED_ANGLE_A_RExt_Mitsubishi_1

Source group: `group-023660-acef24a81ec5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-nl2_sony_h`
- Purpose: Golden frame-checksum reference for H.264 conformance stream `nl2_sony_h`.
- Key config: `rawvideo`, `176x144`, `tb 1/25`, ~300 frames, per-frame CRC list.
- Integration/risk/study: Used by FATE decode regression; any decoder math/reordering change will flip CRCs.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-nl3_sva_e`
- Purpose: Reference decode output for SVA `nl3` conformance clip.
- Key config: `176x144`, `tb 1/25`, short 33-frame checksum series.
- Integration/risk/study: Validates exact pixel output; short sequence is sensitive to first-GOP handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-nlmq1_jvc_c`
- Purpose: H.264 conformance checksum baseline (`nlmq1_jvc_c`).
- Key config: `176x144`, `tb 1/25`, 30 frames.
- Integration/risk/study: Tracks motion/quantization behavior against known-good decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-nlmq2_jvc_c`
- Purpose: Companion conformance baseline to `nlmq1`.
- Key config: Same geometry/timebase, different per-frame CRC evolution.
- Integration/risk/study: Helps catch subtle profile/tooling differences across near-identical vectors.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-nrf_mw_e`
- Purpose: Conformance reference for `nrf_mw_e`.
- Key config: `176x144`, `tb 1/25`, 100-frame checksum list.
- Integration/risk/study: Longer run catches drift/accumulated reference errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sharp_mp_field_1_b`
- Purpose: Interlaced/field-coded H.264 conformance baseline.
- Key config: `720x480`, `tb 1/25`, 15 frames, frame size `518400`.
- Integration/risk/study: Field ordering/deinterlace-path changes can break these CRCs.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sharp_mp_field_2_b`
- Purpose: Variant 2 of Sharp field conformance.
- Key config: Same header as field_1, different CRC sequence from frame 1 onward.
- Integration/risk/study: Distinguishes decode behavior among related field streams.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sharp_mp_field_3_b`
- Purpose: Variant 3 of Sharp field conformance.
- Key config: `720x480`, `tb 1/25`, 15 checksums.
- Integration/risk/study: Useful to verify robust handling across multiple field bitstreams.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sharp_mp_paff_1r2`
- Purpose: PAFF conformance checksum reference (Sharp).
- Key config: `720x480`, 15 frames, frame-structured CRC list.
- Integration/risk/study: Exercises picture-adaptive frame/field decode path.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sharp_mp_paff_2r`
- Purpose: Second PAFF conformance variant.
- Key config: Same first 7 CRCs as `_1r2`, diverges later.
- Integration/risk/study: Good for spotting branch-specific PAFF regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sl1_sva_b`
- Purpose: SVA `sl1` conformance reference.
- Key config: `176x144`, 33 frames, `tb 1/25`.
- Integration/risk/study: Baseline for low-resolution decode correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-slice2_field_aurora4`
- Purpose: Slice/field conformance baseline (`aurora4`).
- Key config: `352x288`, `tb 1001/15000`, `sar 128/117`, 50 frames.
- Integration/risk/study: Mix of non-integer rate + non-square SAR tests timestamp/display metadata handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sva_ba1_b`
- Purpose: SVA base/BA1 conformance output reference.
- Key config: `176x144`, 17 frames.
- Integration/risk/study: Guards decode determinism on short GOP material.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sva_ba2_d`
- Purpose: SVA BA2 variant reference.
- Key config: Same shape/frame count as BA1, distinct CRC path.
- Integration/risk/study: Pairwise comparison catches parser/entropy differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sva_base_b`
- Purpose: SVA base profile baseline.
- Key config: `176x144`, 17 frames.
- Integration/risk/study: Core baseline stream for simple H.264 feature set.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sva_cl1_e`
- Purpose: SVA CL1 conformance reference.
- Key config: `176x144`, 50 frames.
- Integration/risk/study: Longer sequence increases confidence in sustained reference management.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sva_fm1_e`
- Purpose: SVA FM1 conformance baseline.
- Key config: `176x144`, 17 frames.
- Integration/risk/study: Focused regression check for this toolset variant.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sva_nl1_b`
- Purpose: SVA NL1 conformance output.
- Key config: `176x144`, 17 frames.
- Integration/risk/study: Used with NL2 pair to verify specific coding tools.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-conformance-sva_nl2_e`
- Purpose: SVA NL2 conformance output.
- Key config: Same geometry/count as NL1, different checksums.
- Integration/risk/study: Detects regressions that only appear in alternate nonlinearity vector.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-crop-to-container`
- Purpose: Validates container-level crop interpretation.
- Key config: Frame-checksum v2, `MD5`, single `1920x1080` frame.
- Integration/risk/study: One-frame oracle; tiny changes in crop logic fail immediately.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-direct-bff`
- Purpose: Tests direct mode with bottom-field-first behavior.
- Key config: `720x484`, `sar 1:1`, sparse frame indices (0..9,12).
- Integration/risk/study: Missing indices imply reordering/selection semantics; timestamp handling is key.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-dts_5frames`
- Purpose: ffprobe-style frame metadata reference for DTS/PTS.
- Key config: 5 frames, `512x256`, I + P frames, `duration=166` ticks.
- Integration/risk/study: Checks timestamp propagation and frame typing, not checksum-only decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-encparams`
- Purpose: Reference dump of `AVVideoEncParams` side data.
- Key config: Frame QP, delta QP tables, `nb_blocks=396`, full block grid listing.
- Integration/risk/study: Sensitive to encoder side-data layout/version changes; strong API-contract test.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-extradata-reload`
- Purpose: Ensures extradata reload/reinit correctness.
- Key config: MD5 checksums, `256x128`, 4 decoded frames.
- Integration/risk/study: Catches stale parameter-set usage across reconfiguration points.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-extreme-plane-pred`
- Purpose: Stress test for extreme intra plane prediction.
- Key config: MD5 list, `352x288`, 100 frames.
- Integration/risk/study: High sensitivity to prediction arithmetic/overflow differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-interlace-crop`
- Purpose: Validates interaction of interlace + cropping.
- Key config: `640x360`, 3-frame CRC list.
- Integration/risk/study: Confirms output dimensions/chroma placement under interlaced crop paths.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-intra-refresh-recovery`
- Purpose: Tests recovery behavior during intra-refresh.
- Key config: `320x240`, 10 frames.
- Integration/risk/study: Useful for error-concealment/recovery regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-invalid-ref-mod`
- Purpose: Decoder robustness test for invalid reference modification syntax.
- Key config: `1920x1080`, `tb 1001/24000`, 10 frames.
- Integration/risk/study: Ensures graceful handling while preserving deterministic output.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-lossless`
- Purpose: Lossless H.264 decode reference.
- Key config: `640x480`, `tb 83333/5000000`, 10 frames.
- Integration/risk/study: Bit-exact path; any transform/quant bypass error is exposed.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-missing-frame`
- Purpose: Missing-frame/concealment behavior reference.
- Key config: `1440x1080`, repeated checksum `0x887ffae2` across frames 10–28.
- Integration/risk/study: Repetition is intentional oracle for conceal/freeze behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-mixed-nal-coding`
- Purpose: Mixed NAL unit coding mode regression.
- Key config: `720x480`, `sar 40/33`, 5 frames.
- Integration/risk/study: Verifies parser robustness when NAL coding modes vary.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-ref-pic-mod-overflow`
- Purpose: Reference picture modification overflow handling.
- Key config: `1920x1080`, 20 frames.
- Integration/risk/study: Safety-critical parser/DPB bound checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-reinit-large_420_8-to-small_420_8`
- Purpose: Decoder reinit across resolution change.
- Key config: Output shown at `352x288`, 100-frame checksum series.
- Integration/risk/study: Checks context teardown/realloc and continuity after size switch.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-reinit-small_420_8-to-large_444_10`
- Purpose: Reinit across both size and pixel-format/bit-depth change.
- Key config: Long 100-frame list; midpoint matches other reinit vectors.
- Integration/risk/study: Strong guard against stale format assumptions and buffer mis-sizing.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-reinit-small_420_9-to-small_420_8`
- Purpose: Reinit from 9-bit to 8-bit.
- Key config: 100 frames; latter half aligns with known 8-bit baseline sequence.
- Integration/risk/study: Verifies downshift/reinit path and metadata reset.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-reinit-small_422_9-to-small_420_9`
- Purpose: Reinit with chroma subsampling change (4:2:2→4:2:0) at 9-bit.
- Key config: 100 frames; second half matches another vector for continuity checks.
- Integration/risk/study: Catches chroma plane stride/layout transition bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-skip-nointra`
- Purpose: Skip policy test (no intra handling) with A/V container.
- Key config: Stream 1 audio packets mostly zero-hash + one terminal non-zero; only one video frame at index 45.
- Integration/risk/study: Ensures skip logic preserves expected packet/frame selection and mux sync.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-skip-nokey`
- Purpose: Skip policy test (no keyframe decode) with A/V stream.
- Key config: Same observed output pattern as `skip-nointra`.
- Integration/risk/study: Confirms skip criterion behavior and stable output contract.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-timecode`
- Purpose: H.264 timecode-related decode checksum reference.
- Key config: `352x288`, `tb 1/30`, `sar 128/117`, 300 frames.
- Integration/risk/study: Long timeline validates timestamp/frame stepping consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-twofields-packet`
- Purpose: Ensures correct decode when a packet carries two fields.
- Key config: `1920x1080`, 30 frames.
- Integration/risk/study: Targets packetization/field pairing logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-unescaped-extradata`
- Purpose: Robustness against unescaped H.264 extradata.
- Key config: `320x176`, 10 frames.
- Integration/risk/study: Parser hardening; catches AnnexB/AVCC edge handling issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264-xavc-4389`
- Purpose: Regression for XAVC issue ticket 4389.
- Key config: Dual stream output: `1920x1080` video + mono PCM audio, interleaved packets.
- Integration/risk/study: Validates demux/decode interleave stability and stream-level timing.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264_mp4toannexb_ticket2991`
- Purpose: Bitstream filter regression for ticket 2991.
- Key config: Includes expected output file MD5/size, extradata hash, packet timeline with flags.
- Integration/risk/study: Strong oracle for `h264_mp4toannexb` conversion correctness and timestamp retention.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264_mp4toannexb_ticket5927`
- Purpose: Ticket 5927 regression for same BSF.
- Key config: Negative DTS start, undefined PTS sentinel values, extradata hash and packet checks.
- Integration/risk/study: Tests pathological timing metadata handling during conversion.

### `sources/multimedia/ffmpeg/tests/ref/fate/h264_mp4toannexb_ticket5927_2`
- Purpose: Duplicate/alternate input path for ticket 5927 behavior.
- Key config: Same expected checks as previous file.
- Integration/risk/study: Ensures deterministic behavior across equivalent source variants.

### `sources/multimedia/ffmpeg/tests/ref/fate/hap-alpha-only-nosnappy-128x72`
- Purpose: Hap alpha-only decode baseline without Snappy.
- Key config: Single frame, `128x72`.
- Integration/risk/study: Minimal oracle for alpha-only path.

### `sources/multimedia/ffmpeg/tests/ref/fate/hap-alpha-only-snappy-127x71`
- Purpose: Hap alpha-only decode baseline with Snappy.
- Key config: Single `127x71` frame checksum.
- Integration/risk/study: Validates decompression + odd-size handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hap-chunk`
- Purpose: Hap chunk-level decoding reference.
- Key config: `64x64`, one frame.
- Integration/risk/study: Isolates chunk parser/decoder behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hap1`
- Purpose: Hap1 profile decode baseline.
- Key config: `640x480`, unusual `tb 62/2997`, one frame.
- Integration/risk/study: Confirms profile-specific decode path.

### `sources/multimedia/ffmpeg/tests/ref/fate/hap5`
- Purpose: Hap5 profile decode baseline.
- Key config: `640x480`, `tb 1/30`, one frame.
- Integration/risk/study: Cross-profile regression check.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-extract-nosnappy-to-hapalphaonly-mov`
- Purpose: Packet/stream metadata reference for extracting HapQA alpha plane to HapAlphaOnly MOV.
- Key config: `PACKET` block + `STREAM` block (`codec_tag HapA`, `pix_fmt gray`, coded vs display size).
- Integration/risk/study: Tests mux metadata correctness, not only pixel output.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-extract-nosnappy-to-hapq-mov`
- Purpose: Metadata reference for extracting HapQA color to HapQ MOV.
- Key config: `codec_tag HapY`, `pix_fmt rgb0`, packet hash and stream tags.
- Integration/risk/study: Verifies codec-tag/profile mapping and container descriptors.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-extract-snappy1-to-hapalphaonly`
- Purpose: Snappy-compressed HapQA extraction to HapAlphaOnly bitstream.
- Key config: Single packet-like checksum line, `codec_id hap`, `F=0x11`.
- Integration/risk/study: Confirms extractor + compression mode compatibility.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-extract-snappy1-to-hapq`
- Purpose: Snappy1 extraction to HapQ.
- Key config: Same geometry as above, different output size/hash.
- Integration/risk/study: Checks color-plane extraction correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-extract-snappy16-to-hapalphaonly`
- Purpose: Snappy16 variant extraction to HapAlphaOnly.
- Key config: Single-frame hap packet checksum.
- Integration/risk/study: Ensures chunk count/compression variant handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-extract-snappy16-to-hapq`
- Purpose: Snappy16 extraction to HapQ.
- Key config: Single-frame packet checksum baseline.
- Integration/risk/study: Paired with alpha-only variant for complete QA split coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-nosnappy-127x71`
- Purpose: Decoded rawvideo oracle for HapQA without Snappy.
- Key config: `127x71`, one frame.
- Integration/risk/study: Baseline for comparing compressed/uncompressed modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-snappy1-127x71`
- Purpose: Decoded oracle for Snappy1 HapQA.
- Key config: Same checksum as nosnappy case.
- Integration/risk/study: Demonstrates compression should be lossless at decode output level.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapqa-snappy16-127x71`
- Purpose: Decoded oracle for Snappy16 HapQA.
- Key config: Same one-frame checksum as other HapQA variants.
- Integration/risk/study: Confirms output invariance across compression modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/hapy`
- Purpose: HapY profile decode baseline.
- Key config: `640x480`, one frame, `tb 62/2997`.
- Integration/risk/study: Complements Hap1/Hap5 profile coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hash`
- Purpose: Canonical output vectors for multiple hash algorithms.
- Key config: MD5, murmur3, RIPEMD*, SHA*, CRC32, adler32 in hex/bin/base64 forms.
- Integration/risk/study: API/format contract test for ffmpeg hash muxer/filter output formatting.

### `sources/multimedia/ffmpeg/tests/ref/fate/hdr_dynamic_vivid_metadata`
- Purpose: Functional test log for dynamic HDR Vivid metadata helpers.
- Key config: `alloc`, default/init values, side-data creation, explicit OOM-path expectations.
- Integration/risk/study: Verifies library behavior and failure-path robustness.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-afd-tc-sei`
- Purpose: HEVC SEI side-data extraction reference.
- Key config: Repeated per-frame `Active format description` + `SMPTE 12-1 timecode`.
- Integration/risk/study: Ensures side-data parsing/export remains stable across frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-alpha`
- Purpose: HEVC with alpha channel decode reference.
- Key config: `480x270`, 50 frames, large per-frame payload.
- Integration/risk/study: Validates alpha-plane decode integration in HEVC path.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-bsf-dts2pts-cra`
- Purpose: BSF dts→pts remap regression on CRA stream.
- Key config: Input file MD5/size, extradata hash, extensive reordered DTS/PTS table incl tail micro-steps.
- Integration/risk/study: Critical for timestamp monotonicity/reorder correctness under CRA semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-bsf-dts2pts-idr`
- Purpose: Same BSF regression for IDR-based stream.
- Key config: Negative DTS lead-in, reordered PTS, long packet list with flags.
- Integration/risk/study: Cross-checks algorithm behavior for IDR GOP structure.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-bsf-dts2pts-idr-cra`
- Purpose: Mixed IDR/CRA variant for dts2pts.
- Key config: Similar structure to previous, distinct hashes/timing sequence.
- Integration/risk/study: Guards against corner regressions in hybrid GOP timing maps.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-cabac-tudepth`
- Purpose: Small targeted HEVC CABAC/TU depth decode check.
- Key config: Single `64x64` frame checksum.
- Integration/risk/study: Minimal fast oracle for entropy/partition logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-color-reserved`
- Purpose: HEVC color metadata reserved-value handling reference.
- Key config: Single `2560x1600` frame checksum.
- Integration/risk/study: Confirms reserved color signaling does not break decode output.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-ADJUST_IPRED_ANGLE_A_RExt_Mitsubishi_1`
- Purpose: HEVC RExt conformance vector for adjusted intra prediction angle.
- Key config: `1920x1080`, 3 frames.
- Integration/risk/study: Focused on intra prediction arithmetic in RExt path.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMP_A_Samsung_4`
- Purpose: HEVC AMP conformance reference (Samsung set A/4).
- Key config: `2560x1600`, 60 frames.
- Integration/risk/study: Exercises asymmetric motion partitioning at high resolution.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMP_A_Samsung_6`
- Purpose: AMP conformance variant A/6.
- Key config: `2560x1600`, 60 frames, different checksum trajectory.
- Integration/risk/study: Paired variant broadens AMP scenario coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMP_B_Samsung_4`
- Purpose: AMP conformance variant B/4.
- Key config: `2560x1600`, 60 frames.
- Integration/risk/study: Distinguishes alternative AMP coding decisions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMP_B_Samsung_6`
- Purpose: AMP conformance variant B/6.
- Key config: Same geometry/frame count as B/4.
- Integration/risk/study: Regression net for another Samsung AMP branch.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMP_D_Hisilicon`
- Purpose: HiSilicon AMP conformance sequence.
- Key config: `1920x1080`, 100 frames.
- Integration/risk/study: Long run catches DPB and motion-comp accumulation errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMP_E_Hisilicon`
- Purpose: HiSilicon AMP E variant conformance.
- Key config: `1920x1080`, 100 frames.
- Integration/risk/study: Companion vector for vendor-specific AMP edge behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMP_F_Hisilicon_3`
- Purpose: HiSilicon AMP F variant.
- Key config: `1920x1080`, 100 frames.
- Integration/risk/study: Extends AMP coverage with another vendor bitstream profile.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMVP_A_MTK_4`
- Purpose: HEVC AMVP conformance (MTK A/4).
- Key config: `416x240`, 30 frames.
- Integration/risk/study: Tests advanced motion vector prediction behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMVP_B_MTK_4`
- Purpose: AMVP MTK B/4 variant.
- Key config: `416x240`, 41 frames.
- Integration/risk/study: Longer sequence strengthens AMVP regression sensitivity.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMVP_C_Samsung_4`
- Purpose: AMVP Samsung C/4 conformance.
- Key config: `832x480`, 60 frames.
- Integration/risk/study: Vendor cross-check for AMVP implementation differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-AMVP_C_Samsung_6`
- Purpose: AMVP Samsung C/6 variant.
- Key config: `832x480`, 60 frames.
- Integration/risk/study: Confirms stability across alternative AMVP coding structures.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-BUMPING_A_ericsson_1`
- Purpose: HEVC DPB bumping behavior conformance.
- Key config: `416x240`, 49 frames.
- Integration/risk/study: Primarily validates output order and buffer release policy.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CAINIT_A_SHARP_4`
- Purpose: CABAC init conformance stream (Sharp A/4).
- Key config: `832x480`, 50 frames.
- Integration/risk/study: Sensitive to context initialization/state reset logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CAINIT_B_SHARP_4`
- Purpose: CABAC init Sharp B/4 variant.
- Key config: Same header/frame count; altered CRC pattern.
- Integration/risk/study: Paired A/B isolates CABAC init variant effects.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CAINIT_C_SHARP_3`
- Purpose: CABAC init Sharp C/3.
- Key config: `832x480`, 50 frames; first two frame checksums identical.
- Integration/risk/study: Repeated early frames are intentional expected behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CAINIT_D_SHARP_3`
- Purpose: CABAC init Sharp D/3.
- Key config: Same pattern shape as C/3 with different checksums.
- Integration/risk/study: Distinguishes alternate init table/flow behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CAINIT_E_SHARP_3`
- Purpose: CABAC init Sharp E/3.
- Key config: `832x480`, 50 frames; first two checksums identical.
- Integration/risk/study: Checks deterministic context setup in another variant.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CAINIT_F_SHARP_3`
- Purpose: CABAC init Sharp F/3.
- Key config: 50-frame checksum list with repeated first two frames.
- Integration/risk/study: Companion vector for CAINIT family.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CAINIT_G_SHARP_3`
- Purpose: CABAC init Sharp G/3.
- Key config: `832x480`, 50 frames.
- Integration/risk/study: Adds diversity to CAINIT coverage under same geometry.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CAINIT_H_SHARP_3`
- Purpose: CABAC init Sharp H/3.
- Key config: Same format and count as G, distinct CRC series.
- Integration/risk/study: Ensures no variant-specific context regression.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CIP_A_Panasonic_3`
- Purpose: HEVC constrained intra prediction conformance (Panasonic A/3).
- Key config: `416x240`, 2-frame reference.
- Integration/risk/study: Tiny vector, fast signal for CIP correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CIP_C_Panasonic_2`
- Purpose: Panasonic CIP C/2 variant.
- Key config: `416x240`, 2 frames.
- Integration/risk/study: Complements CIP_A with alternate intra behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-CONFWIN_A_Sony_1`
- Purpose: Conformance-window cropping test (Sony).
- Key config: Output `412x236` (cropped from coded), `tb 1001/30000`, 60 frames.
- Integration/risk/study: Validates conformance window application and displayed dimensions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DBLK_A_MAIN10_VIXS_3`
- Purpose: Deblocking conformance for Main10.
- Key config: `176x144`, 8 frames, large frame size due to 10-bit storage.
- Integration/risk/study: Targets deblock on higher bit depth.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DBLK_A_SONY_3`
- Purpose: Sony deblocking conformance vector A.
- Key config: `832x480`, 30 frames.
- Integration/risk/study: Detects filter strength/boundary condition regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DBLK_B_SONY_3`
- Purpose: Sony deblocking vector B.
- Key config: Same geometry/count as DBLK_A.
- Integration/risk/study: Variant pair isolates deblock-mode differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DBLK_C_SONY_3`
- Purpose: Sony deblocking vector C.
- Key config: `832x480`, 30 frames.
- Integration/risk/study: Additional coverage for deblock parameter combinations.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DBLK_D_VIXS_2`
- Purpose: VIXS deblocking conformance D.
- Key config: `1280x720`, 8 frames.
- Integration/risk/study: High-res deblock sanity check.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DBLK_E_VIXS_2`
- Purpose: VIXS deblocking conformance E.
- Key config: `1280x720`, 8 frames.
- Integration/risk/study: Companion to D/F/G for mode permutations.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DBLK_F_VIXS_2`
- Purpose: VIXS deblocking conformance F.
- Key config: `1280x720`, 8 frames.
- Integration/risk/study: Catches deblock differences in another encoded scenario.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DBLK_G_VIXS_2`
- Purpose: VIXS deblocking conformance G.
- Key config: Same checksums as DBLK_E in provided reference.
- Integration/risk/study: Intentional duplicate expectation can verify alias/equivalent vector handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DELTAQP_A_BRCM_4`
- Purpose: HEVC delta-QP conformance (Broadcom).
- Key config: `1920x1088`, 96 frames.
- Integration/risk/study: Strong test for CU-level QP delta parsing and application.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DELTAQP_B_SONY_3`
- Purpose: Sony delta-QP conformance B.
- Key config: `832x480`, 30 frames.
- Integration/risk/study: Targets quant-step adaptation behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/hevc-conformance-DELTAQP_C_SONY_3`
- Purpose: Sony delta-QP conformance C.
- Key config: `832x480`, 30 frames.
- Integration/risk/study: Companion vector to B for alternate delta-QP signaling paths.



