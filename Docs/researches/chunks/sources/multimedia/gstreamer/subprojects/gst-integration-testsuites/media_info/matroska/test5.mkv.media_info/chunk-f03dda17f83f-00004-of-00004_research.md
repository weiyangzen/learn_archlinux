## CHUNK: `test5.mkv.media_info` (final portion)

### Purpose
This chunk is a **golden media-info snapshot** for a Matroska integration test case. It records expected per-stream timing, caps, tags, and frame checksums so GStreamer test pipelines can detect demux/parse/decode regressions.

### Important symbols/configuration observed
- Repeated `<stream>` blocks for subtitle and audio tracks, each with:
  - `<segments><segment ... duration="46665000000"/></segments>`
  - Many `<frame ... pts=... running-time=... checksum=.../>` entries
  - `<tags>` with `container-specific-track-id` and `language-code`
- Subtitle streams use:
  - `caps="text/x-raw, format=(string)pango-markup"`
  - Languages seen here: `hu`, `de`, `fr`, `es`, `it`, `ja`, `und`
- Commentary audio stream (`track-id 10`) uses:
  - `caps="audio/mpeg, mpegversion=4, ... base-profile=lc, channels=1, rate=22050"`
  - `audio-codec="MPEG-4 AAC audio"`, `title="Commentary"`, `language-code="en"`
  - Frame duration is consistently `46439909` ns (AAC-LC 1024-sample cadence at 22.05 kHz)
- Sentinel values appear heavily:
  - `18446744073709551615` for unknown/unset `dts`, offsets, stop (typical “none” sentinel in GStreamer dumps)

### Dependencies
- Depends on GStreamer media-info serialization format and stable checksum generation.
- Encodes expectations tied to Matroska demuxing, subtitle parsing (`pango-markup`), and AAC elementary stream interpretation.

### Integration role
- Acts as a **reference oracle** in `gst-integration-testsuites` for this media asset.
- Validates:
  - Track discovery and metadata propagation (language/title/track-id)
  - Timestamp progression and segment duration
  - Payload integrity via per-frame checksums

### Risks / fragility
- Highly brittle to benign pipeline changes (decoder/parser behavior, checksum algorithm changes, timestamp rounding).
- Large use of max-uint sentinels can cause parser bugs if treated as real timestamps/offsets.
- Some subtitle frames in `track-id 7 (und)` repeat identical checksums across later cues; could be valid repeated text but can hide subtle subtitle-content regressions if not cross-checked semantically.
- Global tags include mixed multi-title payload and “Validation File 8” wording despite file path naming (`test5`), which may confuse maintainers.

### Study notes
- Confirm whether this is intentionally the tail of a larger golden file and whether prior chunks define video/primary audio behavior.
- If failures occur, first compare:
  1. Track caps/tag diffs
  2. Segment duration/PTS drift
  3. Frame checksum drift for commentary audio and multilingual subtitle tracks
- Pay special attention to handling of `GST_CLOCK_TIME_NONE`-style sentinel values in test parsers.
