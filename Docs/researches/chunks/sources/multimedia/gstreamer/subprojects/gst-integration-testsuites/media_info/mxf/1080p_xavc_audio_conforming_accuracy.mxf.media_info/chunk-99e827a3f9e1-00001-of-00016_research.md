### CHUNK: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/1080p_xavc_audio_conforming_accuracy.mxf.media_info` (partial)

**Purpose**
- XML media-info fixture describing expected demux/timestamp/checksum behavior for MXF asset `1080p_xavc_audio_conforming_accuracy.mxf`.
- Used as a reference oracle for integration/conformance testing, especially audio timing accuracy.

**Important symbols / configuration**
- Root `<file>`:
  - `duration="50250200000"` (~50.2502s), `frame-detection="1"`, `seekable="true"`.
  - `uri` points to `../../media/defaults/mxf/1080p_xavc_audio_conforming_accuracy.mxf`.
- `<streams caps="application/mxf">` with one shown audio stream:
  - `type="audio"`, `id="/006"`.
  - caps: `audio/x-raw`, `format=S24LE`, `layout=interleaved`, `rate=48000`, `channels=1`.
- Segment metadata:
  - `rate/applied-rate=1.0`, `format=3`, `start=0`, `stop=18446744073709551615` (sentinel “unknown/unbounded”).
- Per-frame entries:
  - Monotonic `id`, `pts`, `running-time`.
  - Duration alternates `16683333` / `16683334` ns (59.94 Hz cadence representation).
  - `checksum` is 32-hex digest per frame payload.
  - `dts` and offsets are sentinel `18446744073709551615`.
  - All frames marked `is-keyframe="true"` in this stream view.

**Dependencies**
- Depends on MXF demux/parsing behavior in GStreamer test stack.
- Depends on deterministic raw audio extraction and checksum computation logic used by the media-info generator/validator.
- Coupled to exact caps negotiation (`S24LE`, mono, 48kHz).

**Integration role**
- Acts as a golden baseline file for regression testing:
  - timestamp continuity/jitter,
  - frame slicing cadence,
  - decoded audio content integrity via checksums.
- Likely compared byte-for-byte/field-for-field against generated run output in integration tests.

**Risks**
- Very brittle fixture: tiny parser/timestamp rounding changes can cause massive diffs.
- Sentinel max-uint fields (`dts`, `offset`) can be misinterpreted by tooling.
- Long checksum sequences are hard to review manually.
- This chunk is truncated mid-frame list (ends at `id="1077"` line), so full stream coverage is not visible here.

**Study notes**
- The 16.683333/16.683334 ms alternation strongly indicates NTSC-derived 60000/1001 timing.
- Total file duration suggests ~3k frame entries overall; this chunk covers only the early portion.
- Useful quick checks when debugging:
  - verify `pts` monotonicity and exact increment pattern,
  - confirm caps remain stable (`S24LE`, 48k, mono),
  - spot first checksum mismatch index to localize decode/timestamp regressions.
