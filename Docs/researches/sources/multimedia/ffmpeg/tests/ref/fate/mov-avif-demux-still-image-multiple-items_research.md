# Research: sources/multimedia/ffmpeg/tests/ref/fate/mov-avif-demux-still-image-multiple-items

Source group: `group-023665-5bfb6f1b79d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-alac-remux`
- **Purpose:** Golden reference for ALAC-in-Matroska remux correctness (timestamps, packet hashes, tags/disposition).
- **Important symbols/config:** `codec_id=alac`, `tb=1/1000`, stereo 44.1kHz, stream/format tags (`MAJOR_BRAND`, iTunes metadata), `#extradata` hash.
- **Dependencies/integration/risk/study notes:** Used by FATE packet+metadata comparison; sensitive to muxer metadata/tag ordering and ALAC extradata changes.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-avoid-negative-ts`
- **Purpose:** Validates Matroska remux behavior around initial negative video DTS/PTS.
- **Important symbols/config:** Video `mpeg2video` + mono `mp3`, first video packet `pts=-37`, then normalized progression.
- **Dependencies/integration/risk/study notes:** Exercises timestamp-shifting policy (`avoid_negative_ts` path); regressions likely from interleaving/timestamp rewrite logic.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-crop`
- **Purpose:** Ensures cropping/rotation side data is preserved across Matroska handling.
- **Important symbols/config:** Three video streams; `Frame Cropping` and `Display Matrix rotation=-90` side data.
- **Dependencies/integration/risk/study notes:** Couples demuxed side-data interpretation with stream dimensions/SAR; easy to regress if side-data precedence changes.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-dovi-write-config7`
- **Purpose:** Checks Dolby Vision config record writing for Profile 7 case.
- **Important symbols/config:** Two HEVC streams; side data has `dv_profile=7`, `el_present_flag=1`, `bl_present_flag=0`.
- **Dependencies/integration/risk/study notes:** Ties Matroska DV signaling to HEVC stream metadata; fragile around extradata/side-data mapping.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-dovi-write-config8`
- **Purpose:** Validates Dolby Vision Profile 8 signaling in Matroska.
- **Important symbols/config:** HEVC + AAC; side data `dv_profile=8`, `el_present_flag=0`, `bl_present_flag=1`, plus display matrix rotation.
- **Dependencies/integration/risk/study notes:** Covers coexistence of DV metadata and standard video/audio mux; risk in DV compatibility-id handling.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-dvbsub-remux`
- **Purpose:** Reference for DVB subtitle remux, including duplicated subtitle streams behavior.
- **Important symbols/config:** Two `dvb_subtitle` streams with matching payload checksums, differing durations (`0` in one stream).
- **Dependencies/integration/risk/study notes:** Validates subtitle duration semantics and per-stream copy rules; common breakage area in subtitle packet timing.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-encoding-delay`
- **Purpose:** Ensures encoding delay/priming is carried via skip-samples metadata.
- **Important symbols/config:** `mp2` audio with `initial_padding=481`, first packet negative PTS and `Skip Samples` side data.
- **Dependencies/integration/risk/study notes:** Critical for gapless playback correctness; regressions arise from side-data stripping or timestamp normalization.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-flac-channel-mapping`
- **Purpose:** Verifies FLAC channel layout mapping differences are recognized.
- **Important symbols/config:** Two FLAC streams, one `5.1`, one `5.1(side)`, same packet hashes.
- **Dependencies/integration/risk/study notes:** Focuses on channel layout signaling independent of coded frames; high risk in layout translation tables.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-flac-extradata-update`
- **Purpose:** Tests FLAC extradata/layout updates across multiple streams.
- **Important symbols/config:** Three FLAC streams with alternating `5.1`/`5.1(side)`, shared extradata hash and synchronized packets.
- **Dependencies/integration/risk/study notes:** Integration point for stream-level metadata updates; prone to stale extradata propagation bugs.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-h264-remux`
- **Purpose:** Confirms H.264 remux preserves decoded video equivalence and auxiliary tracks.
- **Important symbols/config:** Two H.264 video streams decoded to rawvideo; extra PCM streams with language/title tags.
- **Dependencies/integration/risk/study notes:** Exercises multi-track Matroska handling (video + PCM metadata); regressions in stream selection/order are likely.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-hdr10-plus-remux`
- **Purpose:** Validates HDR10+ dynamic metadata preservation.
- **Important symbols/config:** VP9 packet includes `HDR10+ Dynamic Metadata (SMPTE 2094-40)` with full parameter set.
- **Dependencies/integration/risk/study notes:** Side-data passthrough is brittle; losses in packet side data break HDR workflows.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-lzo-decompression`
- **Purpose:** Checks LZO-compressed Matroska block decompression path.
- **Important symbols/config:** PCM stream with deterministic frame checksums; first frame hash `0x00000000` baseline.
- **Dependencies/integration/risk/study notes:** Targets container-level compression decode; risk around legacy compression feature support.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-mastering-display-metadata`
- **Purpose:** Ensures mastering display + content light metadata is read on multiple video codecs.
- **Important symbols/config:** ProRes and FFV1 streams both carry identical HDR side data blocks.
- **Dependencies/integration/risk/study notes:** Cross-codec metadata consistency test; can fail if side-data attachment becomes codec-specific.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-move-cues-to-front`
- **Purpose:** Regression check for cues relocation in Matroska files.
- **Important symbols/config:** Two high-rate PCM streams, simple packet set used to validate structural rewrite.
- **Dependencies/integration/risk/study notes:** Primarily container indexing behavior; subtle failures may not alter payload hashes but alter seek/index assumptions.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-mpegts-remux`
- **Purpose:** AC-3 remux test from MPEG-TS origins into Matroska with disposition verification.
- **Important symbols/config:** Two AC-3 streams, identical packets; stream dispositions (`visual_impaired`, `hearing_impaired`) differ.
- **Dependencies/integration/risk/study notes:** Validates disposition flag mapping; regression risk in metadata flag bitfields.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-ms-mode`
- **Purpose:** Tests Matroska parsing for Microsoft compatibility mode style content.
- **Important symbols/config:** VP5 video + Speex mono, frequent tiny audio packets and 41ms video cadence.
- **Dependencies/integration/risk/study notes:** Legacy codec/container quirks; vulnerable to demux timing drift and old codecprivate parsing changes.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-non-rotation-displaymatrix`
- **Purpose:** Verifies non-rotation display-matrix handling does not misapply transformations.
- **Important symbols/config:** H.264 stream with atypical SAR and packet timing, no explicit side-data dump in ref.
- **Dependencies/integration/risk/study notes:** Guards against false rotation inference from matrix-related metadata paths.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-ogg-opus-remux`
- **Purpose:** Opus-in-Matroska remux baseline from Ogg source characteristics.
- **Important symbols/config:** Stereo Opus, initial negative PTS, `Skip Samples` side data and `initial_padding=356`.
- **Dependencies/integration/risk/study notes:** Gapless accuracy test; sensitive to preroll/priming transfer between container models.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-opus-remux`
- **Purpose:** Core Opus Matroska remux reference (mono variant).
- **Important symbols/config:** Negative start PTS, initial/final skip-samples signaling, `initial_padding=312`.
- **Dependencies/integration/risk/study notes:** Same integration theme as above; tail trimming/padding handling is a common failure point.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-pgs-remux`
- **Purpose:** Ensures PGS subtitle packets survive remux.
- **Important symbols/config:** `hdmv_pgs_subtitle` with two packets, zero durations in this variant.
- **Dependencies/integration/risk/study notes:** Baseline for subtitle payload integrity; duration inference intentionally not asserted here.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-pgs-remux-durations`
- **Purpose:** PGS remux test variant asserting subtitle duration writing.
- **Important symbols/config:** First subtitle duration `334` vs zero in plain variant.
- **Dependencies/integration/risk/study notes:** Complements previous test; catches regressions in duration propagation logic.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-prores-header-insertion-bz2`
- **Purpose:** Checks ProRes header-removal + BZip2-compressed block reconstruction.
- **Important symbols/config:** Two identical ProRes streams; repeated packet checksum `0x3625b1fc`.
- **Dependencies/integration/risk/study notes:** Targets Matroska compression + header insertion path; easy to break in refactoring.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-prores-zlib`
- **Purpose:** Validates zlib-compressed ProRes block decompression.
- **Important symbols/config:** Single ProRes stream with repeated frames/checksums.
- **Dependencies/integration/risk/study notes:** Complements bz2 test; compression backend changes can regress decoding parity.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-qt-mode`
- **Purpose:** Regression for QuickTime-compatibility mode content in Matroska.
- **Important symbols/config:** SVQ1 + PCM_U8, dense interleaving and variable video packet sizes.
- **Dependencies/integration/risk/study notes:** Legacy path coverage; demux timestamp alignment and codecprivate translation are fragile.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-side-data-pref-codec`
- **Purpose:** Tests side-data preference when both codec-level and packet/frame-level metadata exist.
- **Important symbols/config:** Repeated frame side data: display matrix, CLL, mastering metadata; first frame also has unregistered SEI.
- **Dependencies/integration/risk/study notes:** Validates precedence/merge policy; risk is duplicated/dropped metadata across frames.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-side-data-pref-packet`
- **Purpose:** Companion test preferring packet-level side data.
- **Important symbols/config:** Same side-data families as previous file with ordering differences; stream-level metadata also present.
- **Dependencies/integration/risk/study notes:** Checks deterministic precedence behavior; ordering-sensitive code can cause flaky diffs.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-spherical-mono`
- **Purpose:** Verifies spherical and stereo3D side-data extraction for mono 360 content.
- **Important symbols/config:** `Stereo 3D type=2D`, `Spherical Mapping projection=tiled equirectangular`, yaw/pitch/roll.
- **Dependencies/integration/risk/study notes:** Metadata-only assertion; prone to enum mapping regressions.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-spherical-mono-remux`
- **Purpose:** Remux equivalence for spherical-mapping streams and disposition/color metadata.
- **Important symbols/config:** Two H.264 streams with shared spherical/stereo side data; differing color fields and `forced` flag.
- **Dependencies/integration/risk/study notes:** Ensures side data survives alongside normal stream properties; flag/color field loss is common.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-stereo_mode`
- **Purpose:** Broad stereo-mode mapping test across multiple streams/languages.
- **Important symbols/config:** 7 Theora streams with tags like `left_right`, `bottom_top`, `row_interleaved_rl`, etc., plus Stereo 3D side data.
- **Dependencies/integration/risk/study notes:** Covers tag-to-side-data interpretation and localization tags; high combinatorial regression surface.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-vp8-alpha-remux`
- **Purpose:** Validates VP8 alpha channel transport via Matroska `BlockAdditional`.
- **Important symbols/config:** Packet side data `Matroska BlockAdditional` with per-frame extra payload sizes.
- **Dependencies/integration/risk/study notes:** Alpha data can silently drop if block-additional handling changes; key compatibility coverage.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-wavpack-missing-codecprivate`
- **Purpose:** Ensures fallback decoding/identification when WavPack codecprivate is missing/incomplete.
- **Important symbols/config:** Tiny `extradata` (`2` bytes), stereo WavPack, two packets.
- **Dependencies/integration/risk/study notes:** Guards robustness for malformed files; risk is strict-parser rejection regressions.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-xiph-lacing`
- **Purpose:** Regression for Xiph lacing packet split/reassembly in Matroska.
- **Important symbols/config:** Vorbis stream with many varying packet sizes/durations (128/576/1024 sample patterns).
- **Dependencies/integration/risk/study notes:** Lacing parser correctness test; off-by-one in lace decoding causes widespread checksum drift.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-zero-length-block`
- **Purpose:** Handles zero-sized subtitle block edge case with header removal compression.
- **Important symbols/config:** `subrip` packets and explanatory stream description tag.
- **Dependencies/integration/risk/study notes:** Malformed/edge input hardening; must avoid parser crashes or desync after zero block.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/matroska-zlib-decompression`
- **Purpose:** Verifies zlib-compressed subtitle block decompression.
- **Important symbols/config:** `dvd_subtitle` with extradata and one packet checksum.
- **Dependencies/integration/risk/study notes:** Container compression path for subtitle tracks; regression risk in inflate wrapper logic.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/maxis-xa`
- **Purpose:** Decoder reference for EA Maxis XA ADPCM audio.
- **Important symbols/config:** `adpcm_ea_maxis_xa`, stereo 22050Hz, fixed 28-sample packet cadence.
- **Dependencies/integration/risk/study notes:** Codec-specific decode determinism; predictor/state handling bugs quickly surface in checksum sequence.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/md5`
- **Purpose:** Simple checksum list reference (likely aggregate/utility fate check).
- **Important symbols/config:** Five bare MD5 lines, no stream metadata.
- **Dependencies/integration/risk/study notes:** Minimal context file; sensitive only to exact expected digest set/order.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mdec`
- **Purpose:** MDEC decoder conformance using per-frame rawvideo hashes.
- **Important symbols/config:** 304x224 @15fps rawvideo, long deterministic checksum progression.
- **Dependencies/integration/risk/study notes:** Pure decode regression oracle; entropy/IDCT changes will alter many frames.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mdec-v3`
- **Purpose:** Variant MDEC test for another bitstream/version behavior.
- **Important symbols/config:** 320x160 @15fps rawvideo; includes repeated identical-frame hash runs.
- **Dependencies/integration/risk/study notes:** Captures version-specific decode quirks; useful for catching accidental algorithm unification.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/media100`
- **Purpose:** Media100 MOV decoding/remux parity check.
- **Important symbols/config:** Two rawvideo streams 768x576 with identical first-frame checksum.
- **Dependencies/integration/risk/study notes:** Multi-stream handling for old MOV flavor; limited sample but good demux sanity guard.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mimic`
- **Purpose:** Mimic codec decode reference.
- **Important symbols/config:** 320x240 rawvideo with non-uniform PTS steps and frame checksums.
- **Dependencies/integration/risk/study notes:** Exercises timestamp parsing plus decode determinism; risk in packet timestamp conversion.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mjpeg-ticket3229`
- **Purpose:** Regression case tied to historical MJPEG issue (ticket 3229).
- **Important symbols/config:** 468x312 rawvideo, sparse frame PTS (0,6,8).
- **Dependencies/integration/risk/study notes:** Bugfix lock-in test; useful for edge timing/field handling regressions.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mjpegb`
- **Purpose:** MJPEGB decoder reference.
- **Important symbols/config:** 160x120 @12fps rawvideo, 10-frame checksum sequence.
- **Dependencies/integration/risk/study notes:** Canonical decode output; sensitive to color conversion and Huffman path changes.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mkv`
- **Purpose:** General MKV demux/remux reference with H.264+A AC.
- **Important symbols/config:** H.264 (`extradata 35`) + AAC (`extradata 2`), negative initial video PTS, dense interleave.
- **Dependencies/integration/risk/study notes:** Broad integration smoke test for timestamp reorder, B-frames, and audio sync.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mkv-1242`
- **Purpose:** Regression for issue/path “1242” in MKV handling.
- **Important symbols/config:** H.264 + AAC with tiny initial AAC packets and growing sizes.
- **Dependencies/integration/risk/study notes:** Likely stresses specific demux/timestamp corner; preserve exact packet timeline.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mlv-demux`
- **Purpose:** MLV demux integrity check.
- **Important symbols/config:** Single `CRC=0x937f8af3` expectation.
- **Dependencies/integration/risk/study notes:** Very narrow pass/fail signal; useful as quick detector of demux byte-level changes.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/motionpixels`
- **Purpose:** MotionPixels decoder conformance.
- **Important symbols/config:** 320x240 rawvideo, long 111-frame checksum sequence.
- **Dependencies/integration/risk/study notes:** Heavy decode regression coverage; any codec core change ripples widely.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-1elist-1ctts`
- **Purpose:** MOV edit-list + single CTTS table timing reference.
- **Important symbols/config:** Frame-checksum format v2, 640x480@24, monotonic dts=pts in output.
- **Dependencies/integration/risk/study notes:** Validates timestamp normalization after edit-list application.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-1elist-ends-last-bframe`
- **Purpose:** MOV edit-list case ending on last B-frame.
- **Important symbols/config:** Same framing style, different checksum sequence and final frame count.
- **Dependencies/integration/risk/study notes:** Targets end-of-stream reorder handling; easy off-by-one/drop risk.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-1elist-noctts`
- **Purpose:** Single edit-list case without CTTS.
- **Important symbols/config:** Matches 1elist-1ctts output sequence in provided ref.
- **Dependencies/integration/risk/study notes:** Confirms fallback timing path yields same decoded timeline here.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-2elist-elist1-ends-bframe`
- **Purpose:** Two-edit-list scenario with first list ending on B-frame.
- **Important symbols/config:** Frame checksums similar family to `mov-1elist-ends-last-bframe` with shifted later output.
- **Dependencies/integration/risk/study notes:** Multi-edit concatenation correctness; prone to segment boundary timing bugs.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-3elist`
- **Purpose:** Three edit-list baseline output.
- **Important symbols/config:** Distinct checksum set, constant 24fps timebase.
- **Dependencies/integration/risk/study notes:** Ensures cumulative edit processing; sensitive to rounding and splice ordering.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-3elist-1ctts`
- **Purpose:** Three edit-lists with one CTTS variant.
- **Important symbols/config:** Output sequence matches the “standard” 48-frame sample pattern shown in similar refs.
- **Dependencies/integration/risk/study notes:** Locks behavior where CTTS and edit lists interact but net timeline stays expected.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-3elist-encrypted`
- **Purpose:** Encrypted MOV variant for 3-edit-list handling.
- **Important symbols/config:** Same decoded rawvideo checksums as unencrypted 3elist in ref.
- **Dependencies/integration/risk/study notes:** Verifies decryption path is timing-equivalent to clear content.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-3elist-encrypted-kid`
- **Purpose:** Encrypted (explicit KID) counterpart of previous test.
- **Important symbols/config:** Identical decoded checksum sequence to `mov-3elist-encrypted`.
- **Dependencies/integration/risk/study notes:** Confirms KID signaling does not alter decode/timing outputs.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-440hz-10ms`
- **Purpose:** Tiny PCM MOV timing/data sanity sample.
- **Important symbols/config:** One mono packet, 960 samples at 44.1kHz (about 10ms-ish chunk reference naming).
- **Dependencies/integration/risk/study notes:** Quick demux/decode smoke test for audio framing and hash pipeline.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-aac-2048-priming`
- **Purpose:** AAC priming/skip-samples behavior test.
- **Important symbols/config:** First packet `pts=-2048` with skip-samples side data; long packet timeline ending with short final packet.
- **Dependencies/integration/risk/study notes:** Critical for gapless correctness and priming signaling; very sensitive to timestamp math.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-avif-demux-still-image-1-item`
- **Purpose:** AVIF still-image demux baseline for single item.
- **Important symbols/config:** AV1 stream, one frame, `tb=1/1`, 352x288.
- **Dependencies/integration/risk/study notes:** Validates image item extraction path from MOV/ISOBMFF.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-avif-demux-still-image-multiple-items`
- **Purpose:** AVIF multi-item file where selected still image should decode deterministically.
- **Important symbols/config:** Same single decoded frame/hash as 1-item case.
- **Dependencies/integration/risk/study notes:** Confirms item selection policy stability across multiple-image containers.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-bbi-elst-starts-b`
- **Purpose:** Edit-list scenario where timeline starts on B-frame with interleaved PCM.
- **Important symbols/config:** 1920x1080 rawvideo + 48kHz stereo PCM, long alternating frame/audio checksums.
- **Dependencies/integration/risk/study notes:** Stress test for A/V sync under B-frame reordering and edit-list offsets.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-channel-description`
- **Purpose:** Tests MOV channel description mapping into FFmpeg channel layouts.
- **Important symbols/config:** Eight mono PCM streams mapped to FL/FR/mono/LFE/BL/BR/DL/DR labels.
- **Dependencies/integration/risk/study notes:** Metadata mapping correctness; key risk is channel label canonicalization drift.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-cover-image`
- **Purpose:** Validates attached cover art extraction in MP4/MOV.
- **Important symbols/config:** AAC audio + MJPEG and PNG streams marked `DISPOSITION:attached_pic=1`.
- **Dependencies/integration/risk/study notes:** Ensures attached-pic disposition and still image stream parsing coexist with audio timeline.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-displaymatrix`
- **Purpose:** Display matrix interpretation test for MOV.
- **Important symbols/config:** `sample_aspect_ratio=1:2`, display matrix yields `rotation=-90`.
- **Dependencies/integration/risk/study notes:** Guards matrix-to-rotation conversion and SAR/DAR reporting consistency.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-elist-starts-ctts-2ndsample`
- **Purpose:** Edit-list starting point tied to second-sample CTTS behavior.
- **Important symbols/config:** 48-frame rawvideo checksum list, fixed 24fps tb.
- **Dependencies/integration/risk/study notes:** Edge timing regression lock for edit-list+CTTS offset application.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-elst-ends-betn-b-and-i`
- **Purpose:** Edit-list ending between B and I frame boundary.
- **Important symbols/config:** 320x240@25 rawvideo with 24 frames.
- **Dependencies/integration/risk/study notes:** Boundary truncation/reorder correctness; classic off-by-one end-cut risk.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-frag-encrypted`
- **Purpose:** Fragmented encrypted MOV decode reference.
- **Important symbols/config:** 120x52 rawvideo, 48 frame MD5 outputs.
- **Dependencies/integration/risk/study notes:** Combines fragment index parsing and decryption; timing and sample map errors are common.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-frag-encrypted-kid`
- **Purpose:** Same fragmented encrypted case with explicit KID path.
- **Important symbols/config:** Frame hash sequence identical to non-KID variant.
- **Dependencies/integration/risk/study notes:** Confirms key identification metadata does not perturb decoded output.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-frag-overlap`
- **Purpose:** Tests fragmented MOV handling when fragment timing overlaps.
- **Important symbols/config:** 640x360 rawvideo, repeated frame hashes at overlap points.
- **Dependencies/integration/risk/study notes:** Critical for duplicate/overlap resolution logic; regressions can duplicate/drop frames.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-guess-delay-1`
- **Purpose:** Verifies `has_b_frames` guessing heuristic case 1.
- **Important symbols/config:** Stream reports `has_b_frames=1`.
- **Dependencies/integration/risk/study notes:** Small but important heuristic regression pin.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-guess-delay-2`
- **Purpose:** Heuristic case 2 for B-frame delay estimation.
- **Important symbols/config:** `has_b_frames=2`.
- **Dependencies/integration/risk/study notes:** Ensures parser delay inference scales beyond single B-frame.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-guess-delay-3`
- **Purpose:** Additional heuristic case 3.
- **Important symbols/config:** Also expects `has_b_frames=2`.
- **Dependencies/integration/risk/study notes:** Guards stability across differing sample arrangements with same inferred delay.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-heic-demux-clap-irot-imir`
- **Purpose:** HEIC demux test for crop (`clap`), rotation (`irot`/matrix), and mirrored/orientation-related metadata.
- **Important symbols/config:** Two HEVC image streams; stream 0 has crop + rotation, stream 1 rotation only.
- **Dependencies/integration/risk/study notes:** Metadata synthesis from HEIF item properties; easy to regress when property precedence changes.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-heic-demux-still-image-1-item`
- **Purpose:** Basic HEIC single still-image extraction.
- **Important symbols/config:** One HEVC image frame at 1280x720.
- **Dependencies/integration/risk/study notes:** Baseline for HEIF primary item decode path.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-heic-demux-still-image-grid`
- **Purpose:** HEIC tile-grid derived image demux.
- **Important symbols/config:** Four HEVC tile streams plus `STREAM_GROUP type=Tile Grid` defining 2x2 assembly and dependent stream dispositions.
- **Dependencies/integration/risk/study notes:** Validates ISO BMFF image-item grouping; high risk in tile offsets/dependency flags.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/mov-heic-demux-still-image-iovl`
- **Purpose:** HEIC derived-image overlay/compose scenario.
- **Important symbols/config:** Two HEVC inputs, tile-grid-like `STREAM_GROUP` with positional offsets and one dependent stream.
- **Dependencies/integration/risk/study notes:** Covers derived image composition semantics; failures typically in component placement and stream dependency metadata.

