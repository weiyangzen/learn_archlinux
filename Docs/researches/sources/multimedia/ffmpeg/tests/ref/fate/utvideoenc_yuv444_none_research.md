# Research: sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv444_none

Source group: `group-023673-75880e1f4d42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv444_none`
- **Purpose:** Golden `frame checksums` reference for a UTVideo encoder case (`yuv444`, likely “none” predictor/mode).
- **Key config/symbols:** `#format frame checksums`, `#hash MD5`, `#extradata` MD5, `tb=1/25`, `352x288`, codec `utvideo`, 50 frames with per-frame byte size + MD5.
- **Dependencies/integration:** Used by FATE UTVideo encode test; validates bitstream side data (`extradata`) and decoded frame identity.
- **Risks/study notes:** Highly brittle to encoder bitstream or pixel-format changes; repeated near-constant frame sizes help spot drift while hashes catch exact regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/v210`
- **Purpose:** Golden decode/output reference for `v210`.
- **Key config/symbols:** `tb=1/50`, `rawvideo`, `1280x720`, one frame (`size 3686400`, checksum `0x8d5c3847`).
- **Dependencies/integration:** Exercises v210 path producing raw frame CRC.
- **Risks/study notes:** Single-frame oracle catches gross decode mismatch, but limited temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/v410dec`
- **Purpose:** Reference for v410 decode behavior.
- **Key config/symbols:** `tb=1/25`, `rawvideo`, `256x256`, single-frame CRC `0xfe11a6b0`.
- **Dependencies/integration:** Decoder regression check for v410 sample.
- **Risks/study notes:** One-frame coverage; good for format unpacking correctness, weak for motion/temporal bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/v410enc`
- **Purpose:** Encoder reference artifact for v410 encoding path.
- **Key config/symbols:** Single MD5 string `465bcc...`.
- **Dependencies/integration:** Likely hash of encoded file/bitstream in FATE encode test.
- **Risks/study notes:** Opaque without metadata; any container/header nondeterminism can cause churn.

### `sources/multimedia/ffmpeg/tests/ref/fate/vb`
- **Purpose:** Multi-frame rawvideo checksum reference for `vb` sample.
- **Key config/symbols:** `tb=1/12`, `320x240`, 36 frames, fixed per-frame size `230400`, varying CRCs.
- **Dependencies/integration:** Decoder output oracle for this codec/sample route.
- **Risks/study notes:** Constant size + changing CRC implies stable format, dynamic content; good temporal regression coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/vble`
- **Purpose:** Reference for `vble` decode/output sequence.
- **Key config/symbols:** `tb=1001/30000`, `1280x720`, 4 raw frames (`1382400` each), per-frame CRC.
- **Dependencies/integration:** Validates vble decoding and timestamp basis.
- **Risks/study notes:** Short sequence; catches major decode mismatches, less robust for long-GOP issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/vbn-dxt1`
- **Purpose:** Quality metric reference for DXT1 path in `vbn` test.
- **Key config/symbols:** `lavfi.psnr.*` metrics; RGB ~32–34 dB, alpha very poor (`~4.86 dB`) and high MSE.
- **Dependencies/integration:** Depends on lavfi PSNR filter output formatting.
- **Risks/study notes:** Indicates expected alpha loss for DXT1; failures may come from metric formatting or colorspace handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/vbn-dxt5`
- **Purpose:** PSNR reference for DXT5 path.
- **Key config/symbols:** Similar RGB PSNR to DXT1, alpha near-lossless (`~85.5 dB`, tiny MSE), avg PSNR ~34.2.
- **Dependencies/integration:** Compression quality regression oracle for DXT5 alpha preservation.
- **Risks/study notes:** Sensitive to rounding/PSNR computation changes; clearly contrasts with DXT1 alpha behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/vbn-raw-rgb24`
- **Purpose:** Baseline “no-loss” PSNR reference for raw RGB24.
- **Key config/symbols:** All channel MSE `0`, PSNR `inf`.
- **Dependencies/integration:** Sanity check for lossless/raw handling in vbn pipeline.
- **Risks/study notes:** Any nonzero error signals conversion/packing bug immediately.

### `sources/multimedia/ffmpeg/tests/ref/fate/vbn-raw-rgba`
- **Purpose:** Baseline “no-loss” PSNR for raw RGBA including alpha.
- **Key config/symbols:** R/G/B/A all MSE `0`, PSNR `inf`.
- **Dependencies/integration:** Verifies full-channel identity in RGBA path.
- **Risks/study notes:** Strong canary for accidental alpha premultiplication/format conversion.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1-ism`
- **Purpose:** VC-1 in ISM/container decode reference.
- **Key config/symbols:** `tb=1/24`, `240x104`, `sar=156/156`, 121 frames with per-frame CRC.
- **Dependencies/integration:** VC-1 parser/decoder plus demux timing behavior.
- **Risks/study notes:** Dense temporal oracle; non-monotonic/broken DTS or bitstream parser changes show quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1_ilaced_twomv`
- **Purpose:** VC-1 interlaced/two-motion-vector test reference.
- **Key config/symbols:** `tb=1001/30000`, `1920x1080`, 13 frames, constant frame size `3110400`.
- **Dependencies/integration:** Exercises interlaced VC-1 decode path.
- **Risks/study notes:** Small frame count; focuses on interlace-specific decode correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1_sa00040`
- **Purpose:** VC-1 conformance sample `sa00040` output oracle.
- **Key config/symbols:** `176x144`, `tb=1/25`, repeated CRC plateaus across frames.
- **Dependencies/integration:** VC-1 decoder reference against known sample behavior.
- **Risks/study notes:** Repeated frames make freeze behavior testable; short clip limits edge-case scope.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1_sa00050`
- **Purpose:** VC-1 sample `sa00050` decode reference.
- **Key config/symbols:** `320x240`, 30 frames, several repeated CRC runs then transitions.
- **Dependencies/integration:** Checks frame-repeat and normal decode transitions.
- **Risks/study notes:** Useful for reference-frame reuse regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1_sa10091`
- **Purpose:** VC-1 sample `sa10091` output reference.
- **Key config/symbols:** `720x480`, 30 frames, many repeated CRC blocks.
- **Dependencies/integration:** Decoder behavior on mixed repeated/changed frames.
- **Risks/study notes:** Good for detecting deblock/ref-buffer changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1_sa10143`
- **Purpose:** VC-1 sample `sa10143` reference.
- **Key config/symbols:** `720x480`, 30-frame sequence, mostly unique CRC progression.
- **Dependencies/integration:** Broader per-frame variation than plateau-heavy samples.
- **Risks/study notes:** Better sensitivity to subtle pixel-level decode drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1_sa20021`
- **Purpose:** VC-1 sample `sa20021` decode oracle.
- **Key config/symbols:** `704x480`, 60 frames, multiple repeated CRC clusters.
- **Dependencies/integration:** Stresses longer VC-1 decode sequence.
- **Risks/study notes:** Strong temporal coverage; fragile to legitimate algorithmic behavior shifts.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1test_smm0005`
- **Purpose:** VC-1 test stream `smm0005` reference.
- **Key config/symbols:** `tb=1/1`, `720x480`, 24 frames with unique CRCs.
- **Dependencies/integration:** Decoder plus unusual integer timebase handling.
- **Risks/study notes:** Timebase differences can trigger incidental ref churn.

### `sources/multimedia/ffmpeg/tests/ref/fate/vc1test_smm0015`
- **Purpose:** VC-1 test stream `smm0015` reference.
- **Key config/symbols:** `tb=1/25`, `720x576`, 25 frames, varied CRCs.
- **Dependencies/integration:** PAL-size VC-1 decode path.
- **Risks/study notes:** Good complementary geometry/timebase coverage vs `smm0005`.

### `sources/multimedia/ffmpeg/tests/ref/fate/vcr1`
- **Purpose:** `vcr1` codec/sample decode reference.
- **Key config/symbols:** `tb=66099/1000000`, `176x144`, 128 frames.
- **Dependencies/integration:** Decoder + uncommon fractional timebase support.
- **Risks/study notes:** Long clip gives strong regression detection; timestamp handling is a likely failure point.

### `sources/multimedia/ffmpeg/tests/ref/fate/vcr2`
- **Purpose:** `vcr2` decode reference.
- **Key config/symbols:** `tb=1001/15000`, `176x144`, 157 frames.
- **Dependencies/integration:** Extended temporal decode oracle for vcr2 path.
- **Risks/study notes:** Large output set is high-signal but maintenance-heavy.

### `sources/multimedia/ffmpeg/tests/ref/fate/video_enc_params`
- **Purpose:** Textual unit-test reference for `av_video_enc_params_*` APIs.
- **Key config/symbols:** Verifies allocation, block access, side-data creation, codec types (`VP9/H264/MPEG2/NONE`), `delta_qp`.
- **Dependencies/integration:** Tied to libavutil/libavcodec video-enc-params ABI and test binary output.
- **Risks/study notes:** Output-string changes (format wording) can fail test even if semantics unchanged.

### `sources/multimedia/ffmpeg/tests/ref/fate/videoxl`
- **Purpose:** `videoxl` decode reference.
- **Key config/symbols:** `tb=71/500`, `188x128`, 40 frames; later repeated 3-frame CRC loop pattern.
- **Dependencies/integration:** Decoder correctness plus timing.
- **Risks/study notes:** Repeating tail suggests intentional loop/hold behavior worth preserving.

### `sources/multimedia/ffmpeg/tests/ref/fate/vmnc-16bit`
- **Purpose:** VMNC 16-bit decode reference.
- **Key config/symbols:** `tb=1/5`, `720x400`, 192 frames with long CRC series.
- **Dependencies/integration:** VMNC decoder path for 16-bit source.
- **Risks/study notes:** Very broad coverage; expensive to regenerate and sensitive to tiny pixel changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vmnc-32bit`
- **Purpose:** VMNC 32-bit decode reference.
- **Key config/symbols:** `1268x961`, sparse DTS values (non-consecutive), repeated CRC motifs.
- **Dependencies/integration:** VMNC decoder handling 32-bit frames and timing jumps.
- **Risks/study notes:** Nonlinear timestamps are key; parser/timing regressions likely surface here.

### `sources/multimedia/ffmpeg/tests/ref/fate/vorbis-1833-chapters`
- **Purpose:** Metadata extraction reference for Vorbis chapters (ticket/issue style test).
- **Key config/symbols:** 4 `[CHAPTER]` blocks with `time_base=1/1000`, start/end ms, title tags.
- **Dependencies/integration:** Demuxer metadata/chapter parsing and formatter.
- **Risks/study notes:** String and time formatting stability required; locale-independent output assumed.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp31`
- **Purpose:** VP3.1 decode output reference.
- **Key config/symbols:** `640x272`, `tb=1/25`, 114 frames.
- **Dependencies/integration:** VP3 decoder regression oracle.
- **Risks/study notes:** Long sequence catches drift in motion compensation/IDCT paths.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp4`
- **Purpose:** VP4 decode reference.
- **Key config/symbols:** `608x256`, `tb=1/24`, 24 frames.
- **Dependencies/integration:** VP4 decoder output integrity.
- **Risks/study notes:** Moderate coverage; good for codec family separation vs VP3/5/6/7.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp5`
- **Purpose:** VP5 decode reference.
- **Key config/symbols:** `512x304`, long sequence with long repeated CRC stretches then transitions.
- **Dependencies/integration:** VP5 decoder behavior across static and changing sections.
- **Risks/study notes:** Repetition helps detect stateful decode/reference corruption.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp60`
- **Purpose:** VP6.0 decode reference.
- **Key config/symbols:** `192x192`, unusual `tb=32767/982027`, 133 frames.
- **Dependencies/integration:** VP6 decoder + timestamp rational handling.
- **Risks/study notes:** Nonstandard timebase may expose rounding/ordering bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp60-interlace1`
- **Purpose:** VP6 interlace test #1 reference.
- **Key config/symbols:** `32x32`, `tb=1/23`, 151 frames, small frame size (`1536`).
- **Dependencies/integration:** Interlace-specific VP6 path on compact synthetic clip.
- **Risks/study notes:** Tiny resolution can amplify edge handling artifacts.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp60-interlace2`
- **Purpose:** VP6 interlace test #2 reference.
- **Key config/symbols:** `32x64`, `tb=200/2397`, 151 frames, per-frame size `3072`.
- **Dependencies/integration:** Complementary interlace case with different geometry/timebase.
- **Risks/study notes:** Good for field order/parity regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp61`
- **Purpose:** VP6.1 decode reference.
- **Key config/symbols:** `112x112`, same unusual VP6 timebase, 120 frames.
- **Dependencies/integration:** VP6 variant decoder correctness.
- **Risks/study notes:** Helps isolate behavior differences between VP6 profiles.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp6a`
- **Purpose:** VP6A (alpha-capable) decode reference including full frame payload.
- **Key config/symbols:** `300x180`, size `135000`, 93 frames.
- **Dependencies/integration:** VP6A decode path with alpha-inclusive output format.
- **Risks/study notes:** Sensitive to alpha plane decode and packing decisions.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp6a-skip_alpha`
- **Purpose:** VP6A decode reference when alpha is skipped.
- **Key config/symbols:** Same geometry/tb as `vp6a`, reduced frame size `81000`.
- **Dependencies/integration:** Tests decoder option/path that drops alpha.
- **Risks/study notes:** Directly comparable with `vp6a`; mismatch implies alpha-skip handling regression.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp6f`
- **Purpose:** VP6F decode reference.
- **Key config/symbols:** `112x80`, `tb=1/10`, 174 frames.
- **Dependencies/integration:** VP6F-specific bitstream decode checks.
- **Risks/study notes:** Long timeline improves confidence in reference buffer logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp7`
- **Purpose:** VP7 decode reference.
- **Key config/symbols:** `320x176`, `tb=1001/12000`, repeated CRC patterns.
- **Dependencies/integration:** VP7 decoder and timestamp path.
- **Risks/study notes:** Repetition likely intentional; protects against accidental frame-dedup side effects.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-2451`
- **Purpose:** VP8 regression test (likely tied to bug/issue 2451).
- **Key config/symbols:** `640x360`, many repeated CRC runs then changes.
- **Dependencies/integration:** VP8 decoder robustness for this specific stream pathology.
- **Risks/study notes:** Plateau-heavy sequence is useful for hang/freeze/refresh bug detection.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-sign-bias`
- **Purpose:** VP8 sign-bias handling regression reference.
- **Key config/symbols:** MD5 frame checksums, `854x480`, 9 output frames.
- **Dependencies/integration:** Motion-vector sign-bias logic in VP8 decoder.
- **Risks/study notes:** Small frame count but highly targeted semantic bug coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-size-change`
- **Purpose:** VP8 dynamic-resolution handling reference.
- **Key config/symbols:** Header lists `160x90`; 30 frame MD5 outputs.
- **Dependencies/integration:** Decoder reinit/resize behavior across stream changes.
- **Risks/study notes:** Size-change handling often fragile; this file is a key guardrail.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-001`
- **Purpose:** VP8 conformance vector #001 reference.
- **Key config/symbols:** `176x144`, `tb=1/30`, 29 frame MD5 checksums.
- **Dependencies/integration:** Standard VP8 decoder conformance suite integration.
- **Risks/study notes:** Exact MD5 matching enforces deterministic decode output.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-002`
- **Purpose:** VP8 conformance vector #002 reference.
- **Key config/symbols:** `176x144`, `tb=1/24`, 49 frames.
- **Dependencies/integration:** Expands VP8 coverage with different cadence.
- **Risks/study notes:** Larger vector improves temporal prediction coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-003`
- **Purpose:** VP8 conformance vector #003 reference.
- **Key config/symbols:** `176x144`, `tb=1/24`, 49 frames.
- **Dependencies/integration:** Additional bitstream feature coverage.
- **Risks/study notes:** Distinct hash path helps triangulate regression root cause by vector index.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-004`
- **Purpose:** VP8 conformance vector #004 reference.
- **Key config/symbols:** `176x144`, `tb=1/30`, 29 frames.
- **Dependencies/integration:** Decoder conformance regression slot.
- **Risks/study notes:** Different frame-rate from #002/#003 broadens parser/timestamp coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-005`
- **Purpose:** VP8 conformance vector #005 reference.
- **Key config/symbols:** `176x144`, `tb=1/24`, 49 frames.
- **Dependencies/integration:** VP8 feature/path validation.
- **Risks/study notes:** Good medium-length target for bisecting decode changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-006`
- **Purpose:** VP8 conformance vector #006 reference with odd dimensions.
- **Key config/symbols:** `175x143`, 48 frames.
- **Dependencies/integration:** Tests edge/cropping behavior for non-macroblock-aligned dimensions.
- **Risks/study notes:** Odd size is high-value for stride/crop bug detection.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-007`
- **Purpose:** VP8 conformance vector #007 reference.
- **Key config/symbols:** `176x144`, `tb=1/30`, 29 frames.
- **Dependencies/integration:** Continuation of VP8 conformance corpus.
- **Risks/study notes:** Shorter clip but still strong per-frame oracle.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-008`
- **Purpose:** VP8 conformance vector #008 (large-frame) reference.
- **Key config/symbols:** `1432x888`, 2 frames only.
- **Dependencies/integration:** Stresses large-frame decode/resource sizing.
- **Risks/study notes:** Minimal temporal depth; strong for buffer/stride correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-009`
- **Purpose:** VP8 conformance vector #009 reference.
- **Key config/symbols:** `176x144`, `tb=1/24`, 49 frames.
- **Dependencies/integration:** Decoder conformance coverage.
- **Risks/study notes:** Balanced length for regression signal.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-010`
- **Purpose:** VP8 conformance vector #010 reference.
- **Key config/symbols:** `320x240`, `tb=1/30`, 57 frames.
- **Dependencies/integration:** Larger working-set than 176x144 vectors.
- **Risks/study notes:** Helpful for motion-comp edge cases at higher macroblock count.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-011`
- **Purpose:** VP8 conformance vector #011 reference.
- **Key config/symbols:** `176x144`, `tb=1/30`, 29 frames.
- **Dependencies/integration:** VP8 conformance matrix entry.
- **Risks/study notes:** Combined with nearby vectors, supports targeted differential debugging.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-012`
- **Purpose:** VP8 conformance vector #012 reference.
- **Key config/symbols:** `176x144`, `tb=1/30`, 29 frames.
- **Dependencies/integration:** Decoder correctness under another coded-feature combination.
- **Risks/study notes:** Hash-only oracle; semantics require pairing with vector spec docs.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-013`
- **Purpose:** VP8 conformance vector #013 reference.
- **Key config/symbols:** `176x144`, `tb=1/30`, 29 frames.
- **Dependencies/integration:** Conformance coverage continuity.
- **Risks/study notes:** Good for confirming no drift after VP8 deblock/ref updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-014`
- **Purpose:** VP8 conformance vector #014 with odd dimensions.
- **Key config/symbols:** `175x143`, 49 frames.
- **Dependencies/integration:** Odd-size decode/cropping correctness.
- **Risks/study notes:** High value for boundary and plane alignment regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-015`
- **Purpose:** VP8 conformance vector #015 long reference.
- **Key config/symbols:** `320x240`, 260 frames (`0..259`).
- **Dependencies/integration:** Extended VP8 temporal stability oracle.
- **Risks/study notes:** Very high regression sensitivity; expensive to update and noisy if intended algorithm changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-016`
- **Purpose:** VP8 conformance vector #016 reference.
- **Key config/symbols:** `176x144`, `tb=1/30`, 29 frames.
- **Dependencies/integration:** Standard vector in conformance bundle.
- **Risks/study notes:** Useful pairwise comparison with #017 (similar start frame).

### `sources/multimedia/ffmpeg/tests/ref/fate/vp8-test-vector-017`
- **Purpose:** VP8 conformance vector #017 reference.
- **Key config/symbols:** `176x144`, `tb=1/30`, 29 frames.
- **Dependencies/integration:** Adjacent conformance case for feature variation.
- **Risks/study notes:** Shared first-frame hash with #016 can aid quick sanity checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-00`
- **Purpose:** VP9 quantizer sweep baseline `q=00` reference.
- **Key config/symbols:** `352x288`, `tb=1001/30000`, 2 frames MD5.
- **Dependencies/integration:** VP9 decoder + quantizer-specific encode/decode fixture.
- **Risks/study notes:** Forms anchor for incremental q-level comparisons.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-01`
- Same role as above for quantizer index `01`; two-frame MD5 oracle at same geometry/timebase; sensitive to any quantization/deblock behavioral drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-02`
- Quantizer index `02` reference; validates deterministic output progression across q sweep; regression triage benefits from neighboring-level diffs.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-03`
- Quantizer index `03` two-frame MD5 baseline; integrated in VP9 parameterized FATE matrix; brittle by design for pixel exactness.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-04`
- Quantizer `04` reference; same stream envelope (`352x288`, `1001/30000`); detects q-dependent reconstruction changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-05`
- Quantizer `05` reference; part of contiguous sweep; useful to spot monotonic/non-monotonic quality behavior regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-06`
- Quantizer `06` reference; two-frame MD5 check; ties decoder output to known encoder settings.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-07`
- Quantizer `07` reference; identical structural metadata, unique hashes; supports per-level bisecting.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-08`
- Quantizer `08` reference in VP9 q-sweep; catches subtle loop-filter/quantization shifts.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-09`
- Quantizer `09` two-frame oracle; integration and risks identical to adjacent q files.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-10`
- Quantizer `10` reference; same dependency on stable VP9 decode pipeline and deterministic fixture generation.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-11`
- Quantizer `11` reference; used to verify q-level-specific decoded frame identity.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-12`
- Quantizer `12` reference; two-frame MD5 at fixed metadata envelope.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-13`
- Quantizer `13` reference; part of comprehensive q sweep.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-14`
- Quantizer `14` reference; high-value when validating quantizer table or segmentation changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-15`
- Quantizer `15` reference; same structure and risk profile (exact-hash brittleness).

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-16`
- Quantizer `16` reference; two-frame deterministic output check.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-17`
- Quantizer `17` reference; matrix point for VP9 parameter consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-18`
- Quantizer `18` reference; assists in spotting off-by-one q mapping errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-19`
- Quantizer `19` reference; same dependencies and integration role.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-20`
- Quantizer `20` reference; two-frame MD5 oracle.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-21`
- Quantizer `21` reference; protects q-sweep continuity.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-22`
- Quantizer `22` reference; catches quantization/loopfilter output changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-23`
- Quantizer `23` reference; same fixed envelope and exact-hash semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-24`
- Quantizer `24` reference; one point in dense VP9 q regression grid.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-25`
- Quantizer `25` reference; two-frame MD5, decoder determinism guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-26`
- Quantizer `26` reference; useful for mid/high-q behavior comparison.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-27`
- Quantizer `27` reference; same role/risk profile.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-28`
- Quantizer `28` reference; supports sweep completeness and bisect granularity.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-29`
- Quantizer `29` reference; exact MD5 guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-30`
- Quantizer `30` reference; fixed two-frame output oracle.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-31`
- Quantizer `31` reference; matrix continuation.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-32`
- Quantizer `32` reference; same integration and dependency context.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-33`
- Quantizer `33` reference; catches shifts in quantizer scaling behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-34`
- Quantizer `34` reference; exact frame MD5 checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-35`
- Quantizer `35` reference; included in contiguous VP9 q range.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-36`
- Quantizer `36` reference; deterministic two-frame baseline.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-37`
- Quantizer `37` reference; same structural metadata and risk profile.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-38`
- Quantizer `38` reference; contributes to high-resolution quantizer regression map.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-39`
- Quantizer `39` reference; exact-hash oracle.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-40`
- Quantizer `40` reference; checks output under stronger quantization.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-41`
- Quantizer `41` reference; same integration role.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-42`
- Quantizer `42` reference; detects q-dependent decode output drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-43`
- Quantizer `43` reference; two-frame MD5 baseline.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-44`
- Quantizer `44` reference; part of upper-q sweep.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-45`
- Quantizer `45` reference; same dependency and brittleness characteristics.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-46`
- Quantizer `46` reference; precise output guard for this level.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-47`
- Quantizer `47` reference; matrix continuity.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-48`
- Quantizer `48` reference; upper-range quantization behavior checkpoint.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-49`
- Quantizer `49` reference; deterministic two-frame hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-50`
- Quantizer `50` reference; high-q regression point.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-51`
- Quantizer `51` reference; same test harness role.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-52`
- Quantizer `52` reference; output identity guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-53`
- Quantizer `53` reference; near-top q-level checkpoint.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-54`
- Quantizer `54` reference; fixed metadata/two MD5 frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-55`
- Quantizer `55` reference; high-q behavior oracle.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-56`
- Quantizer `56` reference; contributes to end-of-range coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-57`
- Quantizer `57` reference; same deterministic validation role.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-58`
- Quantizer `58` reference; penultimate-high range checkpoint.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-59`
- Quantizer `59` reference; exact output at very high quantization.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-60`
- Quantizer `60` reference; preserves expected decoder output near maximum q.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-61`
- Quantizer `61` reference; high-q regression anchor.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-62`
- Quantizer `62` reference; near-extreme quantization check.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-00-quantizer-63`
- **Purpose:** VP9 q-sweep terminal point `q=63` reference.
- **Key config/symbols:** same envelope (`352x288`, 2 frames, MD5 checks).
- **Dependencies/integration:** closes full 0–63 quantizer matrix in FATE.
- **Risks/study notes:** critical for catching clamping/off-by-one errors at quantizer maximum.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-01-sharpness-1`
- **Purpose:** VP9 sharpness parameter test (`sharpness=1`) reference.
- **Key config/symbols:** 10-frame sequence, same 352x288/timebase envelope.
- **Dependencies/integration:** Loop filter/sharpness handling in VP9 decoder.
- **Risks/study notes:** Parameter-sensitive; good for deblocking regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-01-sharpness-2`
- Same as above for sharpness level `2`; checks that output differs as expected from neighboring sharpness cases while remaining deterministic.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-01-sharpness-3`
- Sharpness level `3` reference; 10-frame MD5 oracle for VP9 filter behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-01-sharpness-4`
- Sharpness level `4` reference; integration/risk profile identical, with unique expected hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-01-sharpness-5`
- Sharpness level `5` reference; validates parameterized filtering across frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-01-sharpness-6`
- Sharpness level `6` reference; catches high-sharpness decode/filter drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-01-sharpness-7`
- Sharpness level `7` reference; top-of-range sharpness guardrail.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-08x08`
- **Purpose:** VP9 tiny-dimension stress test (`8x8`) reference.
- **Key config/symbols:** 10 frames, per-frame size `96`.
- **Dependencies/integration:** Decoder edge-case handling for minimal dimensions.
- **Risks/study notes:** High chance of stride/block-edge bugs; very valuable despite tiny frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-08x10`
- VP9 size-stress reference for `8x10`; validates odd-height handling with 10-frame MD5 sequence.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-08x16`
- VP9 size-stress `8x16` reference; confirms decode correctness when one dimension aligns, the other minimal.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-08x18`
- VP9 size-stress `8x18` reference; odd height above block boundaries, useful for crop/edge logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-08x32`
- VP9 size-stress `8x32` reference; taller narrow frame for block traversal validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-08x34`
- VP9 size-stress `8x34` reference; odd-over-block height variant for boundary correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-08x64`
- VP9 size-stress `8x64` reference; very narrow, deeper vertical traversal case.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-08x66`
- VP9 size-stress `8x66` reference; odd tall narrow edge case, catches loop/filter boundary bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-10x08`
- VP9 size-stress `10x8` reference; odd width handling with minimal height.

### `sources/multimedia/ffmpeg/tests/ref/fate/vp9-02-size-10x10`
- VP9 size-stress `10x10` reference; both dimensions odd/non-block-aligned, strong edge-condition canary.

