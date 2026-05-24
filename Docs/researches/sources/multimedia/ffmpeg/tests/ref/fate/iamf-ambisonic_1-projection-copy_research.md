# Research: sources/multimedia/ffmpeg/tests/ref/fate/iamf-ambisonic_1-projection-copy

Source group: `group-023663-5147b878585b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tests/ref/fate/hevc-two-first-slice`
- **Purpose:** Golden frame-checksum reference for an HEVC decoding edge case (“two first slice”), validating deterministic rawvideo output.
- **Important symbols/config:** `#format: frame checksums`, `#hash: MD5`, `#tb 0: 1/15`, 1920x1080 raw frames, per-frame MD5 rows for DTS/PTS `0..29`.
- **Dependencies:** HEVC decoder path, checksum generator used by FATE (`framecrc`-style output).
- **Integration role:** Regression guard for parser/decoder behavior around slice ordering and timestamp progression.
- **Risks:** Very brittle to any decoder output changes (even valid ones); pixel-format/timing changes will invalidate all hashes.
- **Study notes:** Frame size `3110400` implies fixed decoded buffer size; monotonic DTS=PTS indicates no B-frame reordering in this sample.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-cmfa`
- **Purpose:** Reference for HLS CMAF audio demux/parse correctness.
- **Important symbols/config:** AAC stream metadata (`#extradata`, `44100`, `3.0`) plus packet-level DTS/PTS/duration/size/hash.
- **Dependencies:** HLS demuxer + CMAF/fMP4 parsing + AAC packet extraction.
- **Integration role:** Verifies CMAF playlist/segment handling preserves packet boundaries and timing.
- **Risks:** Extradata format/ordering changes can fail test despite functional compatibility.
- **Study notes:** Constant `duration=1024` reflects AAC frame cadence; varying packet size is expected.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-discont-start`
- **Purpose:** Playlist text reference ensuring discontinuity marker placement.
- **Important symbols/config:** `#EXT-X-DISCONTINUITY` before first listed segments.
- **Dependencies:** HLS muxer playlist writer.
- **Integration role:** Confirms discontinuity-at-start behavior.
- **Risks:** Sensitive to formatting/ordering only; semantic-equivalent formatting changes still fail.
- **Study notes:** Minimal manifest-like oracle (string-level, not media-level validation).

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-fmp4`
- **Purpose:** Golden PCM packet dump for HLS fMP4 path.
- **Important symbols/config:** `pcm_s16le`, mono, `tb 1/44100`, repeated `duration=1152`, per-packet hash list.
- **Dependencies:** HLS demuxer + fMP4 fragment parser + decode/output conversion path.
- **Integration role:** Ensures fragment stitching and timestamp continuity decode identically.
- **Risks:** Long checksum sequence is high-maintenance; harmless decoder math/timing tweaks can break it.
- **Study notes:** Useful baseline for comparing other HLS refs (`segment-single`, `segment-size`) that intentionally resemble it.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-fmp4_ac3`
- **Purpose:** Stream metadata reference for AC-3 in HLS fMP4.
- **Important symbols/config:** `codec_name=ac3`, `sample_fmt=fltp`, `channels=6`, `channel_layout=5.1(side)`, audio service side data.
- **Dependencies:** AC-3 parser metadata mapping, stream-side-data export.
- **Integration role:** Ensures AC-3 track characteristics are preserved through demux/probe.
- **Risks:** Side-data naming/format changes can cause failures without bitstream regressions.
- **Study notes:** Metadata-centric test (no packet hash rows).

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-independent-segments`
- **Purpose:** Verifies emission of independent-segments playlist tag.
- **Important symbols/config:** Single `#EXT-X-INDEPENDENT-SEGMENTS` line.
- **Dependencies:** HLS muxer playlist flags.
- **Integration role:** Contract test for HLS signaling.
- **Risks:** Pure text brittleness.
- **Study notes:** Best read as option-to-tag mapping test.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-init-time`
- **Purpose:** Packet-hash reference for HLS init segment/time behavior.
- **Important symbols/config:** PCM mono, `1152` sample durations, long deterministic hash stream.
- **Dependencies:** HLS muxer/demuxer init segment logic and timestamp origin handling.
- **Integration role:** Guards init-time option effects on resulting packet timeline/content.
- **Risks:** Very sensitive to timestamp rounding and packetization policy changes.
- **Study notes:** Compare against `hls-fmp4`/`hls-list-size` to isolate option-specific diffs.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-list-size`
- **Purpose:** Reference for playlist window/list-size behavior with decoded packet oracle.
- **Important symbols/config:** Same PCM-style packet table shape as other HLS audio refs.
- **Dependencies:** HLS list management plus demux/decode chain.
- **Integration role:** Ensures list-size policy changes do not corrupt media continuity.
- **Risks:** Huge checksum data increases churn when internals change.
- **Study notes:** Often used with playlist-text tests to cover both signaling and media integrity.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-playlist-type-event`
- **Purpose:** Playlist tag validation for EVENT mode.
- **Important symbols/config:** `#EXT-X-PLAYLIST-TYPE:EVENT`, `#EXT-X-ENDLIST`.
- **Dependencies:** HLS muxer playlist-type option.
- **Integration role:** Text-level regression guard for EVENT output.
- **Risks:** Formatting-only brittleness.
- **Study notes:** Presence of `ENDLIST` here reflects finite test asset, not necessarily live behavior.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-playlist-type-vod`
- **Purpose:** Playlist tag validation for VOD mode.
- **Important symbols/config:** `#EXT-X-PLAYLIST-TYPE:VOD`, `#EXT-X-ENDLIST`.
- **Dependencies:** HLS muxer.
- **Integration role:** Confirms VOD-specific signaling.
- **Risks:** Same text brittleness as EVENT variant.
- **Study notes:** Pairs with EVENT test for mode differentiation.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-round-durations`
- **Purpose:** Verifies duration rounding policy in `EXTINF`.
- **Important symbols/config:** `#EXTINF:1,` repeated (integer-rounded durations).
- **Dependencies:** HLS muxer duration formatter.
- **Integration role:** Prevents regressions in advertised segment duration formatting.
- **Risks:** Locale/formatting tweaks may break expected text.
- **Study notes:** Focus is representation, not packet content.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-segment-single`
- **Purpose:** Packet oracle for single-file/segment HLS mode.
- **Important symbols/config:** PCM mono, fixed `1152` duration packets, long hash list.
- **Dependencies:** HLS segmentation mode handling, demux+decode path.
- **Integration role:** Ensures single-segment option preserves decode output determinism.
- **Risks:** Duplicated large hash tables are costly to update.
- **Study notes:** Largely mirrors `hls-fmp4`, useful for option-delta analysis.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-segment-size`
- **Purpose:** Packet oracle tied to segment-size-driven behavior.
- **Important symbols/config:** Same packet schema as adjacent HLS PCM refs.
- **Dependencies:** HLS segment sizing logic and downstream decode stability.
- **Integration role:** Confirms segment sizing changes do not alter decoded sample stream unexpectedly.
- **Risks:** Highly sensitive to packet boundary shifts.
- **Study notes:** Compare with `hls-segment-single` to identify size-policy effects.

## `sources/multimedia/ffmpeg/tests/ref/fate/hls-start-number`
- **Purpose:** Validates media-sequence/start-number handling in playlist.
- **Important symbols/config:** `#EXT-X-MEDIA-SEQUENCE:100` and numbered segment filenames.
- **Dependencies:** HLS muxer numbering config.
- **Integration role:** Ensures sequence offset propagates correctly into manifest and segment naming.
- **Risks:** Pure naming/format brittleness.
- **Study notes:** Good sanity check for restart/resume workflows.

## `sources/multimedia/ffmpeg/tests/ref/fate/hmac`
- **Purpose:** Known-answer outputs for HMAC implementations across digest sizes.
- **Important symbols/config:** Multiple hex digests of varying lengths (MD5/SHA-family style outputs).
- **Dependencies:** Crypto/HMAC routines and test vectors.
- **Integration role:** Low-level correctness guard independent of mux/demux.
- **Risks:** If vector ordering changes, failures may be noisy though algorithm is fine.
- **Study notes:** Length progression indicates multi-algorithm coverage.

## `sources/multimedia/ffmpeg/tests/ref/fate/hxvs-demux`
- **Purpose:** Demux reference for HXVS container with interleaved HEVC video + G.711 A-law audio.
- **Important symbols/config:** Dual stream metadata, `tb 1/1000`, video packet flags (`F=0x0`), mixed packet chronology.
- **Dependencies:** HXVS demuxer, HEVC bitstream extraction, pcm_alaw handling.
- **Integration role:** Ensures stream discovery, interleaving, timestamps, and packet sizes remain stable.
- **Risks:** Interleaving/timestamp parser tweaks can cascade into many row diffs.
- **Study notes:** Audio packets are regular 20 ms/160-byte cadence; video arrives at irregular intervals.

## `sources/multimedia/ffmpeg/tests/ref/fate/iamf-5_1-copy`
- **Purpose:** Metadata-level reference for IAMF copy/remux in a 5.1-capable scalable setup (Opus).
- **Important symbols/config:** 4 Opus streams, `STREAM_GROUP` sections (`IAMF Audio Element`, `IAMF Mix Presentation`), layer/layout metadata, demixing/recon gain parameter blocks.
- **Dependencies:** IAMF mux/demux metadata serializer, stream disposition handling.
- **Integration role:** Verifies copy path preserves IAMF structure IDs, relationships, and loudness/signaling fields.
- **Risks:** IAMF schema evolution or field ordering changes can break snapshot tests.
- **Study notes:** Compare with `iamf-5_1-demux`; content is intentionally near-identical.

## `sources/multimedia/ffmpeg/tests/ref/fate/iamf-5_1-demux`
- **Purpose:** Demux-side IAMF 5.1 metadata oracle.
- **Important symbols/config:** Same stream groups/components as copy variant, with Opus stream descriptors.
- **Dependencies:** IAMF demux parser + probe printer.
- **Integration role:** Confirms parser reconstructs audio element/mix-presentation graph correctly.
- **Risks:** Textual dump format changes cause broad diffs.
- **Study notes:** Useful baseline for distinguishing demux defects vs remux/copy defects.

## `sources/multimedia/ffmpeg/tests/ref/fate/iamf-5_1_4`
- **Purpose:** End-to-end IAMF scalable layout test up to 5.1.4 using FLAC-coded layers.
- **Important symbols/config:** File checksum/size lines, 6 streams, packet rows, `Skip Samples` side data, stream groups with 4 layouts (stereo→5.1.4).
- **Dependencies:** IAMF parser, FLAC framing, stream-group/layer metadata.
- **Integration role:** Validates both packet decode determinism and high-level scalable metadata.
- **Risks:** High complexity (packets + metadata) means frequent rebaselining after parser/codec changes.
- **Study notes:** `default_w`, `nb_layers`, and `sound_system` entries are key fields for scalability semantics.

## `sources/multimedia/ffmpeg/tests/ref/fate/iamf-7_1_4`
- **Purpose:** IAMF scalable test for 7.1.4-style path (with intermediate layouts like 3.1.2/7.1.2).
- **Important symbols/config:** 7 FLAC streams, packet table, stream-group layout mapping to `stereo`, `3.1.2`, `7.1.2`, `7.1.4`.
- **Dependencies:** IAMF layout mapping logic, FLAC decoding, metadata export.
- **Integration role:** Regression guard for non-5.1 scalable topologies.
- **Risks:** Channel-layout label canonicalization changes can break text refs.
- **Study notes:** Compare with `iamf-5_1_4` to understand topology-driven metadata differences.

## `sources/multimedia/ffmpeg/tests/ref/fate/iamf-9_1_6`
- **Purpose:** High-channel-count IAMF validation including separate audio elements and mix presentation.
- **Important symbols/config:** 10 FLAC streams, multiple `STREAM_GROUP`s (one 16-ch element, one stereo element, one mix presentation), `sound_system=9.1.6`.
- **Dependencies:** IAMF multi-element graph handling, high channel-count layout support.
- **Integration role:** Stress test for object/model relationships and disposition dependencies at large scale.
- **Risks:** Most fragile IAMF ref here due to many linked IDs and groups.
- **Study notes:** Track `stream_id` references in mix presentation to verify graph integrity.

## `sources/multimedia/ffmpeg/tests/ref/fate/iamf-ambisonic_1`
- **Purpose:** IAMF first-order ambisonics baseline (non-projection mode).
- **Important symbols/config:** 4 mono FLAC streams, `audio_element_type=1`, `channel_layout=ambisonic 1`, `ambisonics_mode=0`.
- **Dependencies:** IAMF ambisonics metadata parser and stream grouping.
- **Integration role:** Ensures ambisonics signaling and dependent stream dispositions are correct.
- **Risks:** Ambisonics field naming/mode handling is easy to regress.
- **Study notes:** Contrasts directly with projection variant (`ambisonics_mode=1`).

## `sources/multimedia/ffmpeg/tests/ref/fate/iamf-ambisonic_1-projection`
- **Purpose:** Ambisonics projection-mode reference with explicit demixing matrix.
- **Important symbols/config:** `ambisonics_mode=1`, `demixing_matrix=...` rational coefficients, same 4-mono stream structure.
- **Dependencies:** IAMF projection metadata parsing/printing.
- **Integration role:** Guards matrix serialization/parsing and mode-specific semantics.
- **Risks:** Matrix formatting precision/order changes can cause false failures.
- **Study notes:** Matrix shown is near-identity mapping; useful sanity vector.

## `sources/multimedia/ffmpeg/tests/ref/fate/iamf-ambisonic_1-projection-copy`
- **Purpose:** Copy/remux metadata reference for ambisonics projection in Opus-based IAMF.
- **Important symbols/config:** 4 Opus mono streams, ambisonics projection matrix retained, mix presentation with parameter IDs (`998/999`) and loudness fields.
- **Dependencies:** IAMF copy path, Opus extradata preservation, group/parameter ID stability.
- **Integration role:** Confirms copy operation does not lose ambisonics projection semantics.
- **Risks:** ID renumbering or default-field normalization can invalidate expected dump.
- **Study notes:** Compare with FLAC projection demux ref to separate codec vs metadata-path effects.

