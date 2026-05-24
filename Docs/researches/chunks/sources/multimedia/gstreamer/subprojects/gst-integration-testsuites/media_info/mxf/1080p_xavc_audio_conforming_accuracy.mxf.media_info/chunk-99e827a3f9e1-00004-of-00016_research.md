### CHUNK: `1080p_xavc_audio_conforming_accuracy.mxf.media_info` (chunk-99e827a3f9e1-00004-of-00016)

**Purpose (from this chunk only)**
This portion captures MXF structural metadata plus a long per-frame audio stream dump used as a deterministic reference (timestamps + checksums), likely for integration/regression validation of MXF demux/parse accuracy.

**Important symbols / configuration observed**
- MXF timeline/edit model:
  - `edit-rate=(fraction)60000/1001` (59.94 timebase)
  - `duration=(gint64)3012` in sequence/source-clip blocks
- Video descriptor (inside `multiple-descriptor`):
  - `stored-width=1920`, `stored-height=1088`, `sampled/display-height=1080`
  - `aspect-ratio=16/9`
  - `component-depth=10`, `horizontal-subsampling=2`, `vertical-subsampling=1` (4:2:2-style)
  - `black-ref-level=64`, `white-ref-level=940`, `color-range=897`
- Audio descriptors (multiple `aes3-audio-essence-descriptor` entries):
  - `sample-rate=48000/1`, `audio-sampling-rate=48000/1`
  - `channel-count=1`, `quantization-bits=24`, `block-align=3`, `avg-bps=144000`
  - `locked=true`, fixed channel-status buffers
- Container/operation IDs present:
  - `operational-pattern=06.0e.2b.34...01.09.00`
  - multiple `essence-container` ULs
- Audio stream section:
  - `<stream type="audio" caps="audio/x-raw, format=S24LE, ... rate=48000, channels=1" id="/005">`
  - Frame list with mostly alternating durations `16683333` / `16683334` ns
  - `pts` and `running-time` increase monotonically
  - `dts`, `offset`, `offset-end` are sentinel `18446744073709551615`
  - per-frame `checksum` used as content fingerprint

**Dependencies / integration role**
- Depends on GStreamer MXF parsing and media-info serialization conventions (caps/tags/frames).
- Acts as a golden reference artifact for integration tests that verify:
  - MXF metadata interpretation,
  - stream caps derivation,
  - timestamp cadence at 60000/1001,
  - decoded/extracted audio payload stability via checksums.

**Risks / edge cases**
- Heavily escaped tag text (`\\\\`, `&quot;`) suggests serializer/encoding complexity; tooling can mis-parse if unescape handling is inconsistent.
- Sentinel `UINT64_MAX` values for DTS/offsets can break naive numeric logic.
- Partial chunk ends mid-frame list; do not infer final counts or terminal timing from this slice alone.
- Repeated checksum runs in places may represent valid repeated samples (e.g., silence/steady tone) and should not be auto-flagged as duplication bugs without full-context comparison.

**Study notes**
- Treat this as a reference dataset, not hand-authored config.
- For debugging conformance, prioritize:
  1. cadence check (`16683333/16683334` alternation),
  2. monotonic `pts/running-time`,
  3. checksum sequence matching expected baseline,
  4. correct mapping of MXF descriptors (video + multiple mono AES3 tracks).
