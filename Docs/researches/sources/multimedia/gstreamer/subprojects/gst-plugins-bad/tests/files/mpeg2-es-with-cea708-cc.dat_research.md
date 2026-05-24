# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/mpeg2-es-with-cea708-cc.dat

Source group: `group-024675-dd8b7aa063c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/README.applemedia-tests.md`
- **Purpose:** Documents how to regenerate tiny MP4 fixtures used by AppleMedia-related pipeline tests.
- **Key symbols/config:** `gst-launch-1.0 -e`; `videotestsrc`/`audiotestsrc`; codecs `vp9enc`, `av1enc`, `vp8enc`, `x264enc`, `voaacenc`, `opusenc`; muxing via `qtmux`; explicit caps (160x90, 15 fps, ~1s, I420, audio rates 44.1k/48k).
- **Dependencies:** Requires GStreamer CLI and relevant encoder/muxer plugins (`bad`/`ugly`/`good` sets depending on codec).
- **Integration role:** Source-of-truth for deterministic fixture generation, enabling reproducible codec/container compatibility tests.
- **Risks/study notes:** Encoder defaults can vary across versions; if bitstreams change, tests sensitive to exact sample structure may need updates.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/av1_only.mp4`
- **Purpose:** Binary fixture MP4 carrying AV1 video only.
- **Key symbols/config:** ISO BMFF atoms (`ftyp`, `mdat`, `moov`); sample entry `av01`; `av1C` config present; color/pixel aspect boxes (`colr`, `pasp`); single video track metadata indicates 15 samples.
- **Dependencies:** Demuxing/parsing support for MP4 + AV1 (`qtdemux` + AV1 parser/decoder path).
- **Integration role:** Validates AV1-in-MP4 handling without audio-stream interactions.
- **Risks/study notes:** Binary fixture is opaque in diffs; use `mp4dump`/`gst-discoverer-1.0` for structural validation after regeneration.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/barcode.png`
- **Purpose:** PNG image fixture (likely for image/video/filter test inputs with high-contrast patterning).
- **Key symbols/config:** PNG chunks include `IHDR`, `gAMA`, `sRGB`, `cHRM`, `pHYs`; dimensions from `IHDR` are `0x72 x 0x50` (114x80).
- **Dependencies:** PNG decoder path in test stack.
- **Integration role:** Static deterministic visual asset for decode/render/analysis tests.
- **Risks/study notes:** Color-management chunks may affect expected pixel values if tests ignore color transform differences.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/blue-square.png`
- **Purpose:** Minimal PNG fixture for simple image-path tests.
- **Key symbols/config:** `IHDR` indicates `8x8`; color type appears truecolor (`08 02`); includes `tEXt` comment “Created with GIMP”.
- **Dependencies:** Basic PNG parsing/decoding.
- **Integration role:** Tiny low-cost fixture for smoke tests or conversion checks.
- **Risks/study notes:** Very small images can expose edge behavior (stride/padding/scaler assumptions).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/h264_aac.mp4`
- **Purpose:** MP4 fixture with H.264 video + AAC audio.
- **Key symbols/config:** `avc1` video sample entry with `avcC`; `mp4a` audio sample entry (`esds`); x264 encoder signature string embedded; two `trak` atoms (video+audio), each with sample tables.
- **Dependencies:** MP4 demux + H.264 parser/decoder + AAC parser/decoder.
- **Integration role:** Exercises common AVC/AAC multiplexed playback path and A/V synchronization behavior.
- **Risks/study notes:** Embedded encoder metadata may vary by x264 build; binary snapshots should be regenerated using documented pipeline for consistency.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/h264_opus.mp4`
- **Purpose:** MP4 fixture with H.264 video + Opus audio.
- **Key symbols/config:** `avc1` + `Opus` sample entries; Opus-specific config box (`dOps`) present; dual-track MP4 structure.
- **Dependencies:** MP4 demux capable of Opus-in-MP4 plus H.264 path.
- **Integration role:** Validates less-common MP4 audio pairing (Opus) with standard H.264 video.
- **Risks/study notes:** Opus-in-MP4 support is historically less universal than AAC; useful for compatibility regression detection.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/mpeg2-es-with-cea708-cc.dat`
- **Purpose:** MPEG-2 elementary stream fixture containing CEA-708 closed-caption user data.
- **Key symbols/config:** Repeated `GA94` markers in payload are consistent with ATSC user_data registration carrying caption packets; repeated GOP/picture patterns suggest looped synthetic stream.
- **Dependencies:** MPEG-2 parser/demux components and caption extraction/decoder path (CEA-708 handling).
- **Integration role:** Targeted fixture for validating extraction of embedded CC data from MPEG-2 ES.
- **Risks/study notes:** Binary-only fixture is hard to audit manually; verify with bitstream analyzers that caption service blocks remain intact after any regeneration.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/s16be-id3v2.aiff`
- **Purpose:** AIFF audio fixture with big-endian 16-bit PCM and embedded ID3v2 metadata/artwork.
- **Key symbols/config:** `FORM/AIFF` container; chunks include `NAME`, `COMM`, `SSND`; trailing `ID3` block contains frames like `TIT2`, `TALB`, `TPE1`, `TCON`, `TBPM`, `APIC` (JPEG artwork).
- **Dependencies:** AIFF demux/decoder plus ID3 tag parser path.
- **Integration role:** Ensures metadata extraction works when ID3v2 is embedded in AIFF, not just MP3/MP4 contexts.
- **Risks/study notes:** Large embedded APIC payload inflates fixture size; metadata parsing regressions may appear as charset/frame-interpretation issues.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/vp8_aac.mp4`
- **Purpose:** MP4 fixture with VP8 video + AAC audio.
- **Key symbols/config:** Video sample entry `vp08`; audio `mp4a` with `esds`; two-track MP4 with expected small sample tables for ~1s clip.
- **Dependencies:** MP4 demux + VP8-in-MP4 support + AAC path.
- **Integration role:** Covers non-AVC video codec in MP4 combined with standard AAC audio.
- **Risks/study notes:** VP8-in-MP4 interop can differ across implementations; fixture helps catch demux negotiation regressions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/files/vp9_only.mp4`
- **Purpose:** MP4 fixture containing VP9 video only.
- **Key symbols/config:** `vp09` sample entry with `vpcC` config box; single video track; sample table indicates 15-frame short clip.
- **Dependencies:** MP4 demux + VP9-in-MP4 parser/decoder support.
- **Integration role:** Isolated validation of VP9 elementary handling in MP4 without audio-track complexity.
- **Risks/study notes:** VP9 profile/bit-depth signaling in `vpcC` is critical; mismatches can break downstream caps negotiation.

