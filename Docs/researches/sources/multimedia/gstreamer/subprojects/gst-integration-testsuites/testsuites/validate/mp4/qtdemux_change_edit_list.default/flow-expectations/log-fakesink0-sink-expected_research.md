# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_change_edit_list.default/flow-expectations/log-fakesink0-sink-expected

Source group: `group-024175-b66ea47d95a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_change_edit_list.default/flow-expectations/log-fakesink0-sink-expected`

**Purpose**
- Golden expected sink-event trace for a `gst-validate` MP4/qtdemux scenario where a new `moov` (with different edit list) is injected mid-flow.
- Used to assert exact downstream behavior (`fakesink0:sink`) across stream-start, caps/segment/tag updates.

**Important symbols / configuration captured**
- Event sequence includes `stream-start`, `caps`, `segment`, and `tag` events.
- Initial caps: H.264 AVC, `426x240`, profile `main`, level `2.1`, later enriched with `framerate=24000/1001`.
- Checkpoint marker: `A moov with a different edit list is now pushed`.
- Post-checkpoint caps switch to H.264 AVC `640x360`, level `3`, then later framerate-added caps.
- Segment shift after edit-list change: `start=0:00:00.041711111` and `position=0:00:00.041711111`.
- Tags include stream codec and global metadata (`datetime=2012-08-27T01:00:50Z`, `container-format="ISO fMP4"`).

**Dependencies**
- GStreamer event model (`GstEventStreamStart`, caps/segment/tag semantics).
- `qtdemux` behavior for edit-list handling and caps renegotiation.
- Validate harness diffing actual sink logs against this expected text.

**Integration role**
- Regression oracle for dynamic MP4 metadata/edit-list transitions.
- Confirms that a `moov` update triggers renegotiation and timeline adjustment rather than silent continuity.

**Risks / fragility**
- Exact ordering and duplication of tag events is strict; minor implementation reorder may fail test.
- Hardcoded codec_data, datetime, and caps details can break with harmless encoder/muxer changes.
- Time precision (`0.041711111`) is sensitive to rounding/clock representation differences.

**Study notes**
- Focus on why edit-list replacement causes both segment restart semantics and caps changes.
- Compare pre/post-checkpoint SPS/PPS (`codec_data`) and resolution to understand demux renegotiation triggers.
- Verify whether duplicate stream tags are expected by design or legacy behavior preserved for compatibility.

