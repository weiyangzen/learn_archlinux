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
