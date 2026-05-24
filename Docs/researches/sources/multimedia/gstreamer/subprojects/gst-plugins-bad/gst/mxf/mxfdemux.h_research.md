# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfdemux.h

Source group: `group-024477-995e568b68bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfdemux.c`

**Purpose**
- Implements the `mxfdemux` GStreamer element: parses MXF KLV streams, resolves MXF structural/descriptive metadata, creates dynamic `track_%u` src pads, and outputs per-track essence buffers with timestamps/tags.
- Supports both push mode (`chain` + `GstAdapter`) and pull/random-access mode (`pull_range` + task loop), including seeking and reverse playback chunking.

**Important symbols / configuration**
- Element/type wiring: `G_DEFINE_TYPE (GstMXFDemux, ...)`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`.
- Pad templates: sink `application/mxf`; dynamic src `track_%u` with `ANY` caps.
- Core state machine: `GST_MXF_DEMUX_STATE_UNKNOWN`, `KLV`, `ESSENCE`.
- Public properties:
- `package`: choose material/source package by UMID string.
- `max-drift`: inter-track sync tolerance (`DEFAULT_MAX_DRIFT = 100ms`).
- `structure`: resolved MXF preface/structure as `GstStructure`.
- Main parsing/dispatch path:
- `gst_mxf_demux_peek_klv_packet` / `fill_klv` / `consume_klv`
- `gst_mxf_demux_handle_klv_packet` dispatches partition/primer/metadata/index/essence/RIP/fill.
- Metadata + track resolution:
- `gst_mxf_demux_resolve_references`, `gst_mxf_demux_update_essence_tracks`, `gst_mxf_demux_update_tracks`.
- Index/offset mapping:
- `find_edit_entry`, `find_entry_for_offset`, `collect_index_table_segments`.
- Seek/reverse logic:
- `gst_mxf_demux_seek_pull`, `gst_mxf_demux_seek_push`, `gst_mxf_demux_seek_to_previous_keyframe`.

**Dependencies**
- GStreamer core/base/video APIs (`GstPad`, `GstSegment`, `GstAdapter`, `GstFlowCombiner`, `GstVideoTimeCode`).
- Local MXF layers: `gstmxfelements.h`, `mxfdemux.h`, `mxfessence.h`.
- MXF parse/metadata/index helpers (`mxf_partition_pack_parse`, `mxf_metadata_new`, `mxf_index_table_segment_parse`, etc.).

**Integration role**
- Central MXF demux implementation in `gst-plugins-bad`: translates container-level MXF structure into stream-level GStreamer buffers/events/queries.
- Bridges MXF index/partition semantics into GStreamer scheduling, synchronization, EOS, segment seeks, and per-pad timestamps.

**Risks / caveats**
- File-level TODOs indicate known gaps: timecode/drop-frame handling, system items, Avid quirks, interlace/frame-layout, channel layout mapping, non-standard MXF variants.
- Non-frame-wrapped essence requires index and pull mode; push mode explicitly errors for that case.
- Many fallback/heuristic paths (missing index tables, inferred offsets, temporal-order quirks) can be fragile on malformed or unusual MXF.
- Concurrency complexity: metadata lock + task/seek/flush transitions can be sensitive to ordering.
- Code path in `gst_mxf_demux_choose_package()` updates/removes pads only under an equality check that looks counterintuitive; worth validating intended condition.

**Study notes**
- Read in this order for comprehension: `*_reset*` lifecycle -> KLV parse helpers -> metadata resolve/update -> essence handling -> seek paths.
- Focus on `GstMXFDemuxIndex` + `GstMXFDemuxIndexTable` flow to understand DTS/PTS/reordering behavior.
- High-value tests: interleaved vs single-track partitions, sparse index tables, reverse playback with reordered video, package switching via `package` property.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfdemux.h`

**Purpose**
- Defines all core demux data structures and element/pad types used by `mxfdemux.c`.

**Important symbols / configuration**
- GObject/GStreamer type macros for `GstMXFDemux` and custom `GstMXFDemuxPad`.
- `GstMXFKLV`: key/offset/length/data plus `consumed` for partial reads (critical for clip/custom wrapping).
- `GstMXFDemuxState`: `UNKNOWN`, `KLV`, `ESSENCE`.
- `GstMXFDemuxPartition`: partition/primer info, parsed flag, essence container offset, single-track shortcut, clip KLV cache.
- `GstMXFDemuxEssenceTrack`: body/index SID, track identity, delta-id state (`UNKNOWN`, `IGNORE`), positional/index cache, handler/caps/tags, reorder flags, wrapping mode, batching (`min_edit_units`).
- `GstMXFDemuxIndex` and `GstMXFDemuxIndexTable`: per-entry timing/offset/keyframe and per-(BodySID,IndexSID) segment/reorder tables.
- `GstMXFDemuxPad`: per-output-track runtime state (component mapping, current positions, EOS/discont, reverse queue).
- `GstMXFDemux`: global demux runtime (pads, mode/state, segment, partition/index metadata, package selection, locks, quirks).

**Dependencies**
- `gst/gst.h`, `gstadapter.h`, `gstflowcombiner.h`, `gst/video/video.h`.
- `mxfessence.h` for MXF metadata/types and essence handlers.

**Integration role**
- Serves as the contract between parsing, metadata resolution, indexing, and playback control logic in `mxfdemux.c`.
- Encodes assumptions needed for seek/sync/reverse behavior and for mapping MXF timing to GStreamer timing.

**Risks / caveats**
- Several fields are tightly coupled (pad/component/etrack positions, partition offsets, delta-id); misuse can desync timestamps or offsets.
- Mixed signed/unsigned semantics (`-1` sentinels in logical positions) require careful handling in implementation.
- Reverse-playback queue semantics rely on correct ownership/type discipline (`GstBuffer` vs `GstEvent`).

**Study notes**
- Keep this header open while reading implementation; most algorithm complexity is state carried in these structs.
- Track three coordinate spaces explicitly: absolute file offsets, stream/body offsets, and edit-unit timeline positions.

