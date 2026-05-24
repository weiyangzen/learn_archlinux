## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/matroska/matroska-demux.c` (chunk 1/2)

### Purpose
Implements the `matroskademux` GStreamer element: parses EBML/Matroska/WebM container structure, creates per-track source pads, maps track metadata to caps/tags/events, handles seeking (indexed and fallback scanning), and pushes demuxed buffers downstream.

### Important symbols and configuration
- `GstMatroskaDemux` type registration and lifecycle:
  - `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`
  - `gst_matroska_demux_init`, `gst_matroska_demux_reset`, `gst_matroska_demux_finalize`
- Pad templates:
  - Sink: `audio/x-matroska`, `video/x-matroska`, `audio/webm`, `video/webm`
  - Dynamic src pads: `audio_%u`, `video_%u`, `subtitle_%u`
- Properties:
  - `max-gap-time` (default `2s`)
  - `max-backtrack-distance` (default `30s`)
  - `min-index-interval` (default `500ms`, dynamic index density control)
- State/flow machinery:
  - Parser states (`START/SEGMENT/HEADER/DATA/SEEK/SCANNING`)
  - `gst_matroska_demux_parse_id()` central element dispatcher
  - `gst_matroska_demux_loop()` (pull mode) and `gst_matroska_demux_chain()` (push mode)
  - `GstFlowCombiner` for multi-pad flow aggregation
- Seeking/indexing:
  - Index seek via cues; fallback bisection/cluster scanning in pull mode
  - Dynamic index growth and seek-range tracking:
    - `gst_matroska_demux_update_stream_seek_ranges`
    - `gst_matroska_demux_find_seek_range`
  - Reverse playback helpers:
    - `gst_matroska_demux_seek_to_previous_keyframe`
    - cluster backtracking/keyframe probing
- Track parsing and caps/tag setup:
  - `gst_matroska_demux_parse_stream`, `gst_matroska_demux_add_stream`
  - Video parsing includes HDR/colorimetry/mastering metadata, stereo/projection, interlace/field order
  - Stream encryption metadata can rewrite caps to `application/x-webm-enc`

### Dependencies
- GStreamer core/base/pad/task/query/event APIs
- Matroska common reader/helpers (`gst_matroska_read_common_*`)
- EBML reader (`gst_ebml_*`)
- RIFF helpers for VFW/FourCC compatibility (`gst/riff/*`)
- Video/audio/tag/pbutils helpers (caps construction, codec descriptions, HDR metadata)
- GLib structures (`GArray`, `GList`, `GQueue`, `GHashTable`)

### Integration role
Acts as the container-to-element boundary for Matroska/WebM in `gst-plugins-good`: upstream provides bytes/segments/seeks, demux converts container constructs into per-stream caps/tags/events/buffers that decoders consume.

### Risks and edge cases visible in this chunk
- Multiple TODOs in file header: CRC32 verification, chained segments, incomplete/no-cues seeking.
- Heavy resilience logic indicates malformed-file risk surface: invalid lacing, oversized blocks, parse resync, partial indexes.
- Streaming mode has stricter failure behavior than pull mode (cannot always skip/scan/recover).
- Dynamic index/range splitting/merging and reverse-playback backtracking are complex and likely bug-prone.
- Some features explicitly partial/unsupported (`FIXME` paths): projection/private modes, frame-by-frame stereo handling, some subelements.
- Large block guard `MAX_BLOCK_SIZE` may reject unusual/corrupt but technically large content.

### Study notes
- Read this file around these anchors first:
  - `gst_matroska_demux_parse_id` (state machine hub)
  - `gst_matroska_demux_parse_blockgroup_or_simpleblock` (payload/lacing/timestamps)
  - `gst_matroska_demux_handle_seek_event` + `gst_matroska_demux_search_pos` (seek behavior)
  - `gst_matroska_demux_video_caps` (codec/caps mapping)
- This chunk ends mid-`gst_matroska_demux_audio_caps`; audio codec mapping/postprocessing details continue in chunk 2.
