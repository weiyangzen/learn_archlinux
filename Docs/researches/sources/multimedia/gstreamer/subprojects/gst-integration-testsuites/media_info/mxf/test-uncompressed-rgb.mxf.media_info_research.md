# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/test-uncompressed-rgb.mxf.media_info

Source group: `group-024128-4ebd9b707378`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/op1a-mpeg2-wave_hd.mxf.media_info`

- **Purpose:** Golden `media_info` snapshot for an OP1a MXF containing both MPEG-2 HD video and PCM WAV audio, used to validate demux/parsing/timestamp behavior.
- **Important symbols/config:** `duration=2560000000` (2.56s), video stream `id=/002` (`video/mpeg`, 1920x1080, 25/1, interlaced TFF, profile `4:2:2`, level `high`, bitrate `48936000`), audio stream `id=/003` (`audio/x-raw` S16LE, 48kHz, 2ch, bitrate `1536000`).
- **Timing/frame traits:** 64 video frames and 64 audio frames at 40ms each. Video has PTS/DTS reordering (B-frame style), with periodic keyframes; audio is linear with keyframe=true on each frame entry.
- **Metadata structure:** Very large escaped `mxf-structure` tag (OpenCube/MXFTk, 2007-07-02), including preface, source/material packages, descriptors for both MPEG video and wave audio, and operational pattern UL `...01.09.00`.
- **Dependencies:** GStreamer MXF demux/tag extraction, MPEG-2 parsing, raw audio caps mapping.
- **Integration role:** Regression anchor for multi-essence OP1a, AV sync offsets, descriptor extraction, and timestamp reordering correctness.
- **Risks:** Huge duplicated tag blobs (stream + file level) are brittle; many offsets are `18446744073709551615` (unknown/sentinel); checksum-based assertions can fail on benign decoder/parsing changes.
- **Study notes:** Compare with PAL sample to isolate GOP/reordering effects; pay attention to segment starts (`video start=80000000`) and descriptor-vs-caps dimensional differences in interlaced content.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/op1a-pal-mpeg2.mxf.media_info`

- **Purpose:** Golden snapshot for a simpler OP1a PAL MPEG-2 file (video-only), likely for deterministic intra-frame/CBR-style parsing checks.
- **Important symbols/config:** `duration=1720000000` (1.72s), single stream `id=/002` with `video/mpeg`, 25/1 interlaced TFF, 720x608, PAR `152/135`, profile `4:2:2`, level `main`, bitrate `30000000`, `low-delay=true`.
- **Timing/frame traits:** 43 frames at 40ms each; all frames marked keyframes; PTS and DTS are monotonic/equal; offsets increase by fixed `150000` bytes/frame.
- **Metadata structure:** OpenCube/MXFTk 2007 metadata, MPEG video descriptor, operational pattern UL `...01.01.00`, single essence container UL.
- **Dependencies:** MXF demux + MPEG-2 parser + tag extraction path for MXF descriptors.
- **Integration role:** Baseline for single-stream OP1a behavior without B-frame timestamp reordering; useful for stable keyframe/offset assertions.
- **Risks:** Descriptor dimensions (`stored/sampled height=304`) vs caps height (`608`) can confuse tests if assumptions are naïve; all-keyframe sample may not exercise GOP edge cases.
- **Study notes:** Good control sample versus `op1a-mpeg2-wave_hd` to separate multi-stream and reordering complexity from core MXF parsing.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/test-uncompressed-rgb.mxf.media_info`

- **Purpose:** Golden snapshot for uncompressed RGB MXF essence, validating non-MPEG video mapping and legacy GStreamer-written MXF metadata handling.
- **Important symbols/config:** `duration=1000000000` (1.0s), single stream `id=/002` with `video/x-raw, format=RGB, 320x240, framerate=10/1`.
- **Timing/frame traits:** 10 frames at 100ms each, all keyframes, linear PTS/DTS; frame offsets are sentinel `18446744073709551615` (no concrete indexed offsets).
- **Metadata structure:** Producer is GStreamer `0.10.22.1.2` (2009); includes material+source packages, timecode track at base 10, `rgba-picture-essence-descriptor`, operational pattern UL `...01.90.00`.
- **Dependencies:** MXF demux/tag reader and raw video caps negotiation for uncompressed RGB essence.
- **Integration role:** Regression target for uncompressed essence descriptor parsing and compatibility with older MXF writer metadata.
- **Risks:** Descriptor pixel-layout string (`R010G010B010`) may not trivially match displayed caps semantics; legacy metadata conventions may differ from newer writers; unknown offsets limit seek/index verification coverage.
- **Study notes:** Useful for isolating descriptor-to-caps mapping logic and timecode handling at non-25fps rates.

