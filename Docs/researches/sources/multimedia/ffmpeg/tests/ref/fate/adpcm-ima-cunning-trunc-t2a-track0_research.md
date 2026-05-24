# Research: sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-trunc-t2a-track0

Source group: `group-023644-d19a6d49807f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/012v`
- **Purpose:** Golden `framecrc` reference for 012v decode.
- **Key config:** `tb=1/10`, video `rawvideo`, `316x240`, single frame checksum.
- **Dependencies/integration:** Consumed by FATE compare step against decoder output.
- **Risks/study notes:** Extremely sensitive to pixel-format/path changes; one-frame coverage only.

### `sources/multimedia/ffmpeg/tests/ref/fate/4xm-1`
- **Purpose:** Multi-frame decode reference for 4xm sample #1.
- **Key config:** `tb=1/15`, `640x480`, 15 rawvideo frames with per-frame CRC.
- **Dependencies/integration:** Validates 4xm demux+decode stability in regression suite.
- **Risks/study notes:** Any timestamp/frame-order drift fails test immediately.

### `sources/multimedia/ffmpeg/tests/ref/fate/4xm-2`
- **Purpose:** Long-form 4xm decode reference with many frame checks.
- **Key config:** `tb=4/25`, `240x112`, 174 rawvideo frames, notable repeated/zero CRC spans.
- **Dependencies/integration:** Exercises sustained decode state and edge-frame transitions.
- **Risks/study notes:** Good for drift/state bugs; hard to localize failures without frame index diffing.

### `sources/multimedia/ffmpeg/tests/ref/fate/8bps`
- **Purpose:** Interleaved A/V decode reference for 8BPS content.
- **Key config:** Video `360x240` (`tb=2/25`, `sar=9/10`) + mono `pcm_s16le` audio (`22050Hz`).
- **Dependencies/integration:** Verifies demux interleaving, video decode, and audio decode together.
- **Risks/study notes:** Packet interleave/timestamp logic is primary fragility.

### `sources/multimedia/ffmpeg/tests/ref/fate/aa-demux`
- **Purpose:** Demux reference for Audible `.aa` SIPR packets.
- **Key config:** Audio stream only, `sipr`, `8500Hz mono`, `tb=1/1062500`, many fixed-size packets.
- **Dependencies/integration:** Confirms demux packet timing/size/checksum consistency.
- **Risks/study notes:** Timestamp math regressions likely; codec decode quality is out-of-scope here.

### `sources/multimedia/ffmpeg/tests/ref/fate/aac-autobsf-adtstoasc`
- **Purpose:** Reference for automatic `aac_adtstoasc` bitstream-filter behavior.
- **Key config:** Includes output file MD5/size, `#extradata` validation, AAC packet list.
- **Dependencies/integration:** Couples mux/remux pipeline with automatic BSF insertion.
- **Risks/study notes:** Extradata changes (AudioSpecificConfig bytes) are expected breakpoints.

### `sources/multimedia/ffmpeg/tests/ref/fate/aasc`
- **Purpose:** Decode reference for AASC video.
- **Key config:** `tb=1/25`, `320x175`, early frames all-zero CRC then non-zero sequence.
- **Dependencies/integration:** Detects decoder initialization and first-effective-frame behavior.
- **Risks/study notes:** Zero-hash leading frames are intentional; avoid “optimize away blank frames” regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/ac3-fixed-encode-2`
- **Purpose:** Determinism reference for fixed-point AC-3 encode.
- **Key config:** `44100Hz`, `5.1(side)`, AC3 packets with stable sizes/checksums and initial negative DTS.
- **Dependencies/integration:** Guards encoder bit-exact output under fixed-point path.
- **Risks/study notes:** Compiler/arch/rounding changes can break bit-exact expectations.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-4xm`
- **Purpose:** ADPCM-in-4xm decode reference.
- **Key config:** Output `pcm_s16le`, `22050Hz stereo`, mostly 1472-sample packets.
- **Dependencies/integration:** Validates ADPCM predictor/state handling in 4xm context.
- **Risks/study notes:** Small periodic sample-count variation is expected, not an error.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-afc`
- **Purpose:** ADPCM AFC decoder reference.
- **Key config:** `44100Hz stereo` PCM output, uniform large packet cadence.
- **Dependencies/integration:** Regression gate for AFC ADPCM decode path.
- **Risks/study notes:** Predictor table/state handling errors surface as widespread CRC drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-argo-mono`
- **Purpose:** Compact hash-only oracle for ADPCM Argo mono path.
- **Key config:** Single MD5-like digest.
- **Dependencies/integration:** Used by FATE hash comparator for pass/fail.
- **Risks/study notes:** Minimal diagnostic detail; failures require rerun with verbose checksums.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-argo-stereo`
- Same pattern as `adpcm-argo-mono`, but stereo variant coverage; hash-only oracle with low debug granularity.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-creative`
- Hash-only reference for Creative ADPCM decode/remux behavior; integration is binary pass/fail via digest compare; low failure explainability.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-creative-8-2.6bit`
- Hash-only oracle for Creative 8-bit/2.6-bit mode; protects niche decoder branch; failures need local framecrc reproduction.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-creative-8-2bit`
- Hash-only oracle for Creative 8-bit/2-bit mode; branch-coverage test with opaque diagnostics.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-creative-8-4bit`
- Hash-only oracle for Creative 8-bit/4-bit mode; ensures mode-specific predictor/step tables stay stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-dtk`
- **Purpose:** DTK ADPCM decode reference.
- **Key config:** `48000Hz stereo`, fixed `896`-sample output packets.
- **Dependencies/integration:** Validates DTK decoder math and packetization.
- **Risks/study notes:** Highly regular cadence makes timing regressions easy to detect.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ea-1`
- **Purpose:** EA ADPCM decode reference (sample set 1).
- **Key config:** `22050Hz stereo`, alternating packet sample counts (`1484/1456`), initial zero CRC span.
- **Dependencies/integration:** Guards EA demux/decode packet boundary logic.
- **Risks/study notes:** Alternation pattern is key invariant.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ea-2`
- **Purpose:** Extended EA ADPCM decode reference (sample set 2).
- **Key config:** Long sequence with alternating `1484/1456` samples and full CRC progression.
- **Dependencies/integration:** Stresses long-run decoder state continuity.
- **Risks/study notes:** Useful to pinpoint cumulative predictor drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ea-maxis-xa`
- **Purpose:** EA Maxis XA ADPCM reference.
- **Key config:** `22050Hz stereo`, tiny fixed `28`-sample packets.
- **Dependencies/integration:** Exercises unusual micro-block decode loop.
- **Risks/study notes:** Off-by-one block decoding errors are common failure source.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ea-r1`
- **Purpose:** EA R1 ADPCM long decode reference.
- **Key config:** `48000Hz stereo`, mostly `1596` samples with periodic `1624` and final `1568`.
- **Dependencies/integration:** Validates frame-type cadence and end-of-stream handling.
- **Risks/study notes:** Periodic cadence breaks indicate frame header parse bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ea-r2`
- CRC-only oracle for EA R2 path; quick regression guard with minimal forensics.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ea-r3`
- CRC-only oracle for EA R3 path; same role/risk profile as R2.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-alp-mono`
- Hash-only oracle for IMA ALP mono decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-alp-stereo`
- Hash-only oracle for IMA ALP stereo decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-amv`
- **Purpose:** IMA AMV ADPCM decode reference.
- **Key config:** `22050Hz mono`, mostly `1378` samples with periodic `1379`.
- **Dependencies/integration:** Checks AMV ADPCM block unpacking and sample pacing.
- **Risks/study notes:** Periodic +1 sample frames are intentional cadence.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-apc`
- Hash-only oracle for IMA APC decoder path.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-apm-mono`
- Hash-only oracle for IMA APM mono.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-apm-stereo`
- Hash-only oracle for IMA APM stereo.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-single`
- Hash-only oracle for Cunning format single-stream decode behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-stereo`
- Hash-only oracle for Cunning stereo interleaving path.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-track0`
- Hash-only per-track oracle (track 0) for demuxed Cunning content.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-track1`
- Hash-only per-track oracle (track 1) for demuxed Cunning content.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-trunc-h2`
- Hash-only truncated-input robustness case (`h2` truncation variant).

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-trunc-t1`
- Hash-only truncated-input robustness case (`t1`).

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-trunc-t2-track0`
- Hash-only truncated-input track0 oracle (`t2` scenario).

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-trunc-t2-track1`
- Hash equals MD5 of empty payload (`d41d...`): validates expected empty track behavior under truncation.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-trunc-t2a-track0`
- Hash-only truncated-input variant `t2a`, track0.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-cunning-trunc-t2a-track1`
- Hash-only truncated-input variant `t2a`, track1.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-dk3`
- Hash-only oracle for DK3 ADPCM path.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-dk4`
- Hash-only oracle for DK4 ADPCM path.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-ea-eacs`
- **Purpose:** IMA EA EACS decode reference.
- **Key config:** `22050Hz stereo`, long initial all-zero CRC region then active audio.
- **Dependencies/integration:** Validates silent pre-roll interpretation and later predictor continuity.
- **Risks/study notes:** Distinguish true silence from decode failure.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-ea-sead`
- **Purpose:** IMA EA SEAD decode reference.
- **Key config:** `22050Hz stereo`, first packet `736` samples then regular `1472`.
- **Dependencies/integration:** Ensures odd first-block handling and normal steady-state decode.
- **Risks/study notes:** First-block special case is primary regression hotspot.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-iss`
- Hash-only oracle for IMA ISS decoder.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-oki`
- Hash-only oracle for IMA OKI decoder.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-rad`
- Hash-only oracle for IMA RAD decoder.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-smjpeg`
- **Purpose:** IMA SMJPEG decode reference.
- **Key config:** `22050Hz mono`, mostly fixed `512` samples, slight timestamp irregularities (e.g., 1533).
- **Dependencies/integration:** Guards demux timestamp rounding + ADPCM decode.
- **Risks/study notes:** Non-uniform DTS steps are expected from container timing.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-ssi-mono`
- Hash-only oracle for IMA SSI mono.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-ssi-stereo`
- Hash-only oracle for IMA SSI stereo.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-ws`
- **Purpose:** IMA Westwood (WS) decode reference.
- **Key config:** `22050Hz mono`, initial large packet then regular `1470` sample blocks.
- **Dependencies/integration:** Validates WS block parser and stream start behavior.
- **Risks/study notes:** First-block size transition is key integrity check.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima-ws-vqa3`
- **Purpose:** WS ADPCM decode reference in VQA3 context.
- **Key config:** `22050Hz mono`, uniform `1470` sample packets.
- **Dependencies/integration:** Confirms VQA3 wrapping does not alter WS ADPCM decode.
- **Risks/study notes:** Primarily container+codec integration coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ima_wav-stereo`
- Hash-only oracle for IMA WAV stereo decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-ms-mono`
- **Purpose:** Microsoft ADPCM mono decode reference.
- **Key config:** `11025Hz mono`, regular `500`-sample frames with short final tail.
- **Dependencies/integration:** Validates MS ADPCM decoder and EOF tail handling.
- **Risks/study notes:** Tail packet (`50` samples) is important edge case.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-sanyo-3bit`
- **Purpose:** Sanyo ADPCM 3-bit decode reference.
- **Key config:** `8000Hz mono`, fixed `672` samples/frame.
- **Dependencies/integration:** Covers bit-width-specific unpacker path.
- **Risks/study notes:** Bit packing differences can silently corrupt all later frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-sanyo-4bit`
- **Purpose:** Sanyo ADPCM 4-bit decode reference.
- **Key config:** `8000Hz mono`, fixed `504` samples/frame.
- **Dependencies/integration:** Mode-specific decoder branch.
- **Risks/study notes:** Do not cross-assume behavior from 3-bit/5-bit variants.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-sanyo-5bit`
- **Purpose:** Sanyo ADPCM 5-bit decode reference.
- **Key config:** `8000Hz mono`, fixed `403` samples/frame.
- **Dependencies/integration:** Completes multi-bit-depth Sanyo coverage.
- **Risks/study notes:** Non-power-of-two sample count highlights framing precision.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-thp`
- **Purpose:** Nintendo THP ADPCM decode reference.
- **Key config:** `32000Hz stereo`, alternating `1078/1064` sample packet cadence.
- **Dependencies/integration:** Validates THP frame header handling.
- **Risks/study notes:** Cadence mismatches are strong indicator of parser desync.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-vima`
- **Purpose:** VIMA ADPCM decode reference.
- **Key config:** `22050Hz stereo`, one huge initial packet then regular `1470`.
- **Dependencies/integration:** Exercises startup block and steady decode.
- **Risks/study notes:** First-block semantics are critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm-xa`
- **Purpose:** XA ADPCM decode reference.
- **Key config:** `37800Hz stereo`, uniform `2016` sample packets.
- **Dependencies/integration:** Verifies XA block decode/timing.
- **Risks/study notes:** Sample-rate-specific rounding bugs can break DTS alignment.

### `sources/multimedia/ffmpeg/tests/ref/fate/adpcm_ms-stereo`
- Hash-only oracle for MS ADPCM stereo path.

### `sources/multimedia/ffmpeg/tests/ref/fate/adts-demux`
- CRC-only oracle for ADTS demux baseline.

### `sources/multimedia/ffmpeg/tests/ref/fate/adts-id3v1-demux`
- **Purpose:** ADTS demux with trailing ID3v1 tag.
- **Key config:** AAC stereo at `48000Hz`, `tb=1/28224000`, small packet series.
- **Dependencies/integration:** Ensures ID3v1 tag does not pollute AAC packetization.
- **Risks/study notes:** Metadata boundary handling is the core risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/adts-id3v2-demux`
- **Purpose:** ADTS demux with ID3v2 metadata interactions.
- **Key config:** AAC mono, long packet list with stable duration and varying sizes/checksums.
- **Dependencies/integration:** Stress test for skipping ID3v2 while preserving exact AAC timing.
- **Risks/study notes:** Very long oracle; great for subtle offset regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/adts-id3v2-two-tags-demux`
- **Purpose:** ADTS demux with two ID3v2 tags.
- **Key config:** Repeating fixed packet size/checksum pattern, long stream.
- **Dependencies/integration:** Confirms multiple metadata tags are skipped consistently.
- **Risks/study notes:** Repetition makes anomalies easy to isolate by first divergent index.

### `sources/multimedia/ffmpeg/tests/ref/fate/adtstoasc_ticket3715`
- **Purpose:** Regression test for ticket #3715 (`aac_adtstoasc`) in MOV.
- **Key config:** File MD5/size, `#extradata` bytes, AAC stereo `44100Hz`, detailed packet list.
- **Dependencies/integration:** Binds demux+bsf+mov mux expectations for known bugfix.
- **Risks/study notes:** Extradata and first packets are highest-value checkpoints.

### `sources/multimedia/ffmpeg/tests/ref/fate/aea-demux`
- CRC-only oracle for AEA demux behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/aic`
- **Purpose:** Apple Intermediate Codec decode reference.
- **Key config:** `1416x1062`, `sar=4/3`, `tb=100/2997`, 15 frames.
- **Dependencies/integration:** Validates AIC decoder output stability.
- **Risks/study notes:** High-resolution rawvideo checks are expensive but precise.

### `sources/multimedia/ffmpeg/tests/ref/fate/aic-oddsize`
- **Purpose:** AIC odd-dimension decode coverage.
- **Key config:** `481x241` with many repeated-frame CRC runs and transitions.
- **Dependencies/integration:** Exercises edge handling for non-even dimensions.
- **Risks/study notes:** Odd-size padding/chroma alignment bugs are targeted.

### `sources/multimedia/ffmpeg/tests/ref/fate/alg-mm`
- **Purpose:** ALG/MM video decode reference.
- **Key config:** `256x160`, `tb=1/10`, sequence starts at dts/pts `1`.
- **Dependencies/integration:** Guards demux timestamp origin and decode checksum outputs.
- **Risks/study notes:** Non-zero start timestamp should remain intentional.

### `sources/multimedia/ffmpeg/tests/ref/fate/aliaspix-bgr`
- **Purpose:** Alias PIX decode/encode consistency (BGR source).
- **Key config:** Includes source file MD5/size; two streams in output (`rawvideo` + `alias_pix`).
- **Dependencies/integration:** Validates codec roundtrip/frame extraction and stream mapping.
- **Risks/study notes:** Dual-stream checks catch format-tag or packing regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/aliaspix-gray`
- Same role as `aliaspix-bgr`, but grayscale source and dimensions; ensures gray-path handling and two-stream consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/amrnb-remux`
- **Purpose:** AMR-NB remux reference.
- **Key config:** Output file MD5/size + packet list (`8000Hz mono`, `160` samples/frame, `27` bytes each).
- **Dependencies/integration:** Ensures remux preserves frame boundaries/timestamps.
- **Risks/study notes:** Fixed-size cadence makes packet loss or offset obvious.

### `sources/multimedia/ffmpeg/tests/ref/fate/amrwb-remux`
- **Purpose:** AMR-WB remux reference.
- **Key config:** File MD5/size + `16000Hz mono`, `320` samples/frame, `61` bytes each.
- **Dependencies/integration:** Same remux integrity role for wideband profile.
- **Risks/study notes:** Frame-size invariance is primary oracle.

### `sources/multimedia/ffmpeg/tests/ref/fate/amv`
- **Purpose:** AMV video decode reference.
- **Key config:** `160x120`, `tb=1/16`, long sequence of rawvideo frame CRCs.
- **Dependencies/integration:** Validates AMV decoder output across many frames.
- **Risks/study notes:** Good temporal coverage; failures likely decode-state related.

### `sources/multimedia/ffmpeg/tests/ref/fate/ansi`
- **Purpose:** ANSI-art video decode reference.
- **Key config:** `640x400`, `tb=1/25`, 17 frames with per-frame CRC.
- **Dependencies/integration:** Tests text-mode renderer/parsing path.
- **Risks/study notes:** Palette/control-sequence handling changes are brittle.

### `sources/multimedia/ffmpeg/tests/ref/fate/ansi256`
- **Purpose:** ANSI 256-color variant reference.
- **Key config:** Same geometry/timebase as `ansi`, shorter frame sequence.
- **Dependencies/integration:** Specifically guards 256-color rendering path.
- **Risks/study notes:** Color table regressions likely first visible here.

### `sources/multimedia/ffmpeg/tests/ref/fate/api-enc-parser`
- **Purpose:** API behavior reference for encoder parser test harness.
- **Key config:** Logs `garbage`, `bulk[]`, `split[]` sizes and boundary bytes.
- **Dependencies/integration:** Validates parser emits identical results for bulk vs split input.
- **Risks/study notes:** Non-codec binary framing contract test; sensitive to parser API changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/api-enc-parser-cif`
- Same as `api-enc-parser` but CIF-sized payloads; confirms consistency under larger access units.

### `sources/multimedia/ffmpeg/tests/ref/fate/api-h264`
- **Purpose:** API-level H.264 decode/output checksum reference.
- **Key config:** `tb=1/1200000`, fixed duration/size packets with CRC list.
- **Dependencies/integration:** Validates libavcodec API decode path stability.
- **Risks/study notes:** Detects subtle API pipeline changes beyond CLI tests.

### `sources/multimedia/ffmpeg/tests/ref/fate/api-h264-slice`
- **Purpose:** Frame-hash reference for H.264 slice-thread/decoder behavior.
- **Key config:** `#format frame checksums`, MD5 per decoded raw frame (`352x288`, `sar=128/117`).
- **Dependencies/integration:** Strong oracle for exact decoded frame content.
- **Risks/study notes:** Very sensitive to threading/IDCT/deblock implementation drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/apng-clock`
- **Purpose:** APNG decode reference (animated clock).
- **Key config:** `150x150`, `tb=1/25`, 40 frame CRCs.
- **Dependencies/integration:** Validates APNG frame composition over time.
- **Risks/study notes:** Dispose/blend semantics are typical breakpoints.

### `sources/multimedia/ffmpeg/tests/ref/fate/apng-dispose-background`
- **Purpose:** APNG disposal mode (`background`) regression.
- **Key config:** `128x64`, short 3-frame checksum progression.
- **Dependencies/integration:** Tests proper canvas clear between frames.
- **Risks/study notes:** Wrong disposal logic gives deterministic CRC mismatch quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/apng-dispose-background2`
- **Purpose:** Extended background-disposal APNG case.
- **Key config:** `100x100`, `tb=3/40`, 20 frames.
- **Dependencies/integration:** Covers repeated dispose/background cycles.
- **Risks/study notes:** Helps catch state carry-over bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/apng-dispose-previous`
- **Purpose:** APNG `dispose=previous` stress reference.
- **Key config:** `85x128`, long symmetric-looking checksum trajectory.
- **Dependencies/integration:** Verifies previous-frame restoration semantics.
- **Risks/study notes:** Memory of prior composited frame is key fragile state.

### `sources/multimedia/ffmpeg/tests/ref/fate/apng-osample`
- **Purpose:** APNG sample with non-1 frame durations.
- **Key config:** `116x135`, `tb=3/50`, six frames.
- **Dependencies/integration:** Checks timing and composition for varied frame delays.
- **Risks/study notes:** Duration field interpretation is central.

### `sources/multimedia/ffmpeg/tests/ref/fate/aptx`
- **Purpose:** aptX decode reference.
- **Key config:** File MD5/size; output `pcm_s16le`, `44100Hz`, 2-channel; final short packet.
- **Dependencies/integration:** Validates codec wrapper + decoder output continuity.
- **Risks/study notes:** Tail packet size (`785` samples) is EOF correctness signal.

### `sources/multimedia/ffmpeg/tests/ref/fate/aptx-hd`
- **Purpose:** aptX HD decode reference.
- **Key config:** File MD5/size; output `pcm_s32le`, `44100Hz`; similar cadence with larger byte size.
- **Dependencies/integration:** Guards high-bit-depth aptX HD path.
- **Risks/study notes:** Sample format (`s32le`) is the key differentiator vs aptX standard.

### `sources/multimedia/ffmpeg/tests/ref/fate/apv-400-10`
- **Purpose:** APV 4:0:0 10-bit decode reference.
- **Key config:** `320x180`, 3 frames, rawvideo size `115200`.
- **Dependencies/integration:** Confirms monochrome 10-bit profile decode.
- **Risks/study notes:** Pixel-format negotiation mistakes can silently alter frame size/hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/apv-422-10`
- **Purpose:** APV 4:2:2 10-bit decode reference.
- **Key config:** Same geometry as above, doubled raw frame size `230400`.
- **Dependencies/integration:** Complements APV profile matrix coverage.
- **Risks/study notes:** Chroma plane handling is primary risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/armovie-escape124`
- **Purpose:** ArMovie sample (`escape124`) A/V decode reference.
- **Key config:** Video `320x240@25`, stereo PCM `44100`; interleaved stream packet list.
- **Dependencies/integration:** Verifies demux interleave and simultaneous A/V decode.
- **Risks/study notes:** Audio packet cadence (`44100`-sample chunks) and sync offsets are critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/armovie-escape130`
- **Purpose:** ArMovie sample (`escape130`) video decode reference.
- **Key config:** `320x160@15`, long rawvideo CRC sequence.
- **Dependencies/integration:** Pure video-path regression guard for this variant.
- **Risks/study notes:** Long sequence catches stateful decode regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/asf-repldata`
- **Purpose:** ASF replicated-data parsing reference.
- **Key config:** Video `msmpeg4v3`, packet list includes `F=0x0` flags on replicated payload frames.
- **Dependencies/integration:** Tests ASF demux handling of replicated-data framing.
- **Risks/study notes:** Container parser changes can alter packetization without codec changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/ast`
- CRC-only oracle for AST demux/decode path.

### `sources/multimedia/ffmpeg/tests/ref/fate/async`
- **Purpose:** Async I/O API behavior reference.
- **Key config:** Deterministic log of `open/read/seek` outcomes including error `-10000`.
- **Dependencies/integration:** Validates libavformat async protocol behavior contract.
- **Risks/study notes:** Non-media functional test; breakage implies I/O-layer API regression.

### `sources/multimedia/ffmpeg/tests/ref/fate/atrac-aea-remux`
- **Purpose:** ATRAC1-in-AEA remux reference.
- **Key config:** Output file MD5/size; `44100Hz stereo`, repeated `512`-sample packets with stable `424` bytes, later checksum changes.
- **Dependencies/integration:** Ensures remux preserves packet timing/data and long-run consistency.
- **Risks/study notes:** Long repeated segments make first divergence index highly actionable.

