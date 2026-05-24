# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstsplitmuxpartreader.c

Source group: `group-025003-b6a4506ddaaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstimagesequencesrc.c`
- **Purpose:** Implements `imagesequencesrc` (`GstPushSrc`) to stream numbered image files as timed video buffers, with optional URI usage via `imagesequence://...`.
- **Important symbols/config:**
  - Properties: `location`, `start-index`, `stop-index`, `framerate`.
  - Defaults: `"%05d"`, start `0`, stop `-1` (unbounded), framerate `30/1`.
  - Core methods: `create`, `start`, `query`, `getcaps`, `is_seekable`, `do_seek`.
  - Internal lock: `GRecMutex fields_lock` via `LOCK/UNLOCK`.
- **Dependencies:** GStreamer base source/push source APIs, URI APIs (`GstURIHandler`, `GstUri`), typefind helper, GLib file I/O, and `location-utils.h` template validation.
- **Integration role:** Source element for image-sequence playback, typefinds first frame to set caps, computes duration/frame count, and supports seek by time using configured FPS.
- **Risks / quirks:**
  - `get_property` branch for `PROP_FRAMERATE` appears wrong (reads fraction from output `GValue` instead of setting it).
  - Frame-count scan (`count_frames`) can be expensive on large sequences and depends on file presence heuristics.
  - Shared fields are not consistently locked in all read/write paths (`index` updates around `create`), so concurrent property changes may race.
- **Study notes:** Compare behavior with `multifilesrc` (manual caps vs auto typefind); note URI query parsing sets properties dynamically.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstimagesequencesrc.h`
- **Purpose:** Declares `GstImageSequenceSrc` type and instance layout.
- **Important symbols/config:**
  - `G_DECLARE_FINAL_TYPE(...)` for `GstImageSequenceSrc`.
  - State fields: `path`, `uri`, indices, `n_frames`, `duration`, `caps`, `fps_n/fps_d`, `reverse`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstpushsrc.h`.
- **Integration role:** Public/internal contract used by `.c` implementation and plugin registration.
- **Risks:** Struct exposes many mutable fields; correctness relies on lock discipline from implementation.
- **Study notes:** `duration` is cached and invalidation is implicit (property changes/frame recount paths).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstmultifile.c`
- **Purpose:** Plugin entrypoint registering multifile-family elements.
- **Important symbols/config:** `plugin_init()` registers `multifilesrc`, `multifilesink`, `splitfilesrc`, `imagesequencesrc`, `splitmuxsink`, `splitmuxsrc`; `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** Headers for each element.
- **Integration role:** Single plugin module wiring all related elements into GStreamer registry.
- **Risks / quirks:** `ret |= GST_ELEMENT_REGISTER(...)` means success can be true even if some registrations fail.
- **Study notes:** Good index file to map available elements in this submodule.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstmultifilesink.c`
- **Purpose:** Implements `multifilesink` (`GstBaseSink`) that writes buffers to sequential files with multiple split policies.
- **Important symbols/config:**
  - Properties: `location`, `index`, `post-messages`, `next-file`, `max-files`, `max-file-size`, `max-file-duration`, `aggregate-gops`, `min-keyframe-distance`.
  - Split modes enum includes per-buffer, discont, key-frame, key-unit event, max-size, max-duration.
  - Key functions: `write_buffer`, `open_next_file`, `close_file`, `event`, `render`, `render_list`.
- **Dependencies:** `gst/base/gstbasetransform.h`, `gst/video/video.h` (force-key-unit event parsing), GLib stdio wrappers, `location-utils.h`.
- **Integration role:** Sink-side file segmentation utility; also emits bus element messages (`GstMultiFileSink`) for per-file metadata.
- **Risks / quirks:**
  - `render_list()` ignores inner render flow return and always returns `GST_FLOW_OK`.
  - Template validation comment (`FIXME`) indicates historically weak `location` validation; start path now uses helper check.
  - GOP aggregation path is stateful/complex (`GstAdapter`, pending header list), sensitive to upstream keyframe flags.
- **Study notes:** Distinguish “write complete file per buffer” path (`g_file_set_contents`) vs persistent `FILE*` paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstmultifilesink.h`
- **Purpose:** Declares `GstMultiFileSink`, enums, and exported type symbols.
- **Important symbols/config:**
  - `GstMultiFileSinkNext` enum is plugin API.
  - Runtime state includes file handle, old-file queue, streamheaders, split thresholds, GOP aggregation structures.
- **Dependencies:** GStreamer base headers plus C/POSIX stdio/system headers.
- **Integration role:** Shared ABI/API for sink implementation and registration.
- **Risks:** Internal state has many mode-specific fields; misuse can cause lifecycle bugs if not reset consistently.
- **Study notes:** `old_files` queue is central for `max-files` deletion behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstmultifilesrc.c`
- **Purpose:** Implements `multifilesrc` (`GstPushSrc`) that reads sequential numbered files as buffers.
- **Important symbols/config:**
  - Properties: `location`, `index`, `start-index`, `stop-index`, `caps`, `loop`.
  - Seekability depends on framerate extracted from caps (`fps_n/fps_d`).
  - Core functions: `create`, `query(position)`, `do_seek`, URI handler methods.
- **Dependencies:** `location-utils.h`, GLib i18n/file APIs, GStreamer URI/base source APIs.
- **Integration role:** Generic numbered-file source; unlike `imagesequencesrc`, relies on user-provided caps for timing semantics.
- **Risks / quirks:**
  - URI generation uses `"multifle"` (typo) when constructing URI.
  - Reverse playback explicitly unimplemented in `do_seek`.
  - `offset` is `int` in struct; large total bytes can overflow.
- **Study notes:** End-of-sequence behavior uses `successful_read`: missing next file after at least one success is treated as EOS, not hard error.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstmultifilesrc.h`
- **Purpose:** Declares `GstMultiFileSrc` type and state.
- **Important symbols/config:** fields for filename template, index bounds, byte `offset`, loop flag, optional caps, framerate cache.
- **Dependencies:** `gst/gst.h`, `gst/base/gstpushsrc.h`.
- **Integration role:** Header contract for source implementation.
- **Risks:** `offset` stored as `int` (not 64-bit), potentially limiting very large streams.
- **Study notes:** Header uses classic GObject cast macros (not `G_DECLARE_*` style).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstsplitfilesrc.c`
- **Purpose:** Implements `splitfilesrc` (`GstBaseSrc`) that exposes multiple matched files as one continuous byte stream.
- **Important symbols/config:**
  - Property: `location` wildcard pattern (`splitfile://...` accepted).
  - Startup enumerates and opens all matching parts, stores `[start, stop]` byte ranges.
  - `create(offset,size)` reads across part boundaries with seek/read on `GFileInputStream`.
- **Dependencies:** `gstsplitutils.h` (file discovery/sorting), GIO (`GFile`, `GInputStream`, `GCancellable`), GStreamer base source APIs.
- **Integration role:** Random-access concatenated source for split binaries/media chunks.
- **Risks / quirks:**
  - Relies on files remaining unchanged; short read in middle part is treated as hard error.
  - URI setter accepts any string and forwards to location parser without strict URI validation.
  - Blocking I/O model; unlock/cancel path is minimal.
- **Study notes:** `gst_split_file_src_find_part_for_offset()` uses binary search over precomputed part ranges for efficiency.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstsplitfilesrc.h`
- **Purpose:** Declares `GstSplitFileSrc` and `GstFilePart`.
- **Important symbols/config:**
  - `GstFilePart` stores stream handle, path, inclusive byte bounds.
  - `GstSplitFileSrc` keeps location, parts array, current part cursor, cancellable.
- **Dependencies:** `gst/base/gstbasesrc.h`, `gio/gio.h`.
- **Integration role:** Structural definitions for split file source runtime.
- **Risks:** Correctness depends on lifecycle of `parts` and `cancellable` across start/stop transitions.
- **Study notes:** Byte ranges are inclusive (`stop` inclusive), important when reasoning about `get_size` and cross-part reads.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstsplitmuxpartreader.c`
- **Purpose:** Implements `GstSplitMuxPartReader` helper bin used by `splitmuxsrc` to read and normalize one splitmux part.
- **Important symbols/config:**
  - Internal `GstSplitMuxPartPad` proxy pads with per-pad `GstDataQueue`.
  - State machine: `PART_STATE_*` preparation/measurement/ready/failure.
  - Timestamp normalization: combines `start_offset`, per-pad segment-derived offsets, `smallest_ts_offset`, and runtime `ts_offset`.
  - Dynamic pipeline creation: `filesrc -> typefind -> demux`; demux selected by `find_demuxer(caps)`.
- **Dependencies:** `gstsplitmuxsrc.h`, GStreamer core/bin/pad/dataqueue/typefind/factory APIs, GLib threading primitives.
- **Integration role:** Core recombination unit for multi-part splitmux playback; measures per-part duration/end offset and feeds synchronized data/events to parent `splitmuxsrc`.
- **Risks / quirks:**
  - High concurrency complexity (multiple locks/conds, async state changes, queue blocking) increases deadlock/race risk.
  - `gst_splitmux_part_reader_set_location()` duplicates new path without freeing existing path (leak if called repeatedly).
  - Backpressure policy (`queue full if >20s`) is fixed heuristic.
- **Study notes:** Preparation can run async; `measured_cb` and `loaded_cb` callbacks are key extension points for parent coordination.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/gstsplitmuxpartreader.h`
- **Purpose:** Public/internal declarations for splitmux part reader type, callbacks, state enum, and helper APIs.
- **Important symbols/config:**
  - `GstSplitMuxPartState` enum models part lifecycle.
  - Callback typedefs: pad mapping, measured notification, loaded notification.
  - APIs for prepare/activate/deactivate/stop, offset+duration control, queue pop/query bridging.
- **Dependencies:** `gst/base/gstdataqueue.h`, GStreamer core.
- **Integration role:** Contract used by `splitmuxsrc` orchestration logic.
- **Risks / quirks:** Type-cast macros map to `GstSplitMuxSrc`/`GstSplitMuxSrcClass` in macros, which looks inconsistent with `GstSplitMuxPartReader` naming and warrants verification.
- **Study notes:** `info` (`start_offset`, `duration`) is the key timing contract passed between part readers and the parent coordinator.

