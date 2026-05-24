## `gstqtmux.c` (chunk `00001/00002`) — Research Notes

### Purpose
This chunk implements the core of GStreamer’s ISO/QuickTime muxer (`GstQTMux`), covering object/pad class setup, mux mode selection, timestamp/sample bookkeeping, metadata/tag embedding, fragment handling, robust-recording logic, and large parts of audio/video/subtitle/caption caps-to-track mapping.

### Important symbols and configuration
- `GstQTMuxPad` (`G_DEFINE_TYPE`): per-stream state holder (`trak`, timestamps, sample tables, parser hooks, fragment buffers, tags, bitrate stats).
- Mux modes (implicit via `qtmux->mux_mode`):
  - `GST_QT_MUX_MODE_MOOV_AT_END`
  - `GST_QT_MUX_MODE_FRAGMENTED`
  - `GST_QT_MUX_MODE_FAST_START`
  - `GST_QT_MUX_MODE_ROBUST_RECORDING`
  - `GST_QT_MUX_MODE_ROBUST_RECORDING_PREFILL`
- High-impact properties:
  - Timing/interleave: `movie-timescale`, `trak-timescale`, `interleave-time`, `interleave-bytes`
  - Layout/mode: `fragment-duration`, `fragment-mode`, `faststart`, `force-chunks`
  - Robust mode: `reserved-max-duration`, `reserved-moov-update-period`, `reserved-bytes-per-sec`, `reserved-prefill`
  - Drift/gap behavior: `max-raw-audio-drift`, `start-gap-threshold`
  - Timecode/metadata: `force-create-timecode-trak`, tag handling (`udta`, XMP, private tags)
- Notable helpers:
  - File structure writers: `gst_qt_mux_send_ftyp`, `gst_qt_mux_send_mdat_header`, `gst_qt_mux_send_moov`, `gst_qt_mux_send_free_atom`
  - Lifecycle: `gst_qt_mux_start_file`, `gst_qt_mux_stop_file`, `gst_qt_mux_reset`
  - Aggregation path: `gst_qt_mux_aggregate`, `find_best_pad`, `gst_qt_mux_add_buffer`
  - Robust rewrite: `gst_qt_mux_robust_recording_rewrite_moov`
  - Fragment path: `gst_qt_mux_pad_fragment_add_buffer`

### Dependencies
- GStreamer core/base: `GstAggregator`, caps/events/tags, `GstBitReader`, `GstByteReader`, adapters, video timecode/meta utilities.
- ISO MP4 atom layer (internal): `atom_*` constructors/serializers/manipulators (`moov`, `trak`, `moof`, `mfra`, extensions like `avcC`, `hvcC`, `av1C`, `vpcC`, `colr`, etc.).
- GLib/stdio/os APIs for temp files, seek/truncate, locking, memory, list/array operations.

### Integration role
- This is the central “orchestrator” between incoming encoded/raw stream buffers and final ISOBMFF structures.
- It translates negotiated caps + per-buffer timing into track sample tables and atom trees, then emits output atom order based on selected mode.
- It handles downstream constraints (seekable/non-seekable) and adapts output strategy accordingly (buffering, faststart temp file, streamable fragmentation fallback).
- It also merges global/per-pad tags into container and track metadata atoms.

### Risks and edge cases
- Timestamp sensitivity: zero/backward/missing PTS/DTS can trigger warnings/errors or synthetic adjustments; raw-audio drift beyond threshold hard-fails.
- Robust-recording reserved-space sizing is brittle: underestimated `reserved_moov_size` causes fatal errors mid-recording.
- Prefill mode is strict: runtime samples must match precomputed shape/offset expectations; mismatch aborts muxing.
- Fragment logic is complex and stateful (especially `first-moov-then-finalise`), with many seek/offset recalculations that are failure-prone.
- Caps renegotiation is restricted; incompatible mid-stream caps are rejected.
- Some codec handling relies on parsing first frames (`AC3/EAC3`) or valid `codec_data`; malformed input may silently degrade metadata correctness or fail.

### Study notes
- This chunk includes most control flow and codec mapping but ends mid-`gst_qt_mux_set_property`; chunk 2 is needed for full property/event lifecycle and any remaining parser/mux logic.
- For deeper verification, track these invariants:
  - `header_size`, `mdat_pos`, `mdat_size`, `moov_pos` consistency after every seek/write path.
  - Per-pad `sample_offset` / `last_dts` monotonicity.
  - Fragment sequence transitions and when `traf`/`trun` offsets are patched.
- Good focal points for audits/tests: non-seekable outputs, robust mode interruptions, sparse subtitle/caption gaps, and renegotiation on H26x/AV1 streams.
