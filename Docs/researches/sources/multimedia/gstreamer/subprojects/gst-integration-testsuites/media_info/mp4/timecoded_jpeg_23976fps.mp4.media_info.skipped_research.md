# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_jpeg_23976fps.mp4.media_info.skipped

Source group: `group-024125-ec8eabdc1201`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/rawaudioS32LE_prores.mov.media_info`

- **Purpose:** Full media-info baseline for a MOV/QuickTime asset containing ProRes video plus raw 32-bit PCM audio; includes per-frame timing/checksum data for deterministic regression checks.
- **Important symbols/configuration:** `frame-detection="1"`; video caps `video/x-prores` (`320x240`, `framerate=91/3`), audio caps `audio/x-raw` (`S32LE`, `44100`, mono); stream IDs `/001` and `/002`; extensive `<frame ... checksum=...>` lists; `offset`/`offset-end` and many audio `dts` fields use `18446744073709551615` (unset sentinel).
- **Dependencies:** QuickTime demux + ProRes/raw-audio caps reporting + frame checksum generation from the GStreamer integration media-info pipeline.
- **Integration role:** High-fidelity golden file for parser/timestamp/checksum stability across both streams, including A/V timeline behavior and tags.
- **Risks:** Metadata inconsistency risk (`audio-codec` says raw PCM but `encoder` tag shows libVorbis string); sentinel DTS/offset values can break strict consumers; minor A/V end-time mismatch (audio stop slightly shorter than file/video duration) can trigger fragile assertions.
- **Study notes:** Video has repeated keyframes with near-constant ~33ms frame duration; audio has mostly ~23.22ms packets plus short tail packets, useful for rounding/segment-end edge-case analysis.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_h264_23976fps.mp4.media_info.skipped`

- **Purpose:** Baseline for H.264-in-MP4 timecoded sample at 23.976 fps without frame-level dump.
- **Important symbols/configuration:** `frame-detection="0"`; caps include `video/x-h264`, `stream-format=avc`, `alignment=au`, `profile=high`, `level=3`, `framerate=24000/1001`, SPS/PPS in `codec_data`; duration `5005006257` ns.
- **Dependencies:** MP4 demux and H.264 caps/parser reporting path.
- **Integration role:** Validates container/codec identification and negotiated caps for NTSC fractional frame rate.
- **Risks:** `.skipped` file has no per-frame timing/checksums, so decode-order and timestamp drift regressions may go undetected.
- **Study notes:** Compare with 29.97 and 30 variants to isolate fractional-framerate handling differences.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_h264_2997fps.mp4.media_info.skipped`

- **Purpose:** H.264 MP4 baseline at 29.97 fps.
- **Important symbols/configuration:** `framerate=30000/1001`, duration `4004004004` ns, bitrate tag `446627`, same H.264 High@L3 style caps and AVC `codec_data`.
- **Dependencies:** Same demux/caps stack as other H.264 timecoded samples.
- **Integration role:** Regression anchor for 29.97 timestamp math in MP4/H.264 metadata extraction.
- **Risks:** No frame-level verification; `codec_data` byte-level sensitivity may cause brittle diffs if parser formatting changes.
- **Study notes:** Duration exactly matches 29.97 timing pattern for a nominal ~4s clip.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_h264_30fps.mp4.media_info.skipped`

- **Purpose:** H.264 MP4 baseline at exact 30 fps.
- **Important symbols/configuration:** `framerate=30/1`, duration `4000000000` ns, bitrate `447130`, similar High profile AVC caps.
- **Dependencies:** MP4 demux + H.264 caps extraction.
- **Integration role:** Control case versus fractional-rate H.264 files to detect integer-vs-fractional timing regressions.
- **Risks:** Missing frame dump limits coverage of PTS continuity and AU ordering.
- **Study notes:** Useful as a clean reference when debugging 24000/1001 or 30000/1001 rounding behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_jpeg_23976fps.mp4.media_info.skipped`

- **Purpose:** MJPEG-in-MP4 metadata baseline at 23.976 fps.
- **Important symbols/configuration:** caps `image/jpeg`, `parsed=true`, `sof-marker=0`, `sampling=YCbCr-4:2:0`, `framerate=24000/1001`; bitrate `2685458`; duration `5005006257` ns.
- **Dependencies:** QuickTime demux and JPEG stream caps mapping.
- **Integration role:** Cross-codec timecode coverage (intra-frame JPEG instead of H.264/VP8) for fractional fps.
- **Risks:** No frame checksums; parser-side changes to JPEG caps fields (`colorspace`, `sampling`) may cause baseline churn.
- **Study notes:** Higher bitrate than H.264/VP8 counterparts is expected and can sanity-check codec path selection.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_jpeg_2997fps.mp4.media_info.skipped`

- **Purpose:** MJPEG MP4 baseline at 29.97 fps.
- **Important symbols/configuration:** `framerate=30000/1001`, bitrate `3362170`, duration `4004004004` ns, same JPEG caps family as sibling files.
- **Dependencies:** MP4 demux + JPEG caps interpretation.
- **Integration role:** Confirms 29.97 handling for JPEG timecoded assets.
- **Risks:** Lack of per-frame data hides frame pacing anomalies.
- **Study notes:** Pair with 30 fps file to verify fractional-rate duration math only.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_jpeg_30fps.mp4.media_info.skipped`

- **Purpose:** MJPEG MP4 baseline at exact 30 fps.
- **Important symbols/configuration:** `framerate=30/1`, duration `4000000000` ns, bitrate `3365536`.
- **Dependencies:** Same JPEG/QuickTime metadata path.
- **Integration role:** Integer-fps reference point for JPEG timecode behavior.
- **Risks:** Frame-level regressions not visible due to skipped frame detection.
- **Study notes:** Nearly same bitrate as 29.97 version, so timing—not compression profile—is the main test variable.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_vp8_23976fps.mp4.media_info.skipped`

- **Purpose:** VP8-in-MP4 baseline at 23.976 fps.
- **Important symbols/configuration:** caps `video/x-vp8`, `640x380`, `framerate=24000/1001`, duration `5005006257` ns, bitrate `175090`.
- **Dependencies:** QuickTime demux with VP8 caps exposure.
- **Integration role:** Ensures non-H.264 codec support in MP4 timecoded metadata paths.
- **Risks:** No frame/timestamp detail beyond top-level caps/tags.
- **Study notes:** Much lower bitrate than JPEG/H.264 variants, useful as a sanity contrast during codec-mix regression triage.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_vp8_2997fps.mp4.media_info.skipped`

- **Purpose:** VP8 MP4 baseline at 29.97 fps.
- **Important symbols/configuration:** `framerate=30000/1001`, duration `4004004004` ns, bitrate `213696`.
- **Dependencies:** Same demux/caps extraction path as VP8 siblings.
- **Integration role:** Fractional-fps VP8 timing baseline.
- **Risks:** Skipped frame detection reduces ability to catch per-frame drift.
- **Study notes:** Use with 30 fps VP8 file to isolate fractional-rate effects.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/timecoded_vp8_30fps.mp4.media_info.skipped`

- **Purpose:** VP8 MP4 baseline at exact 30 fps.
- **Important symbols/configuration:** `framerate=30/1`, duration `4000000000` ns, bitrate `213910`.
- **Dependencies:** MP4 demux + VP8 caps output.
- **Integration role:** Integer-fps VP8 control case in the timecoded matrix.
- **Risks:** No packet/frame-level assertions; only high-level metadata is covered.
- **Study notes:** Together with 23.976/29.97 VP8 files, forms a complete fps-variant triad for timing regression comparisons.

