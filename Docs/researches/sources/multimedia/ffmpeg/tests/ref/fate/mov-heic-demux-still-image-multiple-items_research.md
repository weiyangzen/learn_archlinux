# Research: sources/multimedia/ffmpeg/tests/ref/fate/mov-heic-demux-still-image-multiple-items

Source group: `group-023666-78eb0b8537f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-heic-demux-still-image-iovl-2`
- **Purpose:** Golden output for HEIC still-image demux with an `iovl`-style derived image represented as a Tile Grid stream group.
- **Important symbols/config:** One HEVC stream (`1280x720`), `STREAM_GROUP type=Tile Grid`, `nb_tiles=2`, component tile size `640x360`, derived-image title tag.
- **Dependencies:** MOV/HEIF item parser, HEVC sample entry parsing, stream-group/component serialization.
- **Integration role:** Verifies FFmpeg reports derived-image grid topology and stream dispositions consistently.
- **Risks:** Tile offsets and stream-group formatting are brittle; small parser/printing changes can break ref tests.
- **Study notes:** Note separation between the media stream and the logical Tile Grid group metadata.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-heic-demux-still-image-multiple-items`
- **Purpose:** Reference for HEIC with multiple still-image items mapped to multiple video streams.
- **Important symbols/config:** Two HEVC streams, same geometry (`1280x720`), one packet per stream.
- **Dependencies:** HEIF item-to-track mapping, per-stream extradata handling.
- **Integration role:** Confirms multi-item extraction produces distinct streams with stable ordering/checksums.
- **Risks:** Stream-order regressions and item-selection policy changes.
- **Study notes:** Minimal fixture focused on stream count and identity, not metadata complexity.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-heic-demux-still-image-multiple-thumb`
- **Purpose:** Reference for HEIC still image plus multiple thumbnail images and heavy EXIF side-data extraction.
- **Important symbols/config:** Stream 0 HEVC main image (`1920x1280`), streams 1/2 MJPEG thumbnails; extensive `TAG:Exif...` and maker-note dump; EXIF side-data attached.
- **Dependencies:** HEIF item relationship parsing, MJPEG item demux, EXIF parser, side-data export.
- **Integration role:** Stress test for metadata fidelity, thumbnail stream discovery, and tag propagation.
- **Risks:** Very high brittleness (tag order/format changes, parser normalization, vendor maker-note decoding changes).
- **Study notes:** Good file for validating metadata regressions; content includes real-world noisy maker-note fields.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-ibi-elst-starts-b`
- **Purpose:** Frame-checksum reference for MOV edit-list timing behavior (`elst`) in a rawvideo case.
- **Important symbols/config:** `tb=1/25`, `320x240 rawvideo`, sequential DTS/PTS 0..23 with fixed frame size.
- **Dependencies:** MOV edit-list parser and timestamp mapping.
- **Integration role:** Ensures demux timing resolves to deterministic frame sequence/checksums.
- **Risks:** Timestamp rewrite logic or edit-list interpretation changes can alter frame selection/order.
- **Study notes:** Use as a baseline for “clean” output after edit-list handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-init-nonkeyframe`
- **Purpose:** Packet-level reference for MP4 where early packets are non-key and decode/display order is reordered.
- **Important symbols/config:** Many packets with `pts != dts` (B-frame reordering), mostly `flags=___`, late key packet `flags=K__`, some discard flags `_D_`.
- **Dependencies:** MOV demux indexing, CTS/DTS offset handling, keyframe flag propagation.
- **Integration role:** Guards initialization/index logic when stream start is not a keyframe.
- **Risks:** Reorder math or keyframe detection changes can silently break seeking/startup behavior.
- **Study notes:** Focus on monotonic DTS vs display PTS and flag transitions.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-invalid-elst-entry-count`
- **Purpose:** Regression reference for invalid `elst` entry count handling.
- **Important symbols/config:** `640x480 rawvideo`, `tb=1/24`, long deterministic checksum list.
- **Dependencies:** MOV error-tolerant edit-list parsing and fallback behavior.
- **Integration role:** Confirms demuxer survives malformed edit-list metadata and still outputs stable frames.
- **Risks:** Error-handling policy shifts (strict vs tolerant) may change pass/fail behavior.
- **Study notes:** Useful for validating robustness rather than format richness.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mime-codecstring`
- **Purpose:** Verifies MIME codec-string generation.
- **Important symbols/config:** `avc1.64001e` for H.264 and `mp4a.40.2` for AAC.
- **Dependencies:** Codec-tag/profile-level mapping logic.
- **Integration role:** Ensures RFC 6381-style strings stay correct for manifest/stream signaling.
- **Risks:** Profile-level parsing changes can alter emitted strings.
- **Study notes:** Small but high-impact for DASH/HLS compatibility.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp3-demux`
- **Purpose:** Packet/checksum reference for MP3 demux in MOV/MP4 context.
- **Important symbols/config:** `tb=1/44100`, stereo MP3, constant sample duration `1152`, variable packet sizes/checksums.
- **Dependencies:** MP3 frame parser, MOV sample-table timing.
- **Integration role:** Validates packet boundaries/timestamps and VBR behavior.
- **Risks:** Off-by-one timing or frame aggregation changes.
- **Study notes:** Watch for stable `1152` sample cadence even as size varies.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-chapters`
- **Purpose:** Reference for chapter extraction from MP4.
- **Important symbols/config:** Vorbis audio stream plus 4 chapter blocks with millisecond time base and titles.
- **Dependencies:** MP4 chapter atom parsing, metadata/text decoding.
- **Integration role:** Confirms chapter boundaries/titles are exposed exactly.
- **Risks:** Time-base conversion or UTF metadata handling regressions.
- **Study notes:** Includes file hash/size preamble and negative initial audio PTS, both worth preserving.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-disposition-mpegts-remux`
- **Purpose:** Ensures accessibility disposition flags survive MPEG-TS→MP4 remux path.
- **Important symbols/config:** Two AC-3 streams; stream 0 has `hearing_impaired/captions`; stream 1 has `visual_impaired/descriptions`; JSON dump validates flags.
- **Dependencies:** Disposition mapping logic across container remux.
- **Integration role:** Regression guard for accessibility metadata preservation.
- **Risks:** Container-flag translation bugs can drop/flip accessibility semantics.
- **Study notes:** Key value is in JSON `disposition` blocks, not packet payload.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-extended-atom`
- **Purpose:** Validates parsing of MP4 extended-size atom headers.
- **Important symbols/config:** Single key video packet at `pos=16` (typical 64-bit atom size header footprint).
- **Dependencies:** MOV atom reader for 32-bit/64-bit size variants.
- **Integration role:** Prevents regressions in core box-walking logic.
- **Risks:** Low-level atom parsing bugs can cascade to total demux failure.
- **Study notes:** Minimal fixture for one specific structural edge case.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-fragmented-ttml-dfxp`
- **Purpose:** Reference for fragmented MP4/ISMV TTML extraction in DFXP form.
- **Important symbols/config:** Multiple emitted TTML XML docs, subtitle packet list with long timescale units (`20020000` etc), per-packet CRC32.
- **Dependencies:** fMP4 fragment timing, `dfxp`/TTML track parsing, XML payload extraction.
- **Integration role:** Verifies subtitle fragmentation, timing, and text fidelity across segments.
- **Risks:** Time-scale rounding, XML normalization, or packetization boundary changes.
- **Study notes:** Includes many styling/edge subtitle cases (hidden text, invalid-tag behavior probes).

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-fragmented-ttml-stpp`
- **Purpose:** Same subtitle corpus as above but for `stpp` signaling in MP4.
- **Important symbols/config:** TTML docs plus subtitle packets with compact time units (`2002`, `4004`, ...), CRC32 checks.
- **Dependencies:** `stpp` sample entry parsing, fragment timeline mapping.
- **Integration role:** Cross-check that STPP path matches expected text/timing behavior.
- **Risks:** Codec-tag-specific path drift between `dfxp` and `stpp`.
- **Study notes:** Useful paired comparison with the DFXP ref to isolate timescale/packaging differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-iamf-5_1_4`
- **Purpose:** IAMF-in-MP4 demux reference for scalable 5.1.4 presentation.
- **Important symbols/config:** 6 FLAC streams, two `STREAM_GROUP`s (`IAMF Audio Element`, `IAMF Mix Presentation`), layer layouts stereo → 5.1(side) → 5.1.2 → 5.1.4, demixing and mix-config parameter blocks.
- **Dependencies:** IAMF descriptor parser, stream-group model, FLAC-in-MP4 handling.
- **Integration role:** Verifies FFmpeg exports both packet data and IAMF structural metadata/dispositions.
- **Risks:** Group membership/indexing and layout mapping bugs; dependent-stream flags are easy to regress.
- **Study notes:** Last packets include skip-samples side data; important for end trimming correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-iamf-7_1_4-video-first`
- **Purpose:** IAMF + video interleaving case where video stream appears before IAMF audio streams.
- **Important symbols/config:** 1 MPEG-4 video stream + 7 FLAC audio streams; IAMF element/mix groups define stereo/3.1.2/7.1.2/7.1.4 presentations; many `dependent=1` audio streams.
- **Dependencies:** Multi-stream interleaving, IAMF parsing with non-audio-first ordering, stream indexing consistency.
- **Integration role:** Guards against assumptions that IAMF starts at stream 0 or that audio comes first.
- **Risks:** Stream index remapping and group linkage errors when video precedes audio.
- **Study notes:** Good stress case for parser statefulness across mixed media types.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-iamf-7_1_4-video-first-2`
- **Purpose:** Per-stream extraction reference (single stereo FLAC component from the 7.1.4 set).
- **Important symbols/config:** One FLAC stereo stream, 11 packets, matching checksum pattern seen in multi-stream fixture.
- **Dependencies:** Stream selection/demux isolation.
- **Integration role:** Confirms individual scalable component can be demuxed deterministically.
- **Risks:** Stream-selection bugs or accidental metadata bleed from group context.
- **Study notes:** Useful for debugging one layer without full IAMF complexity.

### `sources/multimedia/ffmpeg/tests/ref/fate/mov-mp4-iamf-7_1_4-video-first-3`
- **Purpose:** Per-stream extraction reference for mono FLAC component.
- **Important symbols/config:** One FLAC mono stream with packet/checksum sequence paralleling the main IAMF fixture.
- **Dependencies:** Mono FLAC path, stream extraction by index.
- **Integration role:** Complements `-2` by validating non-stereo component isolation.
- **Risks:** Channel-layout misreporting or wrong extradata mapping for selected streams.
- **Study notes:** Compare with `-2` to verify channel-layout-dependent metadata only.



