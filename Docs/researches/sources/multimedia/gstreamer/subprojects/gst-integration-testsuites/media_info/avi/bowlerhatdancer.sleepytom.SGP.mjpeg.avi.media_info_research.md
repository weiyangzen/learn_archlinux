# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/avi/bowlerhatdancer.sleepytom.SGP.mjpeg.avi.media_info

Source group: `group-024115-02671b727eed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/avi/bowlerhatdancer.sleepytom.SGP.mjpeg.avi.media_info`

- **Purpose:** Golden media-info snapshot for an AVI Motion-JPEG sample, used to validate container/stream metadata extraction in integration tests.
- **Important symbols/configuration:** `duration=19400000000` (19.4s), `seekable=true`, `frame-detection=0`, stream caps `image/jpeg` with `parsed=true`, `384x288`, `framerate=25/1`, `interlace-mode=interleaved`, `field-order=top-field-first`, MJPEG `codec_data`, and tags with bitrate `4721297` plus container `AVI`.
- **Dependencies:** Relies on media asset at `../../media/defaults/avi/bowlerhatdancer.sleepytom.SGP.mjpeg.avi` and the AVI/JPEG capability reporting path in GStreamer test tooling.
- **Integration role:** Acts as expected-output fixture for metadata-level regression checks (caps + tags), not frame-by-frame verification.
- **Risks:** Sensitive to caps/tag normalization changes (color space naming, interlace descriptors, bitrate rounding, codec-data formatting). `frame-detection=0` means timing/frame integrity regressions may go unnoticed here.
- **Study notes:** If this fixture fails, diff caps fields first (`framerate`, `interlace`, `codec_data`) and then tag values; failures are often representation changes, not media corruption.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/avi/raw_video.avi.media_info`

- **Purpose:** High-fidelity golden snapshot for uncompressed raw AVI video, including segment and per-frame timing/checksum data for stronger regression detection.
- **Important symbols/configuration:** `duration=3333333333` (3.333333333s), `frame-detection=1`, stream caps `video/x-raw` `format=I420`, `320x240`, `framerate=30/1`; one segment with matching duration; 100 frames (`id=0..99`) with alternating `33333333/33333334` ns durations, monotonic `pts/dts/running-time`, all `is-keyframe=true`, and per-frame `checksum`; tags show bitrate `27648000` and codec `"Uncompressed planar YUV 4:2:0"`.
- **Dependencies:** Requires `../../media/defaults/avi/raw_video.avi` plus stable frame hashing/timestamp generation in the GStreamer media-info test path.
- **Integration role:** Serves as strict oracle for demuxed raw-video timing/content identity (not just caps), catching subtle regressions in frame ordering, timestamps, or payload interpretation.
- **Risks:** Very brittle to benign pipeline changes (checksum implementation, timestamp rounding, parser behavior, frame offset semantics). Large fixture size increases maintenance cost.
- **Study notes:** On failures, classify quickly: caps/tag drift vs segment drift vs frame-level drift. Check first mismatch frame `id`, then verify whether only checksum changed or timing/order changed, since timing/order changes indicate higher-risk regressions.

