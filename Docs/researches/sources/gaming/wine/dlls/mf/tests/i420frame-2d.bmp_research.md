# Research: sources/gaming/wine/dlls/mf/tests/i420frame-2d.bmp

Source group: `group-019002-73baac520ed5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mf/tests/audiodata.bin`
- **Purpose:** Binary audio fixture for MF test coverage; appears to be a deterministic waveform sample block reused many times.
- **Important symbols/config:** No container header; data pattern looks like little-endian floating-point PCM-like values with mirrored positive/negative cycles and many duplicated adjacent samples (suggesting duplicated channels).
- **Dependencies:** Consumed by test code as raw bytes; correctness depends on expected sample interpretation (format/channels/rate are not self-describing in-file).
- **Integration role:** Provides stable input/reference data for audio-path behavior checks (decode/transform/timing/buffer handling).
- **Risks:** Ambiguous format metadata; accidental re-encoding or byte changes will silently invalidate expected outputs.
- **Study notes:** Decode with multiple raw-audio assumptions (`f32le`, mono/stereo, common rates) to confirm exact intended layout before modifying tests.

### `sources/gaming/wine/dlls/mf/tests/h264data-1.bin`
- **Purpose:** Annex-B H.264 elementary-stream fixture for MF decoder tests.
- **Important symbols/config:** Contains NAL start codes (`00 00 00 01`), AUD/SPS/PPS/SEI/slice NALs, and embedded x264 encoder string (`core 164 r3095`, CBR, `bitrate=2048`, `keyint=299`, `keyint_min=29`, `bframes=3`, etc.).
- **Dependencies:** Requires H.264 bitstream parser/decoder behavior compatible with this SPS/PPS/profile/level and x264 bitstream decisions.
- **Integration role:** Baseline decode sample used to validate frame output and stream-handling logic against a known stream.
- **Risks:** Encoder-version fingerprints in SEI can cause brittle byte-exact assumptions; GOP/timing assumptions tied to this stream’s cadence.
- **Study notes:** Parse NAL boundaries first, then map expected frame count/order from AUD+slice sequence.

### `sources/gaming/wine/dlls/mf/tests/h264data-2.bin`
- **Purpose:** Second H.264 fixture variant for decoder-path comparison/edge coverage.
- **Important symbols/config:** Same overall structure as `h264data-1.bin`, but different x264 option set in SEI (notably `keyint=599`, `keyint_min=59`) and distinct SPS payload bytes.
- **Dependencies:** Same MF H.264 decode stack, but exercises different GOP/keyframe spacing characteristics.
- **Integration role:** Broadens test matrix beyond one encode profile by changing cadence/stream characteristics while keeping format family identical.
- **Risks:** Small SPS/GOP deltas can alter expected timestamp/frame-change behavior; easy to mis-assume parity with `h264data-1.bin`.
- **Study notes:** Compare SPS/PPS and SEI options side-by-side with `h264data-1.bin` before drawing behavioral expectations.

### `sources/gaming/wine/dlls/mf/tests/h264data.bin`
- **Purpose:** Primary/extended H.264 fixture for MF decoder tests, larger and more repetitive than the `-1/-2` variants.
- **Important symbols/config:** Annex-B stream with repeated AUD+slice groups; SEI includes x264 fingerprint (`core 164 r3108`, 2023 build) and CBR options (`bitrate=2048`, `keyint=299`).
- **Dependencies:** MF decoder/parser plus test logic that iterates through many NAL units and expects specific output sequencing/stream-change behavior.
- **Integration role:** Stresses sustained decode flow and repeated sample processing rather than only short startup decode.
- **Risks:** Large binary fixture is hard to regenerate reproducibly; byte-level drift (encoder rev/options) can break deterministic expectations.
- **Study notes:** Treat as canonical long-run stream; use NAL indexing and frame-count checkpoints when debugging failures.

### `sources/gaming/wine/dlls/mf/tests/h264encdata.bin`
- **Purpose:** Encoder-output fixture for MF H.264 encoder tests.
- **Important symbols/config:** Contains Annex-B NALs plus clear encoder metadata strings: `Microsoft H.264 Encoder V1.5.3` and parameter block (`h:96 w:96 fps:29.970 ... cabac:0 ... aud:1 ...`).
- **Dependencies:** Tied to Microsoft H.264 encoder output characteristics and option set used by the test pipeline.
- **Integration role:** Reference output for validating encoder sample production and emitted stream metadata/structure.
- **Risks:** Highly implementation-specific; encoder-version or default-option changes can invalidate fixture comparisons.
- **Study notes:** Keep focus on structural invariants (NAL ordering/types, presence of expected metadata) before strict byte matching.

### `sources/gaming/wine/dlls/mf/tests/i420frame-2d.bmp`
- **Purpose:** Bitmap fixture for video-frame/color-path tests (name suggests I420-related 2D frame content).
- **Important symbols/config:** Standard BMP signature (`BM`), DIB header size `0x28`, dimensions appear `96x96`, `32` bits per pixel in header.
- **Dependencies:** BMP loader plus downstream conversion/render logic that consumes this test frame.
- **Integration role:** Stable visual/frame-pattern source for verifying transform correctness (color conversion/layout handling).
- **Risks:** Binary dump includes long repeated regions; any tool that rewrites BMP headers/padding can change expected bytes.
- **Study notes:** Validate header fields and row stride/padding assumptions first; if used for pixel assertions, document expected channel ordering explicitly.

