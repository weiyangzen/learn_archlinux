# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/op2b-mpeg2-wave_hd.mxf.media_info

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/op2b-mpeg2-wave_hd.mxf.media_info`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/op2b-mpeg2-wave_hd.mxf.media_info/chunk-5c2183e847bb-00001-of-00002_research.md` |
| 2 | 262144-282127 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/op2b-mpeg2-wave_hd.mxf.media_info/chunk-5c2183e847bb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5c2183e847bb-00001-of-00002`

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/op2b-mpeg2-wave_hd.mxf.media_info` (chunk `chunk-5c2183e847bb-00001-of-00002`)

- **Purpose**: Golden `media_info` fixture for a GStreamer MXF integration test asset (`op2b-mpeg2-wave_hd.mxf`), encoding expected stream metadata, per-frame timing, and frame checksums for regression validation.
- **Important symbols/configuration**:
  - Root `<file>`: `duration="4080000000"` (4.08s), `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`.
  - Two streams under `caps="application/mxf"`:
    - Audio `/003`: `audio/x-raw`, `S16LE`, interleaved, `48000 Hz`, `2 ch` stereo (`channel-mask=0x3`), frame duration `40,000,000 ns` (25 fps cadence), checksums per frame.
    - Video `/002`: `video/mpeg` (MPEG-2), `1920x1080`, interlaced TFF, `framerate=25/1`, profile `4:2:2`, level `high`, bitrate `48936000`, per-frame offsets/PTS/DTS/checksums.
  - Uses `18446744073709551615` repeatedly as sentinel “unknown/unset” values (e.g., offsets/DTS/stop).
  - Large escaped `mxf-structure` tag embeds MXF preface/package graph, OP UL, and essence container ULs.
- **Dependencies**:
  - References media file URI: `file:///../../media/defaults/mxf/op2b-mpeg2-wave_hd.mxf`.
  - Depends on GStreamer media-info/validation tooling that parses this XML and compares metadata/timing/checksums.
- **Integration role**:
  - Verifies MXF demux + decode behavior for mixed essence (MPEG-2 video + PCM/WAVE audio).
  - Captures timestamp reordering behavior (video PTS/DTS differ, consistent with B-frame decode/presentation order handling).
  - Validates embedded MXF structural metadata (packages, tracks, descriptors, SIDs/body SIDs, OP pattern).
- **Risks / fragility**:
  - Extremely large escaped `mxf-structure` blob is hard to diff/review; small parser output changes can cause noisy regressions.
  - Sentinel max-uint values can break consumers that assume signed/finite timestamps.
  - Chunk is partial (`01/02`) and truncates mid-structure; full interpretation needs chunk 2.
- **Study notes**:
  - 4.08s at 25 fps implies 102 frame intervals, matching frame IDs `0..101`.
  - Material package shows stitched durations (`48 + 54 = 102`) for both picture and sound tracks.
  - Video keyframes appear at regular GOP boundaries (e.g., `0, 12, 24, ...`), useful for seek/index behavior checks.

### Chunk 2: `chunk-5c2183e847bb-00002-of-00002`

### CHUNK Notes: [op2b-mpeg2-wave_hd.mxf.media_info](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/op2b-mpeg2-wave_hd.mxf.media_info)

- **Purpose (from this partial view):**  
  Captures deeply nested MXF structural metadata (serialized/escaped XML-like content) for an OP-2b-style sample, including timeline tracks, source clips, timecode, essence container bindings, and codec/container ULs. This chunk looks like the tail of the metadata dump.

- **Important symbols/configuration observed:**
  - `operational-pattern=(string)06.0e.2b.34...02.01.10` (OP UL; filename indicates OP2b context).
  - `video-codec=(string)"MPEG-2 Video"`.
  - `timeline-track` entries include:
    - Audio-oriented track (`track-name=Sound`, `track-id=3`, `edit-rate=25/1`), with `sequence` duration `102` composed of `source-clip` durations `48` and `54`.
    - Timecode track (`track-id=1`) with `timecode-component`: `start-timecode=0`, `rounded-timecode-base=25`, `drop-frame=false`, duration `102`.
  - `data-definition` ULs distinguish essence types (video/audio/timecode), represented as SMPTE UL strings.
  - `essence-container-data` has 4 bindings with `(index-sid, body-sid)`:
    - `(512,1)`, `(513,2)`, `(514,3)`, `(515,4)`, each linked to a specific package UMID.

- **Dependencies and coupling:**
  - Depends on MXF semantics: UMIDs, UL dictionaries, tracks/sequences/source-clips, and SID routing.
  - Coupled to tooling that emits/consumes escaped structured metadata (likely MediaInfo dump consumed by GStreamer integration tests).

- **Integration role in repo/tests:**
  - Serves as a golden metadata fixture for `gst-integration-testsuites` MXF/media-info validation.
  - Helps verify parsing of:
    - OP pattern identification,
    - multi-track/multi-container mapping,
    - 25fps timeline + timecode behavior,
    - MPEG-2 video + WAV/audio container declarations.

- **Risks / edge cases:**
  - Extremely escaped representation (`\\\\`, `&quot;`, `&lt;`) is brittle for string-based assertions.
  - UL/UMID values are opaque; mis-decoding or normalization differences can cause false test failures.
  - Split durations (`48 + 54 = 102`) imply segment stitching logic; regressions may show as off-by-one/timebase mismatches.
  - Multiple `body-sid/index-sid` pairs increase risk of incorrect stream-to-track association.

- **Study notes:**
  - Normalize/unescape before semantic comparison in tests where possible.
  - Track this chunk’s core invariants: `edit-rate=25/1`, `timecode base=25 non-drop`, total duration `102`, 4 essence-container-data entries, and MPEG-2 video declaration.
  - When debugging failures, first map `linked-package` UMIDs to corresponding `source-clip` and `body-sid/index-sid` pairs.
