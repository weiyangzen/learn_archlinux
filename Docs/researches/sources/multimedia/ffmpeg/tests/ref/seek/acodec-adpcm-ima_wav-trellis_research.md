# Research: sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-ima_wav-trellis

Source group: `group-023679-5e53f164011e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-ima_qt`
- Purpose/role: Golden seek output for ADPCM IMA QT audio demux+decode path.
- Key signals/config: Fixed packet size `68`; seeks often land on `pos:72` or nearest block; mixed `flags`/`st:-1` show backward/failed probes.
- Dependencies/risks/study: Depends on seek-test harness (`ret/st/flags/dts/pts/pos/size` format); sensitive to block timestamp rounding and demux index policy.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-ima_qt-trellis`
- Purpose/role: Same scenario with trellis-enabled encode path.
- Key signals/config: Log is byte-identical to non-trellis variant.
- Dependencies/risks/study: Confirms trellis setting does not perturb seek-observable packet timeline for this sample.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-ima_wav`
- Purpose/role: Seek oracle for IMA ADPCM in WAV.
- Key signals/config: Fixed `size:4096` blocks; `dts` near target but quantized to block boundaries.
- Dependencies/risks/study: Behavior is container-block driven; regressions likely if WAV ADPCM block duration math changes.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-ima_wav-trellis`
- Purpose/role: Trellis counterpart of ADPCM IMA WAV seek test.
- Key signals/config: Byte-identical to non-trellis reference.
- Dependencies/risks/study: Validates trellis encode choice does not change demux seek landmarks.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-ms`
- Purpose/role: Seek reference for Microsoft ADPCM in WAV-like container.
- Key signals/config: Fixed `4096` packets, different header/data offsets (`pos` differs from IMA WAV).
- Dependencies/risks/study: Sensitive to block alignment and parser offsets; useful for MS ADPCM demux regressions.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-ms-trellis`
- Purpose/role: Trellis variant for MS ADPCM seek.
- Key signals/config: Byte-identical to non-trellis.
- Dependencies/risks/study: Confirms trellis does not alter seek-visible packetization here.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-swf`
- Purpose/role: Seek behavior reference for SWF ADPCM.
- Key signals/config: Large fixed packets (`4101`); several seeks return `ret:-1` (esp. negative/backward timestamps).
- Dependencies/risks/study: Indicates limited/random-access characteristics in SWF ADPCM indexing.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-swf-trellis`
- Purpose/role: Trellis counterpart for SWF ADPCM seek.
- Key signals/config: Byte-identical to non-trellis.
- Dependencies/risks/study: Trellis option has no observable seek impact for this case.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-yamaha`
- Purpose/role: Seek oracle for Yamaha ADPCM.
- Key signals/config: Fixed `4096` packets; largely WAV-like quantized seek landing.
- Dependencies/risks/study: Good detector for Yamaha ADPCM block-duration regressions.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-adpcm-yamaha-trellis`
- Purpose/role: Trellis variant of Yamaha ADPCM seek.
- Key signals/config: Byte-identical to non-trellis.
- Dependencies/risks/study: Confirms encode-mode stability of seek output.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-alac`
- Purpose/role: Seek reference for ALAC (variable-frame lossless audio).
- Key signals/config: Variable packet sizes (3k–12k+), non-uniform `pos` jumps, seek lands on nearest coded frame.
- Dependencies/risks/study: Sensitive to frame parsing/index construction, not fixed block math.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-flac`
- Purpose/role: Seek oracle for FLAC in this harness.
- Key signals/config: Variable packet sizes; repeated fallback to nearby key/seekable frames.
- Dependencies/risks/study: Useful for FLAC seek table/frame-header regressions.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-mp2`
- Purpose/role: Seek reference for MP2 elementary/streamed audio.
- Key signals/config: Near-CBR packet size (`417/418`); some out-of-range seeks return `ret:-1`.
- Dependencies/risks/study: Tests frame-step seek quantization and start-offset handling.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-alaw`
- Purpose/role: Seek oracle for PCM A-law.
- Key signals/config: Large fixed chunks (`8192`), `dts` almost exactly equals requested time.
- Dependencies/risks/study: Baseline for “sample-exact-ish” PCM seeking.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-f32be`
- Purpose/role: Seek reference for big-endian 32-bit float PCM.
- Key signals/config: Fixed `32768` chunks; linear `pos` progression and exact timestamp mapping.
- Dependencies/risks/study: Detects endian/raw PCM demux timestamp math changes.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-f32le`
- Purpose/role: Seek reference for little-endian 32-bit float PCM.
- Key signals/config: Same timing pattern as f32be, with LE-specific header offset.
- Dependencies/risks/study: Complements f32be to catch endian-specific regressions.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-f64be`
- Purpose/role: Seek oracle for big-endian 64-bit float PCM.
- Key signals/config: Very large fixed packets (`65536`), precise timestamp/position mapping.
- Dependencies/risks/study: Validates high-byte-rate PCM seek arithmetic.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-f64le`
- Purpose/role: Seek oracle for little-endian 64-bit float PCM.
- Key signals/config: Same temporal pattern as f64be with LE offsets.
- Dependencies/risks/study: Endian twin for f64be; useful parity check.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-mulaw`
- Purpose/role: Seek reference for PCM mu-law.
- Key signals/config: Matches A-law pattern (fixed `8192`, near exact target timestamps).
- Dependencies/risks/study: Baseline for companded PCM seek consistency.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-s16be`
- Purpose/role: Seek oracle for signed 16-bit BE PCM.
- Key signals/config: `4096` chunks; some seeks land on nearest chunk rather than exact target.
- Dependencies/risks/study: Highlights chunk-quantized behavior versus exact-sample PCM cases.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-s16le`
- Purpose/role: Seek oracle for signed 16-bit LE PCM.
- Key signals/config: `16384` chunks, mostly exact mapping from ts to dts/pos.
- Dependencies/risks/study: Core reference for common WAV PCM seek path.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-s24be`
- Purpose/role: Seek reference for signed 24-bit BE PCM.
- Key signals/config: Fixed `6144` chunks, quantized landing similar to s16be.
- Dependencies/risks/study: Catches 24-bit byte-stride math bugs.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-s24le`
- Purpose/role: Seek reference for signed 24-bit LE PCM.
- Key signals/config: Fixed `24576` chunks, mostly exact target correspondence.
- Dependencies/risks/study: LE counterpart; verifies packed-24 handling.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-s32be`
- Purpose/role: Seek oracle for signed 32-bit BE PCM.
- Key signals/config: `8192` chunks; seek snaps to frame/chunk boundaries.
- Dependencies/risks/study: Guards 32-bit BE timestamp/offset arithmetic.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-s32le`
- Purpose/role: Seek oracle for signed 32-bit LE PCM.
- Key signals/config: `32768` chunks with exact-ish dts mapping.
- Dependencies/risks/study: High-throughput PCM baseline for LE.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-s8`
- Purpose/role: Seek reference for signed 8-bit PCM.
- Key signals/config: `2048` chunks; quantized landing and predictable offsets.
- Dependencies/risks/study: Useful for low-bit-depth PCM seek math.

### `sources/multimedia/ffmpeg/tests/ref/seek/acodec-pcm-u8`
- Purpose/role: Seek reference for unsigned 8-bit PCM.
- Key signals/config: `8192` chunks, near-exact ts->dts mapping.
- Dependencies/risks/study: Unsigned PCM variant for parity with s8/s16 paths.

### `sources/multimedia/ffmpeg/tests/ref/seek/cache-pipe`
- Purpose/role: Tests seek behavior through cache-on-pipe wrapper.
- Key signals/config: MP2-like packet pattern but nonzero base `pos` (`1451`), showing cached stream offset.
- Dependencies/risks/study: Integration test for protocol-layer caching and pseudo-seek semantics on non-seekable sources.

### `sources/multimedia/ffmpeg/tests/ref/seek/empty-edit-mp4`
- Purpose/role: Verifies MP4 empty edit list handling during seeks.
- Key signals/config: Initial packets start at `dts/pts=5.0`; many seeks below media start return first edited segment.
- Dependencies/risks/study: Critical for edit-list timeline mapping; high regression risk in timestamp translation.

### `sources/multimedia/ffmpeg/tests/ref/seek/extra-mp3`
- Purpose/role: Seek reference for MP3 with extra framing/offset effects.
- Key signals/config: MP2-like frame sizes but some seek landings shifted (`dts` variations vs cache-pipe).
- Dependencies/risks/study: Exercises parser delay/offset behavior and timestamp normalization.

### `sources/multimedia/ffmpeg/tests/ref/seek/extra-mp4`
- Purpose/role: Long-duration MP4 seek stress reference.
- Key signals/config: Large timeline jumps (0s to 150s+), B-frame reorder (`dts != pts`) and keyframe snapping.
- Dependencies/risks/study: Good stress case for index search, ct ts mapping, and large-file offset correctness.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-aiff`
- Purpose/role: libavformat seek behavior for AIFF demux.
- Key signals/config: Valid reads near early times; many forward seeks end as `ret:-EOF`.
- Dependencies/risks/study: Shows demux seek limits without rich index; EOF semantics are expected signal.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-al`
- Purpose/role: Seek reference for `al` demux path.
- Key signals/config: Mixed successes and `ret:-1`; occasional tiny tail packets (`size:286/239`) near end.
- Dependencies/risks/study: Indicates partial/random-access support; useful for edge EOF/index handling.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-asf`
- Purpose/role: ASF container seek oracle.
- Key signals/config: Predominantly returns stream `1` packets; coarse landing around a few timestamp anchors.
- Dependencies/risks/study: Exercises ASF index granularity and multi-stream arbitration.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-au`
- Purpose/role: AU demux seek behavior reference.
- Key signals/config: Similar to WAV/AIFF pattern: some exact early reads, many forward seeks `-EOF`.
- Dependencies/risks/study: Captures sparse-index/raw-audio seek fallback behavior.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-avi`
- Purpose/role: AVI seek behavior with interleaved A/V.
- Key signals/config: Many `ret:-1`; often snaps to same video keyframe (`pos:301482`) or audio anchor.
- Dependencies/risks/study: Validates keyframe-only seek and stream-selection behavior in AVI.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-bmp`
- Purpose/role: Single-image BMP demux seek semantics.
- Key signals/config: Most seek ops return `-EINVAL`; a few timestamps still decode one frame (`pos:-1`, huge `size`).
- Dependencies/risks/study: Confirms non-temporal formats reject timeline seeks.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-dv`
- Purpose/role: DV container seek reference.
- Key signals/config: Fixed frame size `144000`; seek snaps to frame boundaries; occasional stream `1` involvement.
- Dependencies/risks/study: Strong baseline for fixed-size intra-frame video seek.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-flv`
- Purpose/role: FLV seek behavior reference.
- Key signals/config: Mostly keyframe anchors around `0`, `0.48`, `0.96`; many out-of-range/negative seeks fail.
- Dependencies/risks/study: Captures keyframe-index dependent seek accuracy.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-gif`
- Purpose/role: GIF demux seek semantics.
- Key signals/config: Repeats same frame (`dts=0`) or returns `-1`; little true timeline navigation.
- Dependencies/risks/study: Useful to assert non-indexed/animation-limited behavior.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-gxf`
- Purpose/role: GXF multi-stream seek reference.
- Key signals/config: Streams `0/1/2` appear; video has `pts:NOPTS`; seeks often pin to `dts:0.96`.
- Dependencies/risks/study: Exercises complex demux interleave and missing-PTS handling.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-jpg`
- Purpose/role: JPEG single-image demux seek behavior.
- Key signals/config: Predominantly `-EINVAL`; occasional frame decode at synthetic timestamps.
- Dependencies/risks/study: Confirms expected non-seekable timeline for still images.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mkv`
- Purpose/role: Matroska seek reference with A/V streams.
- Key signals/config: Initial audio packet has slight negative dts; seeks generally snap to video keyframes.
- Dependencies/risks/study: Covers mkv cue/index behavior and stream-priority interactions.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mmf`
- Purpose/role: MMF demux seek oracle.
- Key signals/config: Frequently returns same packet near `dts:0.928798`; many requested seeks fail.
- Dependencies/risks/study: Demonstrates coarse seekability and limited index granularity.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mov`
- Purpose/role: MOV container seek behavior (interleaved A/V).
- Key signals/config: Video stream `0` and small stream `1` packets; many seeks collapse to nearby audio anchors.
- Dependencies/risks/study: Sensitive to MOV sample tables and keyframe mapping.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mpg`
- Purpose/role: MPEG-PS seek reference.
- Key signals/config: Mixed audio/video stream returns; nontrivial `dts/pts` with coarse anchor points.
- Dependencies/risks/study: Good detector for PS index-search regressions.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mxf`
- Purpose/role: Generic MXF seek behavior reference.
- Key signals/config: Starts with `dts:-0.04 pts:0`; seeks commonly land at `dts:0.84 pts:0.96`.
- Dependencies/risks/study: Exercises MXF index table interpretation and B-frame timing offsets.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mxf_d10`
- Purpose/role: MXF D-10 fixed-frame seek oracle.
- Key signals/config: Constant frame `size:150000`; stable frame-boundary seek landings.
- Dependencies/risks/study: High-confidence baseline for fixed-CBR intra-frame MXF.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mxf_dv25`
- Purpose/role: MXF DV25 fixed-frame seek reference.
- Key signals/config: Constant `size:144000`; deterministic position/time mapping.
- Dependencies/risks/study: Parity check for DV essence in MXF.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mxf_dvcpro50`
- Purpose/role: MXF DVCPro50 seek oracle.
- Key signals/config: Constant `size:288000`; frame-accurate position stepping.
- Dependencies/risks/study: Verifies higher bitrate DV-family essence indexing.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mxf_opatom`
- Purpose/role: MXF OP-Atom video essence seek reference.
- Key signals/config: Single-stream, fixed `size:188416`; robust frame-boundary mapping.
- Dependencies/risks/study: Tests OP-Atom index table and essence KLV alignment.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-mxf_opatom_audio`
- Purpose/role: MXF OP-Atom audio seek reference.
- Key signals/config: Mostly `size:3840` audio blocks with tiny terminal packet (`size:2`).
- Dependencies/risks/study: Good for tail-packet handling and audio duration edge cases.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-nut`
- Purpose/role: NUT container seek behavior with A/V streams.
- Key signals/config: Slight positive initial dts (`0.010918`) for video; stream `1` audio anchors appear on seeks.
- Dependencies/risks/study: Covers NUT index/cue behavior and interleave decisions.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-ogg`
- Purpose/role: OGG demux seek reference for this sample.
- Key signals/config: Almost every seek returns first packet (`dts=0 pos:164`) regardless target.
- Dependencies/risks/study: Indicates absent/ineffective seek index in this test asset; regression signal is “unexpected new movement”.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-pbmpipe`
- Purpose/role: PBM pipe demux seek semantics.
- Key signals/config: Mostly `-EINVAL`/`-1`; only initial read is valid.
- Dependencies/risks/study: Confirms non-seekable pipe protocols reject timeline seeks.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-pcx`
- Purpose/role: PCX still-image seek behavior.
- Key signals/config: `-EINVAL` on seek requests; occasional frame decode at arbitrary test timestamps.
- Dependencies/risks/study: Still-image demux should remain non-temporal.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-pdv`
- Purpose/role: PDV seek oracle.
- Key signals/config: Only early packet(s) readable (`dts:0/0.08`), most seeks fail.
- Dependencies/risks/study: Captures limited index support and fallback behavior.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-pgm`
- Purpose/role: PGM still-image seek semantics.
- Key signals/config: Mostly `-EINVAL`; sparse successful frame decodes.
- Dependencies/risks/study: Same non-timeline expectation as other still formats.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-pgmpipe`
- Purpose/role: PGM pipe variant seek behavior.
- Key signals/config: Non-seekable pattern (`-EINVAL`, `-1`) after initial read.
- Dependencies/risks/study: Protocol-level non-seekability regression guard.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-ppm`
- Purpose/role: PPM still-image seek behavior.
- Key signals/config: Predominantly `-EINVAL`; intermittent full-frame reads.
- Dependencies/risks/study: Expected invalid seek semantics for image demuxers.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-ppmpipe`
- Purpose/role: PPM pipe non-seekable behavior reference.
- Key signals/config: Mirrors `pgmpipe`/`pbmpipe`: initial read then invalid seeks.
- Dependencies/risks/study: Confirms pipe demuxers do not fake random access.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-rm`
- Purpose/role: RealMedia seek reference with A/V streams.
- Key signals/config: Seeks alternate between video stream `0` and small stream `1` packets; keyframe snapping visible.
- Dependencies/risks/study: Useful for RM index navigation regressions.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-sgi`
- Purpose/role: SGI still-image seek behavior.
- Key signals/config: Mostly `-EINVAL`; sparse frame reads with `pos:-1`.
- Dependencies/risks/study: Non-temporal format validation.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-swf`
- Purpose/role: SWF demux seek support check.
- Key signals/config: Initial packet readable; virtually all seeks return `-1`.
- Dependencies/risks/study: Establishes “seek unsupported” contract for this SWF path.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-tga`
- Purpose/role: TGA still-image seek semantics.
- Key signals/config: `-EINVAL` dominates; rare frame reads at select timestamps.
- Dependencies/risks/study: Expected invalid timeline seeks for still image.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-tiff`
- Purpose/role: TIFF still-image seek behavior.
- Key signals/config: Same pattern as TGA/PCX/PGM (`-EINVAL` with occasional decode).
- Dependencies/risks/study: Guards against accidental fake seek support.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-ts`
- Purpose/role: MPEG-TS seek reference.
- Key signals/config: Nonzero initial timeline (`dts:1.4 pts:1.44`); many seeks return same anchor packet; stream `1` audio packets interleave.
- Dependencies/risks/study: Sensitive to PCR/PTS-based approximate seeking and sparse keyframe indexing.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-ul`
- Purpose/role: `ul` demux seek reference (same pattern family as `lavf-al`).
- Key signals/config: Mixed success with `ret:-1`; tail tiny packets near end.
- Dependencies/risks/study: Useful for raw-audio-like demux boundary and EOF behavior.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-voc`
- Purpose/role: VOC audio seek behavior reference.
- Key signals/config: Frequent `-EOF`/`-1`; successful reads only near specific block boundaries.
- Dependencies/risks/study: Exercises block-based VOC indexing and duration computation.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-wav`
- Purpose/role: WAV demux seek oracle.
- Key signals/config: Early exact reads; many forward seeks become `-EOF`; successful seeks align on chunk boundaries.
- Dependencies/risks/study: Captures WAV demux seek limits with this asset.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-wtv`
- Purpose/role: WTV seek behavior with interleaved streams.
- Key signals/config: Stream `1` dominates returns; many target timestamps unresolved (`ret:-1`).
- Dependencies/risks/study: Tests WTV index navigation and stream selection heuristics.

### `sources/multimedia/ffmpeg/tests/ref/seek/lavf-y4m`
- Purpose/role: Raw Y4M video seek reference.
- Key signals/config: Many forward seeks hit `-EOF`; successful reads at discrete frame offsets.
- Dependencies/risks/study: Demonstrates limited seekability for raw frame streams without full index.

### `sources/multimedia/ffmpeg/tests/ref/seek/mkv-codec-delay`
- Purpose/role: Matroska codec-delay/negative-start timestamp seek regression test.
- Key signals/config: Initial `dts/pts:-0.007`; later packets around `0.194/0.614/1.014`; many out-of-range seeks fail.
- Dependencies/risks/study: Critical for decoder delay compensation and pre-roll timestamp normalization.

### `sources/multimedia/ffmpeg/tests/ref/seek/test-iibbibb-mp4`
- Purpose/role: MP4 B-frame reordering seek oracle (`IIBBIBB` structure).
- Key signals/config: Negative DTS (`-2,-1`) with positive PTS; complex seek windows and repeated GOP anchor reads.
- Dependencies/risks/study: High-value test for ctts/stts reordering correctness and seek-to-keyframe decode startup.

### `sources/multimedia/ffmpeg/tests/ref/seek/test-iibbibb-neg-ctts-mp4`
- Purpose/role: Negative-CTTS variant of the same B-frame ordering seek test.
- Key signals/config: Reference content is effectively identical to `test-iibbibb-mp4` here.
- Dependencies/risks/study: Ensures negative ctts handling path preserves expected seek output.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-asv1`
- Purpose/role: Synthetic Lena video seek reference for ASV1 codec.
- Key signals/config: Keyframe-ish landing at several coarse timestamps; many out-of-range seeks fail.
- Dependencies/risks/study: Exercises legacy ASV1 demux/decoder seek interaction.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-asv2`
- Purpose/role: Synthetic Lena seek oracle for ASV2.
- Key signals/config: Similar to ASV1 with codec-specific offsets/sizes.
- Dependencies/risks/study: Parallel regression coverage for ASV2 timeline handling.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-dnxhd-1080i`
- Purpose/role: DNxHD 1080i seek behavior reference.
- Key signals/config: Huge fixed frames (`606208`); seeks mostly snap between first and one later frame.
- Dependencies/risks/study: Tests high-bitrate intra-only fixed-frame index behavior.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-dnxhd-4k-hr-lb`
- Purpose/role: DNxHR LB 4K seek oracle.
- Key signals/config: Fixed `798720` frame packets; minimal seek granularity (few anchor points).
- Dependencies/risks/study: High-throughput stress for DNxHR demux/seek path.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-dnxhd-720p`
- Purpose/role: DNxHD 720p seek reference.
- Key signals/config: Fixed `458752` packets; similar coarse behavior as other DNx tests.
- Dependencies/risks/study: Baseline for 720p DNx seek stability.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-dnxhd-720p-rd`
- Purpose/role: RD-encoded DNxHD 720p seek reference.
- Key signals/config: Output pattern matches non-RD 720p case.
- Dependencies/risks/study: Confirms RD encoder mode does not alter seek-visible packet map.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-dv`
- Purpose/role: Synthetic Lena DV seek oracle.
- Key signals/config: Deterministic fixed `144000` frame stepping; accurate frame-boundary seeks across timeline.
- Dependencies/risks/study: Strong regression baseline for DV container/index logic.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-dv-411`
- Purpose/role: DV 4:1:1 variant seek reference.
- Key signals/config: Same fixed-size/landing pattern as `vsynth_lena-dv`.
- Dependencies/risks/study: Confirms chroma mode variant keeps seek mapping stable.

### `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-dv-50`
- Purpose/role: DV50 variant seek reference.
- Key signals/config: Same timeline pattern with doubled frame size (`288000`).
- Dependencies/risks/study: Validates bitrate/profile changes while preserving frame-index seek behavior.

