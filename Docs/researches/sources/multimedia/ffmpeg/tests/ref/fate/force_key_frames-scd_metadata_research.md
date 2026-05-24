# Research: sources/multimedia/ffmpeg/tests/ref/fate/force_key_frames-scd_metadata

Source group: `group-023653-344e1e04a68f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/flv-demux`
- **Purpose:** Golden FATE reference for FLV demuxing correctness (packet timeline + final stream/format descriptors).
- **Important symbols/configuration:** `packet|...` rows validate `pts/dts/duration/size/pos/flags/data_hash`; early packets carry `side_datum/new_extradata`; terminal `stream|...` blocks describe H.264 (`avc1.4d4015`) and AAC (`mp4a.40.2`); `format|...` includes FLV metadata tags.
- **Dependencies:** FLV demuxer behavior, ffprobe/ffmpeg dump schema, CRC32 hashing, deterministic test asset parsing.
- **Integration role:** Used by FATE diff-based regression checks; catches packet ordering, timestamping, extradata injection, and metadata parsing regressions.
- **Risks:** Very brittle to harmless output-shape changes (field order, rounding, metadata formatting, probe fields); metadata/tag handling changes can fail the test even if playback is fine.
- **Study notes:** Video cadence is mostly ~33 ms (`30/1` avg), audio packets ~46 ms (`22050 Hz AAC` framing); keyframe-marked video packets appear at intervals with large size spikes.

### `sources/multimedia/ffmpeg/tests/ref/fate/fmvc-type1`
- **Purpose:** Reference `framecrc` output for FMVC type1 decoding path.
- **Important symbols/configuration:** Header lines define `#tb 1/15`, `rawvideo`, `664x382`, `sar 0/1`; each frame row contains PTS/DTS/duration/byte-size (`760944`) and CRC.
- **Dependencies:** FMVC demux/decoder path and framecrc serializer.
- **Integration role:** Validates exact decoded frame content and timing for this variant.
- **Risks:** Rawvideo CRC baselines are strict; even minor pixel-format or rounding changes break expected checksums.
- **Study notes:** Only 6 frames are present; all same payload size, changing CRC per frame.

### `sources/multimedia/ffmpeg/tests/ref/fate/fmvc-type2`
- **Purpose:** Reference `framecrc` output for FMVC type2 variant.
- **Important symbols/configuration:** `#tb 1/10`, `rawvideo`, `768x576`, frame size `1327104`; per-frame CRC sequence includes repeated hashes.
- **Dependencies:** Same as type1, but for type2 sample/decoder behavior.
- **Integration role:** Confirms timing/content for longer sequence (28 frames shown) and duplicate-frame handling.
- **Risks:** Sensitive to decoder changes that alter repeated-frame emission or pixel output.
- **Study notes:** Repeated CRC runs (`0xa73c232d`, `0xdb3879da`, `0xc85a041d`) indicate intentional duplicate decoded frames in source.

### `sources/multimedia/ffmpeg/tests/ref/fate/force_key_frames`
- **Purpose:** Aggregate regression artifact for force-keyframe encode workflow.
- **Important symbols/configuration:** MD5 for generated AVI, file size (`574816`), MD5 for generated `framecrc` dump, plus quality summary (`stddev`, `PSNR`, `MAXDIFF`, `bytes`).
- **Dependencies:** Encoder determinism, muxer output determinism, framecrc generation, metric computation pipeline.
- **Integration role:** Quick integrity gate ensuring forced keyframe pipeline still produces expected file + frame-level output + quality stats.
- **Risks:** Hash-based checks are highly fragile across codec/muxer tuning changes, even if behavior remains acceptable.
- **Study notes:** This file is metadata/checksum-centric, unlike the long per-frame references.

### `sources/multimedia/ffmpeg/tests/ref/fate/force_key_frames-scd_metadata`
- **Purpose:** Reference output for force-keyframe behavior driven by scene-change metadata path.
- **Important symbols/configuration:** `#tb 1/25`, `mpeg2video`, `2x2`; rows include `F=0x0`, `S=1`, and `"Quality stats"` side-data checksum fields; periodic larger packets (`size 57`) among many `size 24` frames.
- **Dependencies:** Force-keyframes logic + scene-change metadata propagation + MPEG-2 encoder determinism.
- **Integration role:** Verifies metadata-informed keyframe placement and side-data stability in framecrc output.
- **Risks:** Side-data formatting/checksum changes and keyframe decision-threshold changes can fail test without obvious visual regressions.
- **Study notes:** Pattern is strongly repetitive with periodic larger-frame insertions, consistent with recurring forced-I-frame events.

### `sources/multimedia/ffmpeg/tests/ref/fate/force_key_frames-source`
- **Purpose:** Reference for force-keyframe behavior using source-driven timing/selection mode.
- **Important symbols/configuration:** Same structural fields as `scd_metadata` (`#tb 1/25`, `mpeg2video`, `2x2`, quality side-data), but much longer evolving CRC progression.
- **Dependencies:** Source-timestamp/keyframe policy logic, encoder determinism, framecrc formatting.
- **Integration role:** Complements `scd_metadata` by validating a different keyframe forcing strategy under the same tiny test stream.
- **Risks:** Any policy tweak (source mapping, GOP alignment, rounding) shifts many downstream CRC rows.
- **Study notes:** Compared with `scd_metadata`, this reference shows broader checksum evolution (less short-cycle repetition), suggesting different frame-selection dynamics.

### `sources/multimedia/ffmpeg/tests/ref/fate/force_key_frames-source-drop`
- **Purpose:** Reference for source-driven keyframe forcing under frame-drop conditions.
- **Important symbols/configuration:** `#tb 1/1` (not `1/25`), same `mpeg2video 2x2`; includes several `size 57` packets interleaved with `size 24` packets and short total sequence.
- **Dependencies:** Frame-drop path, timebase rescaling, force-keyframes decision logic, MPEG-2 deterministic output.
- **Integration role:** Guards an edge case where dropping/resampling frames could break keyframe forcing or ordering.
- **Risks:** Timebase conversion and drop policy are common regression points; tiny stream makes failures subtle but checksum-visible.
- **Study notes:** Short trace with repeated reset-like segments is useful for spotting discontinuity handling bugs quickly.

