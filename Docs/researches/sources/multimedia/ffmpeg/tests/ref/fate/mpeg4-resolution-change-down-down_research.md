# Research: sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-resolution-change-down-down

Source group: `group-023667-54f011051b18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-iamf-7_1_4-video-last`
- **Purpose:** Golden FATE reference for MP4+IAMF with scalable 7.1.4 audio element plus a video stream placed last.
- **Key signals/config:** 7 FLAC audio streams + 1 MPEG-4 video stream; IAMF Audio Element + Mix Presentation groups; multiple layouts (`stereo`, `3.1.2`, `7.1.2`, `7.1.4`); demixing parameter block; per-packet hashes and skip-samples markers.
- **Dependencies/integration:** Exercises MOV/MP4 demux, IAMF stream-group parsing, disposition/dependent flags, and mixed A/V interleaving.
- **Risks/study notes:** Very sensitive to metadata formatting and packet ordering; good file to study IAMF layer/layout serialization in ffprobe outputs.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-iamf-ambisonic_1`
- **Purpose:** Validates IAMF ambisonics element parsing inside MP4.
- **Key signals/config:** 4 mono FLAC streams; `audio_element_type=1`; `channel_layout=ambisonic 1`; one IAMF Mix Presentation with stereo output config.
- **Dependencies/integration:** Ties MOV demux to IAMF ambisonic descriptors and stream dependency flags.
- **Risks/study notes:** Ambisonic metadata handling is easy to regress even when audio decode still works.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-iamf-stereo`
- **Purpose:** Baseline IAMF stereo-in-MP4 reference.
- **Key signals/config:** Single FLAC stereo stream; one IAMF Audio Element; Mix Presentation with two submixes (`Scalable_Submix`, `Binaural_submix`), including `headphones_rendering_mode=1`.
- **Dependencies/integration:** Confirms muxed IAMF group metadata round-trips through MOV demux/ffprobe.
- **Risks/study notes:** Binaural submix metadata is the key regression surface.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-multiple-stsd-muxing`
- **Purpose:** Ensures MOV/MP4 handles multiple sample descriptions (`stsd`) in one track.
- **Key signals/config:** H.264 stream with mid-stream `New Extradata` event; packet timeline and size/hash changes.
- **Dependencies/integration:** Exercises demux + codec extradata switching logic.
- **Risks/study notes:** Extradata switching bugs often show as decode failures only after first switch.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-pcm`
- **Purpose:** Verifies PCM-in-MP4 channel layout mapping across many channel counts.
- **Key signals/config:** Five `pcm_s16le` streams at 96 kHz with mono/stereo/2.1/5.1/7.1 layouts.
- **Dependencies/integration:** MOV demux codec-tag interpretation and channel layout signaling.
- **Risks/study notes:** Layout name mapping regressions are common when channel-mask code changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-pcm-float`
- **Purpose:** Checks float PCM signaling in MP4.
- **Key signals/config:** One `pcm_f32le` stream, 44.1 kHz, unusual `3 channels (FR+FL+FR)` layout text.
- **Dependencies/integration:** MOV audio sample entry parsing for float PCM.
- **Risks/study notes:** Nonstandard channel labeling is a useful edge case.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-ttml-dfxp`
- **Purpose:** Validates TTML subtitle carriage with `dfxp` sample entry.
- **Key signals/config:** One TTML packet/frame; `codec_tag_string=dfxp`; JSON packet/stream block checks.
- **Dependencies/integration:** MOV subtitle demux + ffprobe JSON stability.
- **Risks/study notes:** Tag-string differences (`dfxp` vs `stpp`) are easy to break in refactors.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-ttml-stpp`
- **Purpose:** Same TTML validation path but for `stpp` sample entry.
- **Key signals/config:** `#extradata` present; `codec_tag_string=stpp`; same packet payload metrics as dfxp file.
- **Dependencies/integration:** MOV subtitle parser with stpp-specific box handling.
- **Risks/study notes:** Extradata parsing and tag reporting are the critical assertions.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-with-mov-in24-ver`
- **Purpose:** Regression check for MOV PCM `in24` interpretation.
- **Key signals/config:** Stream group and stream both report `codec_name=pcm_s24le`.
- **Dependencies/integration:** MOV version/codec-tag mapping to 24-bit PCM decoder id.
- **Risks/study notes:** Small output, high value for catching codec-tag regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-neg-firstpts-discard`
- **Purpose:** Ensures negative first PTS is discarded/normalized.
- **Key signals/config:** Stream `start_time=0.000000`.
- **Dependencies/integration:** Timestamp normalization in MOV demux.
- **Risks/study notes:** Tiny reference; failures indicate timeline origin regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-neg-firstpts-discard-frames`
- **Purpose:** Frame-level confirmation of negative-first-PTS handling for video.
- **Key signals/config:** 15 rawvideo frames starting at dts/pts 0 with stable MD5s.
- **Dependencies/integration:** Timestamp correction + decode path consistency.
- **Risks/study notes:** Any off-by-one in discard logic shifts all hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-neg-firstpts-discard-vorbis`
- **Purpose:** Audio-side variant of negative-first-PTS discard behavior.
- **Key signals/config:** Stream `start_time=0.000000`.
- **Dependencies/integration:** Timestamp normalization for Vorbis-in-MOV paths.
- **Risks/study notes:** Good cross-check that behavior is not video-only.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-read-amve`
- **Purpose:** Verifies reading ambient viewing environment (AMVE) side data.
- **Key signals/config:** `side_data_type=Ambient viewing environment` with illuminance and chromaticity fields.
- **Dependencies/integration:** MOV side-data extraction and ffprobe exposure.
- **Risks/study notes:** Metadata units/fractions must remain stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-spherical-mono`
- **Purpose:** Checks spherical video metadata parsing.
- **Key signals/config:** Stereo3D side data (`type=2D`) and Spherical Mapping (`tiled equirectangular`, bounds, yaw/pitch/roll).
- **Dependencies/integration:** MOV spatial metadata boxes to side-data conversion.
- **Risks/study notes:** Bound and orientation fields are common interop pain points.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-stream-shorter-than-movie`
- **Purpose:** Regression for files where stream duration < movie duration.
- **Key signals/config:** 24 rawvideo frames at 24 fps with stable MD5 series.
- **Dependencies/integration:** MOV duration bookkeeping and end-of-stream handling.
- **Risks/study notes:** Prevents phantom frames or truncated read behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-tenc-only-encrypted`
- **Purpose:** Validates playback/decode path when encryption signaling relies on `tenc`.
- **Key signals/config:** Long rawvideo framecrc sequence (1024x436, 24 fps).
- **Dependencies/integration:** MOV CENC metadata parsing and decryption plumbing used by test harness.
- **Risks/study notes:** Large golden output catches subtle packet/timestamp drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-tenc-only-encrypted-kid`
- **Purpose:** Same as above with explicit KID-oriented variant.
- **Key signals/config:** Framecrc sequence matches the non-`-kid` case.
- **Dependencies/integration:** KID parsing path should be behaviorally equivalent here.
- **Risks/study notes:** Differences here usually point to key-id propagation bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-write-amve`
- **Purpose:** Verifies AMVE metadata survives writing then reading.
- **Key signals/config:** H.264 packet list plus AMVE side data fields identical to read test.
- **Dependencies/integration:** MOV muxer writes AMVE boxes; demux/ffprobe reads them back.
- **Risks/study notes:** Useful round-trip reference for metadata write regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-zombie`
- **Purpose:** Stress test for MOV/H.264 demux+decode on tricky timestamp ordering.
- **Key signals/config:** Negative DTS at start, B/P reordering, packet+frame dumps, display matrix and unregistered SEI side data.
- **Dependencies/integration:** Interacts with reorder queue, best-effort timestamp logic, side-data propagation.
- **Risks/study notes:** High-value regression file for timestamp and side-data correctness under nontrivial GOPs.

### `sources/multimedia/ffmpeg/tests/ref/fate/movenc`
- **Purpose:** Comprehensive muxer behavior reference for fragmented MOV/MP4 variants.
- **Key signals/config:** `write_data` traces by atom type/time (`ftyp`, `moof`, `sidx`, `emsg`, trailer), plus MD5+size per scenario (`empty-moov`, `delay-moov`, `vfr`, `large_frag`, etc.).
- **Dependencies/integration:** MOV muxer fragmenting, edit list handling, discontinuity behavior, signaling modes.
- **Risks/study notes:** Scenario matrix is dense; changes in atom ordering/sizing can break many hashes at once.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpc7-demux`
- **Purpose:** Minimal demux regression checksum for Musepack SV7.
- **Key signals/config:** Single `CRC=0xdeb152dd`.
- **Dependencies/integration:** MPC7 demuxer + checksum pipeline.
- **Risks/study notes:** Coarse-grained check; good smoke test, limited diagnostics.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpc8-demux`
- **Purpose:** Minimal demux regression checksum for Musepack SV8.
- **Key signals/config:** `CRC=0x5cdeaf0c`.
- **Dependencies/integration:** MPC8 demuxer path.
- **Risks/study notes:** Complements MPC7 to catch version-specific parsing drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg2-field-enc`
- **Purpose:** Validates MPEG-2 field-encoded decode output consistency.
- **Key signals/config:** Rawvideo framecrc at 720x576, SAR 16:15, TB 1/25.
- **Dependencies/integration:** MPEG-2 decoder field handling and output reconstruction.
- **Risks/study notes:** Field order/temporal handling bugs typically alter many hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg2-ticket186`
- **Purpose:** Bug regression sample (“ticket186”) for MPEG-2 decode.
- **Key signals/config:** Long 352x288 framecrc sequence, SAR 12:11.
- **Dependencies/integration:** Decoder robustness on historical failure case.
- **Risks/study notes:** Large frame list provides strong guard against subtle drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg2-ticket6677`
- **Purpose:** Regression for ticket 6677 (timing/duration edge behavior).
- **Key signals/config:** Frames include mixed durations (`1` and `2`) at TB 1/30.
- **Dependencies/integration:** Timestamp/duration handling in MPEG-2 decode path.
- **Risks/study notes:** Duration irregularities make this a timing-sensitive test.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-als-conformance-00`
- **Purpose:** MPEG-4 ALS conformance checksum case 00.
- **Key signals/config:** `CRC=0x7e67db0b`.
- **Dependencies/integration:** ALS decoder conformance pipeline.
- **Risks/study notes:** Same CRC across several cases suggests identical expected output for those vectors.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-als-conformance-01`
- **Purpose:** ALS conformance case 01.
- **Key signals/config:** `CRC=0x7e67db0b`.
- **Dependencies/integration:** Same ALS decode path.
- **Risks/study notes:** Cross-case equality is intentional; still useful for input parser coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-als-conformance-02`
- **Purpose:** ALS conformance case 02.
- **Key signals/config:** `CRC=0x7e67db0b`.
- **Dependencies/integration:** ALS bitstream handling.
- **Risks/study notes:** Coarse checksum only; pair with verbose tests for debugging.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-als-conformance-03`
- **Purpose:** ALS conformance case 03.
- **Key signals/config:** `CRC=0x7e67db0b`.
- **Dependencies/integration:** Same as other ALS conformance refs.
- **Risks/study notes:** Useful for regression gate breadth more than diagnostics.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-als-conformance-04`
- **Purpose:** ALS conformance case 04.
- **Key signals/config:** `CRC=0x7e67db0b`.
- **Dependencies/integration:** ALS decoder.
- **Risks/study notes:** Same expected audio fingerprint as 00–05 except 09.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-als-conformance-05`
- **Purpose:** ALS conformance case 05.
- **Key signals/config:** `CRC=0x7e67db0b`.
- **Dependencies/integration:** ALS conformance group.
- **Risks/study notes:** Still important for parser corner cases even with same CRC.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-als-conformance-09`
- **Purpose:** Distinct ALS conformance vector with different expected output.
- **Key signals/config:** `CRC=0xbf3e7189`.
- **Dependencies/integration:** ALS decoder correctness on non-baseline sample.
- **Risks/study notes:** Good discriminator if broad ALS regressions collapse outputs.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-bsf-unpack-bframes`
- **Purpose:** Verifies MPEG-4 bitstream filter (`unpack_bframes`) deterministic output.
- **Key signals/config:** Single MD5 hash `a0c4ba...`.
- **Dependencies/integration:** BSF transformation stage.
- **Risks/study notes:** Minimal output; any hash change likely indicates filter behavior drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-fragmented-seek`
- **Purpose:** Regression for seeking in fragmented MPEG-4.
- **Key signals/config:** One decoded frame at pts/dts 25 in TB 1/25.
- **Dependencies/integration:** Demux seek index + decode resume in fragmented files.
- **Risks/study notes:** Single-frame oracle; failures are binary but not deeply diagnostic.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-packed`
- **Purpose:** Validates unpacking/decoding of packed MPEG-4 streams.
- **Key signals/config:** 16 framecrc entries, with first two identical hashes (typical packed behavior artifact).
- **Dependencies/integration:** MPEG-4 parser + packed B-frame handling.
- **Risks/study notes:** Duplicate initial frame hash is an intentional behavior marker.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-resolution-change-down-down`
- **Purpose:** Tests dynamic resolution-change handling (down/down transition case).
- **Key signals/config:** Long rawvideo framecrc series; output normalized to 640x480.
- **Dependencies/integration:** Decoder reinit + scaler/output frame allocation during size changes.
- **Risks/study notes:** High churn area; frame allocator bugs show as mid-stream hash divergence.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-resolution-change-down-up`
- **Purpose:** Resolution-change scenario with down then up transitions.
- **Key signals/config:** Same format and long framecrc guard as related resolution-change tests.
- **Dependencies/integration:** MPEG-4 VOL change handling across multiple transitions.
- **Risks/study notes:** Compare against sister files to isolate transition-direction bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-resolution-change-up-down`
- **Purpose:** Resolution-change scenario with up then down transitions.
- **Key signals/config:** Output stream reported at 400x300; extensive framecrc sequence.
- **Dependencies/integration:** Decoder state changes and output dimension renegotiation.
- **Risks/study notes:** Different baseline dimension makes this useful for asymmetric bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-resolution-change-up-up`
- **Purpose:** Resolution-change scenario emphasizing upward transitions.
- **Key signals/config:** Output 352x288 with long stable MD5 frame trail.
- **Dependencies/integration:** Repeated upscale-side decoder reconfiguration.
- **Risks/study notes:** Good for detecting stale buffer reuse after repeated config changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpeg4-simple-studio-profile`
- **Purpose:** Confirms decode support/path for MPEG-4 Simple Studio Profile sample.
- **Key signals/config:** Single rawvideo frame, 720x480.
- **Dependencies/integration:** MPEG-4 profile parsing and decode init.
- **Risks/study notes:** Smoke-level coverage; limited temporal stress.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegps-remuxed-pcm-demux`
- **Purpose:** Ensures PCM-in-MPEG-PS demux timing/packetization is preserved.
- **Key signals/config:** `pcm_dvd` mono at 44.1 kHz, 90k timebase, many packets with near-constant payload sizes/durations.
- **Dependencies/integration:** MPEG-PS demux + PCM parser timestamp mapping.
- **Risks/study notes:** Good for catching off-by-one timestamp accumulation errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-lcevc-h264-dual-track`
- **Purpose:** Validates split-track LCEVC carriage with H.264 base + separate LCEVC enhancement stream.
- **Key signals/config:** Two video streams (`h264` and `lcevc`), program and `STREAM_GROUP type=LCEVC (Split video and enhancement)`.
- **Dependencies/integration:** MPEG-TS demux, stream-group construction, dual-track association logic.
- **Risks/study notes:** Association metadata is critical; easy to break without affecting base decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-lcevc-h264-single-track`
- **Purpose:** Validates embedded LCEVC side-data on a single H.264 track.
- **Key signals/config:** One H.264 stream; many `[FRAME][SIDE_DATA] side_data_type=LCEVC NAL data`; first frame also carries unregistered SEI side data.
- **Dependencies/integration:** TS parser extracting enhancement NALs into frame side data.
- **Risks/study notes:** Side-data presence/order is the primary assertion surface.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-lcevc-hevc-dual-track`
- **Purpose:** Dual-track LCEVC validation for HEVC base stream.
- **Key signals/config:** `hevc` + `lcevc` streams, stream group type LCEVC split.
- **Dependencies/integration:** Same integration model as H.264 dual-track with HEVC parser specifics.
- **Risks/study notes:** HEVC extradata and timestamp reordering add extra regression risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-lcevc-hevc-single-track`
- **Purpose:** Single-track HEVC with LCEVC NAL side-data extraction.
- **Key signals/config:** One HEVC stream and repeated frame-level `LCEVC NAL data` side data.
- **Dependencies/integration:** HEVC parser + TS demux + side-data attachment pipeline.
- **Risks/study notes:** Important for verifying no loss of enhancement data in single-track mode.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-lcevc-vvc-dual-track`
- **Purpose:** Dual-track LCEVC with VVC base stream.
- **Key signals/config:** Streams `vvc` + `lcevc`; explicit LCEVC stream group and program map.
- **Dependencies/integration:** Newer codec (VVC) plus split-enhancement grouping.
- **Risks/study notes:** VVC support maturity makes this a high-regression-sensitivity reference.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-lcevc-vvc-single-track`
- **Purpose:** Single-track VVC with embedded LCEVC side-data.
- **Key signals/config:** One VVC stream; many frames carrying `LCEVC NAL data`.
- **Dependencies/integration:** VVC demux/parser path with LCEVC side-data extraction.
- **Risks/study notes:** Ensures enhancement extraction works without split-track metadata.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-probe-latm`
- **Purpose:** Probing regression for TS with LATM AAC and extra data streams.
- **Key signals/config:** Program lists `hevc` + `aac_latm`; global stream list also includes `epg`.
- **Dependencies/integration:** TS probe/program assembly logic.
- **Risks/study notes:** Guards against misclassification or dropped auxiliary streams.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-probe-pmt-merge`
- **Purpose:** Ensures PMT merge logic builds one coherent program stream list.
- **Key signals/config:** Program has 3x `ac3`, `mpeg2video`, `scte_35`.
- **Dependencies/integration:** TS PMT update/merge and stream dedup rules.
- **Risks/study notes:** Sensitive to probe heuristics and stream identity matching.

### `sources/multimedia/ffmpeg/tests/ref/fate/mpegts-probe-program`
- **Purpose:** Minimal program-probe sanity test.
- **Key signals/config:** Single program with one `hevc` stream.
- **Dependencies/integration:** Baseline TS program discovery path.
- **Risks/study notes:** Simple oracle for core probing regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/msmpeg4v1`
- **Purpose:** Decode regression for MSMPEG4v1.
- **Key signals/config:** 50 rawvideo frames at 352x240 with stable hashes.
- **Dependencies/integration:** Legacy MSMPEG4 decoder path.
- **Risks/study notes:** Useful for preventing regressions in old-codec maintenance changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/msrle-8bit`
- **Purpose:** Validates 8-bit Microsoft RLE decoding.
- **Key signals/config:** 80x48 rawvideo framecrc sequence with repeated-frame hashes in expected places.
- **Dependencies/integration:** MSRLE decoder and palette/command decoding.
- **Risks/study notes:** RLE edge cases often appear as localized frame mismatches.

### `sources/multimedia/ffmpeg/tests/ref/fate/mss1-pal`
- **Purpose:** Regression for MSS1 palette-coded video decode.
- **Key signals/config:** 1024x768 output; non-contiguous DTS values in sample; per-frame hashes.
- **Dependencies/integration:** MSS1 palette decode and timestamp handling.
- **Risks/study notes:** Large frame size makes this good for detecting palette/state corruption.

### `sources/multimedia/ffmpeg/tests/ref/fate/mss2-pal`
- **Purpose:** MSS2 palette format decode check.
- **Key signals/config:** Two frames (64x48) at TB 1/1000 with distinct hashes.
- **Dependencies/integration:** MSS2 decoder palette path.
- **Risks/study notes:** Compact sanity case for palette branch.

### `sources/multimedia/ffmpeg/tests/ref/fate/mss2-pals`
- **Purpose:** Variant MSS2 palette sample (likely alternate packetization).
- **Key signals/config:** Same two-frame hashes as `mss2-pal`.
- **Dependencies/integration:** Confirms equivalent decode across variant input form.
- **Risks/study notes:** Equality with `mss2-pal` is expected and informative.

### `sources/multimedia/ffmpeg/tests/ref/fate/mss2-region`
- **Purpose:** Tests MSS2 region-based update behavior.
- **Key signals/config:** 160x120, two identical output-frame hashes despite 3-second timestamp jump.
- **Dependencies/integration:** Region update compositing and frame persistence rules.
- **Risks/study notes:** Good for catching region invalidation/state bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/mss2-rgb555`
- **Purpose:** MSS2 RGB555 pixel format decode check.
- **Key signals/config:** 64x48, two frames, 6144-byte raw frames.
- **Dependencies/integration:** MSS2 pixel conversion/output format path.
- **Risks/study notes:** Pixel-format path regressions show immediate hash changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/mss2-rgb555s`
- **Purpose:** Variant of MSS2 RGB555 sample.
- **Key signals/config:** Same hashes as `mss2-rgb555`.
- **Dependencies/integration:** Ensures alternate stream variant decodes identically.
- **Risks/study notes:** Useful paired check for parser/packetization differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/mss2-wmv`
- **Purpose:** Complex MSS2-in-WMV decode regression with long timeline.
- **Key signals/config:** 320x240 frames at 1/15 TB; long hash sequence including many `0x00000000` early frames then varied content.
- **Dependencies/integration:** ASF/WMV demux + MSS2 decoder interaction.
- **Risks/study notes:** High-value end-to-end legacy path; timeline discontinuities and palette/state transitions are likely failure points.

