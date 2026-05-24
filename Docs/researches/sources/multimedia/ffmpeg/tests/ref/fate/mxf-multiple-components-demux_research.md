# Research: sources/multimedia/ffmpeg/tests/ref/fate/mxf-multiple-components-demux

Source group: `group-023668-f8d84c6cd519`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/msvideo1-16bit`
- **Purpose/role:** Golden reference for the MS Video 1 16-bit decode path; validates frame-by-frame rawvideo output stability in FATE.
- **Key config/symbols:** `#tb 33369/500000`, `codec_id=rawvideo`, `148x148`, fixed packet size `65712`, per-frame CRC-like hashes.
- **Dependencies + risks + study notes:** Depends on msvideo1 decoder + rawvideo checksum pipeline; risk is silent pixel-format/endianness drift; study repeated fixed sizes with varying hashes to detect decoder logic regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/msvideo1-8bit`
- **Purpose/role:** Reference output for 8-bit MS Video 1 decoding.
- **Key config/symbols:** `#tb 10000/300003`, `160x120`, packet size `57600`, hashes include repeated values (same decoded frames).
- **Dependencies + risks + study notes:** Exercises palette/indexed decode behavior; risk is palette handling changes causing CRC drift; repeated-frame hashes are useful sanity markers.

### `sources/multimedia/ffmpeg/tests/ref/fate/mszh`
- **Purpose/role:** Minimal regression sample for `mszh` decoding.
- **Key config/symbols:** Single rawvideo frame, `352x240`, `#tb 100/2997`, packet size `253440`.
- **Dependencies + risks + study notes:** Very narrow coverage (single frame); good for smoke test only, not temporal behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/mts2`
- **Purpose/role:** Long sequence decode reference for `mts2` demux/decode path.
- **Key config/symbols:** `1172x852`, `#tb 12/181`, many frames with repeated hashes and occasional changes; some PTS gaps (e.g., starts at 0 then 3).
- **Dependencies + risks + study notes:** Validates timestamp handling + frame repeat behavior; risk is parser/timestamp normalization changes; study hash plateaus as expected still regions.

### `sources/multimedia/ffmpeg/tests/ref/fate/mts2-xesc`
- **Purpose/role:** Alternate `mts2` sample (`xesc`) to cover another bitstream/profile path.
- **Key config/symbols:** `1368x768`, `#tb 12/185`, short frame list with changing then repeated hashes.
- **Dependencies + risks + study notes:** Complements `mts2` with different geometry/timing; risk is edge-case parser escape handling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/mtv`
- **Purpose/role:** Container regression for MTV with interleaved video+MP3 audio.
- **Key config/symbols:** Two streams (`video rawvideo 96x64 @1/16`, `audio mp3 44100 stereo`), video extradata hash, per-packet hashes and one flagged frame `F=0x3`.
- **Dependencies + risks + study notes:** Covers demux interleave and stream timing; risk is A/V sync drift or extradata parsing regressions; study packet cadence (video every frame, multiple audio packets between).

### `sources/multimedia/ffmpeg/tests/ref/fate/murmur3`
- **Purpose/role:** Deterministic hash self-test fixture.
- **Key config/symbols:** Expected 128-bit Murmur3 result pair.
- **Dependencies + risks + study notes:** Guards libavutil/hash behavior; any mismatch indicates algorithm or endianness regression.

### `sources/multimedia/ffmpeg/tests/ref/fate/mv-mvc1`
- **Purpose/role:** Decode reference for MVC1 variant in legacy `mv-*` tests.
- **Key config/symbols:** `384x288`, `#tb 1/10`, 25 rawvideo frames with distinct hashes.
- **Dependencies + risks + study notes:** Exercises codec-specific decoder path; risk is frame reconstruction drift; hashes are direct regression oracle.

### `sources/multimedia/ffmpeg/tests/ref/fate/mv-mvc2`
- **Purpose/role:** Decode reference for MVC2 variant.
- **Key config/symbols:** `168x188`, `#tb 1/60`, `sar 1/1`, 30 hashed frames.
- **Dependencies + risks + study notes:** Complements mvc1 with different timing/dimensions; risk is timebase- or SAR-related output mismatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/mv-sgirle`
- **Purpose/role:** Decode regression for SGI RLE (`mv-sgirle`) sample.
- **Key config/symbols:** `500x375`, `#tb 1/4`, 31 frames.
- **Dependencies + risks + study notes:** Tests RLE decode correctness over many frames; risk is run-length decode bugs causing widespread hash churn.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-d10-user-comments`
- **Purpose/role:** MXF D-10 demux/probe reference with user comments metadata preservation.
- **Key config/symbols:** File MD5/size preamble, `mpeg2video 1280x720`, format tags include `comment_test=value`, OP-1a identifiers, UMIDs, timecode.
- **Dependencies + risks + study notes:** Validates both essence decode and metadata roundtrip visibility; risk is metadata key loss/rename or OP UL parsing regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-demux`
- **Purpose/role:** Core MXF demux test with video+audio streams.
- **Key config/symbols:** `mpeg4` video + `pcm_alaw` stereo audio, many video packets with `pts` unset sentinel (`-9223372036854775808`).
- **Dependencies + risks + study notes:** Exercises handling when PTS missing/unknown; risk is timestamp interpolation changes breaking determinism.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-essencegroup-demux`
- **Purpose/role:** MXF essence group demux smoke test.
- **Key config/symbols:** One rawvideo frame, `1920x1080`, `#tb 1001/24000`.
- **Dependencies + risks + study notes:** Minimal coverage focused on successful parsing; risk is limited temporal validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-metadata-source-ref1`
- **Purpose/role:** Metadata extraction reference (stream source references layout #1).
- **Key config/symbols:** `FFMETADATA1`; three streams with `file_package_umid`, `track_name` (`Base`, `Left Channel`, `Right Channel`), `data_type`.
- **Dependencies + risks + study notes:** Tests metadata writer/parser consistency; risk is stream association/order drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-metadata-source-ref2`
- **Purpose/role:** Alternate source-ref metadata mapping (video/video/audio).
- **Key config/symbols:** Similar schema, but second stream is `Titles` video, different UMID set.
- **Dependencies + risks + study notes:** Ensures per-track metadata remains accurate across varied track composition.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-missing-index-demux`
- **Purpose/role:** Regression check for MXF missing-index handling.
- **Key config/symbols:** Single expected `CRC=0x48508eed`.
- **Dependencies + risks + study notes:** Narrow pass/fail signature; risk is low diagnosability if CRC changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-multiple-components-demux`
- **Purpose/role:** MXF demux test for tracks with multiple components.
- **Key config/symbols:** `dnxhd 640x480`, 6 packets/hashes, `#tb 1001/24000`.
- **Dependencies + risks + study notes:** Confirms component concatenation/mapping; risk is partial track truncation bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-opatom-user-comments`
- **Purpose/role:** OP-Atom user comments regression fingerprint.
- **Key config/symbols:** Single MD5 digest string.
- **Dependencies + risks + study notes:** Fast integrity check for metadata presence; limited debug context on failure.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-probe-applehdr10`
- **Purpose/role:** Probe-level validation of HDR10 metadata in Apple-generated MXF.
- **Key config/symbols:** `prores` video + 2 mono `pcm_s24le`; mastering display and CLL side data; BT.2020 + SMPTE2084 color fields; rich format tags.
- **Dependencies + risks + study notes:** Critical for HDR metadata parsing and reporting stability; risk is side-data loss on probe/refactor.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-probe-d10`
- **Purpose/role:** Probe reference for D-10 MXF (Sony-style metadata).
- **Key config/symbols:** `mpeg2video 50Mbps` + 8ch PCM; CPB side data; OP-1a tags and UMIDs.
- **Dependencies + risks + study notes:** Verifies codec/profile fields + broadcast metadata; risk is field-order/color transfer misreporting.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-probe-dnxhd`
- **Purpose/role:** Probe reference for complex AAF/OP-Atom-like MXF with data tracks and DNxHD essence.
- **Key config/symbols:** 3 `unknown` data streams + 1 `dnxhd` video stream, detailed Avid metadata tags.
- **Dependencies + risks + study notes:** Tests track typing and metadata extraction breadth; risk is demoting/losing data tracks or reel info.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-probe-dv25`
- **Purpose/role:** Probe reference for DV25-in-MXF.
- **Key config/symbols:** `dvvideo` + two mono PCM streams, PAL-like geometry/SAR, OP-1a tags.
- **Dependencies + risks + study notes:** Checks correct DV profile reporting and multi-audio track parsing.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-probe-j2k`
- **Purpose/role:** Probe reference for JPEG2000 frame-wrapped MXF.
- **Key config/symbols:** `jpeg2000` stream (`rgb48`, 24fps) with ST422/ST2067-related naming tags.
- **Dependencies + risks + study notes:** Ensures J2K descriptor parsing in MXF; risk is pixel format/profile misclassification.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-reel_name`
- **Purpose/role:** Reel-name metadata regression fingerprint.
- **Key config/symbols:** Single MD5-like digest.
- **Dependencies + risks + study notes:** Verifies metadata extraction path remains stable; low observability on mismatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-remux-applehdr10`
- **Purpose/role:** Remux regression for Apple HDR10 MXF through FFmpeg OP1a muxer.
- **Key config/symbols:** Output file MD5/size, packet hashes for ProRes + PCM, preserved mastering metadata and OP1a tags.
- **Dependencies + risks + study notes:** Checks muxer keeps HDR side data and structural tags; risk is metadata drop during remux.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxf-user-comments`
- **Purpose/role:** User-comments metadata fingerprint test for MXF.
- **Key config/symbols:** Single checksum string.
- **Dependencies + risks + study notes:** Quick pass/fail for metadata write/read behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/mxpeg`
- **Purpose/role:** Decode reference for MXPEG stream behavior.
- **Key config/symbols:** `1280x960`, `#tb 4/63`, non-uniform PTS increments, 30 frame hashes.
- **Dependencies + risks + study notes:** Captures variable-timing packet handling; risk is timestamp normalization altering expected sequence.

### `sources/multimedia/ffmpeg/tests/ref/fate/nc-demux`
- **Purpose/role:** Demux/decode reference for `nc` sample (MPEG-4 video).
- **Key config/symbols:** `720x576`, many packet sizes with `F=0x0` on non-key frames.
- **Dependencies + risks + study notes:** Exercises keyframe flagging and packet parse stability; risk is bitstream parser changes affecting packet boundaries.

### `sources/multimedia/ffmpeg/tests/ref/fate/nistsphere-demux`
- **Purpose/role:** NIST SPHERE demux CRC check.
- **Key config/symbols:** Single `CRC=...`.
- **Dependencies + risks + study notes:** Lightweight demux integrity test; low debugging detail by design.

### `sources/multimedia/ffmpeg/tests/ref/fate/noproxy`
- **Purpose/role:** Functional test for no-proxy hostname pattern matching.
- **Key config/symbols:** Pattern/hostname expected-match text cases (`*`, `.domain.com`, comma/space-separated lists).
- **Dependencies + risks + study notes:** Tests network utility parsing semantics; risk is behavior changes across pattern tokenizer updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/nsv-demux`
- **Purpose/role:** NSV demux reference with VP3 video + MP3 audio.
- **Key config/symbols:** Distinct timebases (`1001/15000` video, `1/30000000` audio), irregular packet cadence and large audio PTS.
- **Dependencies + risks + study notes:** Validates mixed-stream timing math; risk is A/V interleave or timestamp scaling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/nuv-rtjpeg`
- **Purpose/role:** NUV RTJPEG decode regression.
- **Key config/symbols:** `640x480`, `#tb 1/1000`, sparse frame timestamps with repeated hashes on duplicate frames.
- **Dependencies + risks + study notes:** Focuses on RTJPEG decode + timestamp handling under low frame density.

### `sources/multimedia/ffmpeg/tests/ref/fate/nuv-rtjpeg-fh`
- **Purpose/role:** Full-height/variant RTJPEG regression sample.
- **Key config/symbols:** `512x288`, `#tb 1/50`, long sequence with changing hashes and some repeats.
- **Dependencies + risks + study notes:** Complements prior NUV case with denser timeline coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/ogg-flac-chained-meta.txt`
- **Purpose/role:** Chained Ogg FLAC metadata transition test.
- **Key config/symbols:** `new metadata` events at stream boundary (`First Stream` -> `Second Stream`), packet/frame PTS correlation.
- **Dependencies + risks + study notes:** Ensures chained logical bitstreams update metadata at correct decode point.

### `sources/multimedia/ffmpeg/tests/ref/fate/ogg-opus-chained-meta.txt`
- **Purpose/role:** Same chained-metadata test for Opus.
- **Key config/symbols:** Negative initial PTS then transition at `PTS 4800`; metadata swap reflected on frame event.
- **Dependencies + risks + study notes:** Sensitive to pre-skip and chain boundary handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/ogg-vorbis-chained-meta.txt`
- **Purpose/role:** Chained metadata validation for Vorbis.
- **Key config/symbols:** Metadata switches at `PTS 1323`, with packet/frame events around it.
- **Dependencies + risks + study notes:** Verifies parser/decoder metadata handoff timing.

### `sources/multimedia/ffmpeg/tests/ref/fate/oggopus-demux`
- **Purpose/role:** Detailed packet/stream probe dump for Opus demux correctness.
- **Key config/symbols:** Packet lines with `skip_samples` side data (initial 356, final discard padding 604), final stream/format summaries.
- **Dependencies + risks + study notes:** Critical for exact sample-accurate trimming logic; risk is off-by-one or pre-skip regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/oggtheora-demux`
- **Purpose/role:** Theora-in-Ogg demux packetization reference.
- **Key config/symbols:** Large extradata, many zero-size packets with occasional non-zero key packets/hashes.
- **Dependencies + risks + study notes:** Captures codec-specific granule/packet structure; risk is misinterpreting empty packets.

### `sources/multimedia/ffmpeg/tests/ref/fate/oggvp8-demux`
- **Purpose/role:** Ogg VP8 demux/decode packet reference.
- **Key config/symbols:** `320x240 @ 30fps`, varied packet sizes and per-packet hashes, non-key flags.
- **Dependencies + risks + study notes:** Ensures VP8-in-Ogg parser stability and keyframe/packet boundary handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/oma-atrac3-remux`
- **Purpose/role:** OMA ATRAC3 remux integrity and packet reference.
- **Key config/symbols:** Output file MD5/size; `atrac3`, `44100 stereo`, fixed packet duration/size pattern.
- **Dependencies + risks + study notes:** Validates container-level remux without essence corruption.

### `sources/multimedia/ffmpeg/tests/ref/fate/oma-atrac3p-remux`
- **Purpose/role:** ATRAC3+ OMA remux reference including metadata tags.
- **Key config/symbols:** `atrac3p`, larger packet size (`1488`), preserved format tags (`title`, `time`, `date`).
- **Dependencies + risks + study notes:** Checks both audio payload and tag persistence.

### `sources/multimedia/ffmpeg/tests/ref/fate/oma-demux`
- **Purpose/role:** OMA demux CRC smoke check.
- **Key config/symbols:** Single CRC value.
- **Dependencies + risks + study notes:** Fast guard; not diagnostic beyond pass/fail.

### `sources/multimedia/ffmpeg/tests/ref/fate/on2avc`
- **Purpose/role:** On2 AVC decode-to-PCM reference.
- **Key config/symbols:** `pcm_s16le`, mono 16kHz, mostly constant frame shape (`1024` samples / `2048` bytes).
- **Dependencies + risks + study notes:** Focuses decoder output stability; first zero hash then stable non-zero hashes indicate decoder warm-up/initial state behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/opt`
- **Purpose/role:** Comprehensive AVOptions API behavior regression (defaults, parsing, serialize, arrays/dicts).
- **Key config/symbols:** Tests `av_opt_*` functions, range errors, escaping, typed parsing (`pix_fmt`, `video_rate`, `duration`, `binary`, booleans, arrays).
- **Dependencies + risks + study notes:** High-value libavutil contract test; risk is subtle compatibility break in option parsing/escaping semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/paf-audio`
- **Purpose/role:** PAF audio decode reference output.
- **Key config/symbols:** PCM stereo 22050Hz, large fixed-duration chunks (`57330` samples).
- **Dependencies + risks + study notes:** Validates paf_audio decoder path independent of video.

### `sources/multimedia/ffmpeg/tests/ref/fate/paf-demux`
- **Purpose/role:** Full PAF container demux with both video and audio streams.
- **Key config/symbols:** Stream 0 `paf_video`, stream 1 `paf_audio`; long mixed packet list with varying video sizes and periodic audio packets.
- **Dependencies + risks + study notes:** Core integration test for interleaving and decoder handoff; risk is packet scheduling/timestamp drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/paf-video`
- **Purpose/role:** PAF video decode-to-raw reference.
- **Key config/symbols:** `256x192`, 152 frames, notable long runs of repeated hashes and zero hashes.
- **Dependencies + risks + study notes:** Useful for detecting static-frame handling regressions and EOF tail behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/parseutils`
- **Purpose/role:** Behavioral spec test for parse utilities (rates/colors/time/known names/query tags).
- **Key config/symbols:** Explicit OK/ERROR expectations for many edge inputs, includes timezone-dependent examples with fixed “now”.
- **Dependencies + risks + study notes:** Protects parser permissiveness/strictness contracts; risk is accidental behavior drift in user-facing parsers.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm-bluray-s16-51`
- **Purpose/role:** Frame-MD5 reference for Blu-ray PCM S16 5.1(side) decode.
- **Key config/symbols:** `frame checksums v2`, `MD5`, `48000 Hz`, `240`-sample frames, `2880`-byte packets.
- **Dependencies + risks + study notes:** Validates channel ordering/packing; risk is channel-map regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm-bluray-s16-70`
- **Purpose/role:** Blu-ray PCM S16 7.0 checksum reference.
- **Key config/symbols:** Same framing style, packet size `3360`, channel layout `7.0`.
- **Dependencies + risks + study notes:** Guards nonstandard 7.0 mapping and decode consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm-bluray-s16-71`
- **Purpose/role:** Blu-ray PCM S16 7.1 checksum reference.
- **Key config/symbols:** Packet size `3840`, channel layout `7.1`.
- **Dependencies + risks + study notes:** Ensures 8-channel ordering remains stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm-bluray-s16-mono`
- **Purpose/role:** Blu-ray PCM S16 mono checksum baseline.
- **Key config/symbols:** Packet size `480`, same `240`-sample cadence.
- **Dependencies + risks + study notes:** Baseline for simplest channel layout; useful differential against multichannel variants.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm-bluray-s16-stereo`
- **Purpose/role:** Blu-ray PCM S16 stereo checksum reference.
- **Key config/symbols:** Packet size `960`, MD5 per frame.
- **Dependencies + risks + study notes:** Confirms interleaved stereo decode integrity.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm-bluray-s32-stereo`
- **Purpose/role:** Blu-ray PCM S32LE stereo high-rate decode reference.
- **Key config/symbols:** `192000 Hz`, `360`-sample frames, packet size `2880`.
- **Dependencies + risks + study notes:** Exercises 32-bit sample path and high sample-rate handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm-planar`
- **Purpose/role:** Planar PCM handling test transformed to interleaved `pcm_s16le`.
- **Key config/symbols:** `44100 stereo`, irregular frame durations (`1471/1472`), many trailing zero-hash blocks.
- **Dependencies + risks + study notes:** Sensitive to planar-to-packed conversion and buffer boundary behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd`
- **Purpose/role:** Generic PCM-DVD demux/decode packet reference.
- **Key config/symbols:** Stereo 48k S16, variable PTS step pattern, fixed payload size (`1336`) with many packets.
- **Dependencies + risks + study notes:** Validates PCM-DVD framing and timestamp extraction logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-16-1-48000`
- **Purpose/role:** Specific PCM-DVD variant (16-bit, mono, 48k) with file integrity + packet reference.
- **Key config/symbols:** Input file MD5/size, mono `pcm_s16le`, few large packets.
- **Dependencies + risks + study notes:** Good for mono framing edge behavior and exact sample count checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-16-1-96000`
- **Purpose/role:** 16-bit mono 96k PCM-DVD variant.
- **Key config/symbols:** Higher sample rate, many packets plus short tail packet (`124` samples).
- **Dependencies + risks + study notes:** Tail-fragment handling is key risk area.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-16-2-48000`
- **Purpose/role:** 16-bit stereo 48k PCM-DVD variant.
- **Key config/symbols:** Typical 503-sample packets, final short packet.
- **Dependencies + risks + study notes:** Verifies stereo packet unpacking and non-uniform first/last frame sizing.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-16-5.1-48000`
- **Purpose/role:** 16-bit 5.1 PCM-DVD variant.
- **Key config/symbols:** Channel layout `5.1`, mostly zero hashes, packet sizes around `2004`.
- **Dependencies + risks + study notes:** Strongly channel-layout/framing focused; many zero hashes imply silence sample, good for structural validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-16-5.1-96000`
- **Purpose/role:** 16-bit 5.1 at 96k PCM-DVD variant.
- **Key config/symbols:** Similar zero-hash pattern, shortened stream end.
- **Dependencies + risks + study notes:** Tests same channel/framing logic at higher rate.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-16-7.1-48000`
- **Purpose/role:** 16-bit 7.1 PCM-DVD variant.
- **Key config/symbols:** `7.1` layout, ~125-sample packets, varied hashes.
- **Dependencies + risks + study notes:** Important for 8-channel mapping and frame-size arithmetic.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-24-1-48000`
- **Purpose/role:** 24-bit mono PCM-DVD variant.
- **Key config/symbols:** `pcm_s24le`, alternating `668/672` sample packet durations.
- **Dependencies + risks + study notes:** Exercises 24-bit unpacking and packet duration jitter tolerance.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-24-2-48000`
- **Purpose/role:** 24-bit stereo PCM-DVD variant.
- **Key config/symbols:** `332/334/336` sample packet pattern, final shorter frame.
- **Dependencies + risks + study notes:** Validates stereo 24-bit framing boundaries and residual packet handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/pcm_dvd-24-5.1-48000`
- **Purpose/role:** 24-bit 5.1 PCM-DVD variant.
- **Key config/symbols:** Packet durations around `108/112` samples with mixed packet sizes (`1944/2016`).
- **Dependencies + risks + study notes:** High-risk area for byte-stride and channel interleave correctness in 24-bit multichannel decode.

