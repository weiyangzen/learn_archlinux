# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multifile/test-splitmuxpartreader.c

Source group: `group-025004-1b041d74cb4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstsplitmuxsink.c`
- Purpose: Implements `splitmuxsink`, a `GstBin` that muxes incoming streams and rolls over to new fragments based on size/time/timecode thresholds, usually at GOP boundaries.
- Important symbols/configuration: large property surface (`location`, `max-size-time`, `max-size-bytes`, `max-size-timecode`, `send-keyframe-requests`, `max-files`, `muxer/sink` vs `muxer-factory/sink-factory`, `async-finalize`, `muxer-pad-map`, `use-robust-muxing`, `reset-muxer`); action signals (`split-now`, `split-after`, `split-at-running-time`); lifecycle signals (`format-location`, `format-location-full`, `muxer-added`, `sink-added`).
- Core mechanics: dual state machines (`SplitMuxInputState` and `SplitMuxOutputState`), per-stream `MqStreamCtx` queues/probes, GOP tracking (`pending_input_gops`), output command queue (`RELEASE_GOP` / `FINISH_FRAGMENT`), fragment transitions in `start_next_fragment()`.
- Dependencies: GStreamer core/base/video APIs, `location-utils` for safe filename templating, GLib threading primitives (`GMutex`, `GCond`, queues), muxer-specific robust-muxing properties (`reserved-max-duration`, `reserved-duration-remaining`).
- Integration role: central writer-side component for segmented recording; pairs with `splitmuxsrc`/part-reader on playback side; publishes fragment timing/metadata via bus element messages (`splitmuxsink-fragment-opened/closed`).
- Risks: high concurrency complexity (multiple locks + async callbacks + pad probes); EOS coordination in async-finalize via qdata flags is subtle; behavior depends on closed GOPs and valid timestamps/timecodes; `split-at-running-time` is explicitly race-prone; queue growth can increase memory use under imbalance.
- Study notes: follow flow in order `request_new_pad` → `handle_mq_input`/`check_completed_gop`/`handle_gathered_gop` → `handle_mq_output`/`complete_or_wait_on_out` → `start_next_fragment`; compare async-finalize and non-async paths carefully.

### `gstsplitmuxsink.h`
- Purpose: Declares `GstSplitMuxSink`, pad/context structs, and input/output state enums used by `gstsplitmuxsink.c`.
- Important symbols/configuration: `SplitMuxInputState`, `SplitMuxOutputState`, `SplitMuxOutputCommand`, `InputGop`, `MqStreamCtx`, and the main struct fields for thresholds, fragment accounting, queues, and async-finalize factories/properties.
- Dependencies: `gst/gst.h`, `gst/pbutils/pbutils.h`, `gst/base/base.h`; uses `GstVideoTimeCode`, `GstVecDeque`, GLib locks/conds/lists/queues.
- Integration role: authoritative internal contract between sink implementation units.
- Risks: many mutable fields shared across threads; correctness depends on lock discipline.
- Study notes: map each field to the function that owns it (input-path, output-path, state-change path) before changing behavior.

### `gstsplitmuxsrc.c`
- Purpose: Implements `splitmuxsrc`, a `GstBin` that reassembles streams across split fragments produced by `splitmuxsink`.
- Important symbols/configuration: properties `location`, `num-open-fragments`, `num-lookahead`; signals `format-location` and action signal `add-fragment`; URI handler for `splitmux://`.
- Core mechanics: creates `GstSplitMuxPartReader` per file, asynchronously measures part duration/offset, activates parts for playback, runs per-output-pad tasks (`gst_splitmux_pad_loop`) that pop events/buffers from readers, handles EOS transitions part-to-part.
- Dependencies: `gstsplitmuxpartreader` API, `gstsplitutils` file discovery, GStreamer pad tasks/events/queries/seek machinery, GLib locks/queue.
- Integration role: playback-side counterpart to split recording; exposes stable elementary stream pads across multiple files; posts part info/start messages.
- Risks: seek handling supports flushing seeks only; complex lock ordering (`lock`, pads rwlock, msg lock); caps changes are filtered (framerate-only ignored) which can hide real changes if not carefully constrained; unknown extra pad in fragment is fatal.
- Study notes: trace startup/measuring path (`gst_splitmux_src_start` → `measure_next_part` callbacks), then runtime transition path (`gst_splitmux_end_of_part` and lookahead/LRU reader management).

### `gstsplitmuxsrc.h`
- Purpose: Declares `GstSplitMuxSrc`, internal `SplitMuxSrcPad`, and lock macros.
- Important symbols/configuration: reader array (`parts`), active reader LRU queue (`active_parts`), playback segment bookkeeping, pad-level discontinuity and sticky-event state.
- Dependencies: `gst/gst.h`, `gstsplitmuxpartreader.h`.
- Integration role: shared state model for src implementation.
- Risks: many cross-thread mutable members; pad/task lifetime safety depends on consistent locking and refcounting.
- Study notes: understand distinction between object lock vs `SPLITMUX_SRC_LOCK` vs pad rwlock.

### `gstsplitutils.c`
- Purpose: Utility to discover fragment files by directory + glob-like basename pattern.
- Important symbols/configuration: `gst_split_util_find_files()`, `DEFAULT_PATTERN_MATCH_MODE`, sorting via `gst_util_filename_compare`.
- Dependencies: `patternspec` matcher, GLib directory APIs (`GDir`), GStreamer logging utilities.
- Integration role: fallback file enumeration path for `splitmuxsrc` when fragments are not supplied via signals.
- Risks: errors if dirname/basename missing; Windows UTF-8 restriction path; returns `NULL` on no matches and caller must handle `GError`.
- Study notes: matching is done on file names only, then joined with directory path and sorted.

### `gstsplitutils.h`
- Purpose: Public header for split source utility functions and default pattern mode macro.
- Important symbols/configuration: `gst_split_util_find_files()`, `DEFAULT_PATTERN_MATCH_MODE` (`UTF8` on Windows, `AUTO` elsewhere).
- Dependencies: `gst/gst.h`.
- Integration role: consumed by `splitmuxsrc` and potentially other multifile readers.
- Risks: platform-dependent match mode behavior can change filename matching outcomes.
- Study notes: verify callsites always pass non-null dirname/basename.

### `location-utils.c`
- Purpose: Validates and formats multifile location templates safely for integer fragment indices.
- Important symbols/configuration: `multifile_utils_printf_string_from_template()`, `multifile_utils_check_template_string()`, parser helpers that require at most one `%` identifier (excluding `%%`) and restrict accepted conversion types.
- Dependencies: GLib string utilities, GStreamer logging/debug category.
- Integration role: used by `splitmuxsink` when deriving filenames from `location`.
- Risks: intentionally strict parser may reject unusual but technically valid `printf` formats; only integer-like specifiers are accepted.
- Study notes: key guardrail is rejecting multiple identifiers and size-changing modifiers to avoid format/argument mismatch risks.

### `location-utils.h`
- Purpose: Declares template-formatting and validation utilities for location strings.
- Important symbols/configuration: two exported functions above.
- Dependencies: GLib.
- Integration role: shared helper API within multifile plugin sources.
- Risks: callers must free returned string from `multifile_utils_printf_string_from_template`.
- Study notes: use `check_template_string` when validating user-provided `location` upfront.

### `meson.build`
- Purpose: Build manifest for the `gstmultifile` plugin and related test executable.
- Important symbols/configuration: includes `gstsplitmuxsink/src`, `gstsplitutils`, `location-utils`, `patternspec`; plugin library `gstmultifile`; optional `test-splitmuxpartreader` build under tests/non-static conditions.
- Dependencies: `gstvideo_dep`, `gstbase_dep`, `gstpbutils_dep`, `gio_dep` for plugin; `gsttag_dep` for test.
- Integration role: wires all multifile/splitmux units into gst-plugins-good build and docs source registry.
- Risks: feature gating (`multifile` option, tests/static flags) can silently omit runtime/test artifacts.
- Study notes: if behavior appears missing at runtime, confirm plugin was built/installed and option not disabled.

### `patternspec.c`
- Purpose: Local pattern matcher (GLib `GPattern`-style) extended to support raw non-UTF8 matching.
- Important symbols/configuration: `PatternSpec`, `MatchMode` (`AUTO`, `UTF8`, `RAW`), `MatchType` optimization categories (`MATCH_HEAD`, `MATCH_TAIL`, etc.), wildcard/joker matching (`*`, `?`).
- Dependencies: GLib UTF-8 helpers and string utilities.
- Integration role: backing matcher for `gst_split_util_find_files`, enabling platform-safe filename globbing.
- Risks: wildcard matching uses recursive path exploration and can be expensive on adversarial patterns; UTF-8 vs raw mode impacts `?` character width semantics.
- Study notes: canonicalization in `pattern_spec_new()` aggressively compresses/rewrites pattern for faster matching; review before extending syntax.

### `patternspec.h`
- Purpose: Declares pattern-matching API and `MatchMode`.
- Important symbols/configuration: `pattern_spec_new/free`, `pattern_match_string`.
- Dependencies: GLib.
- Integration role: utility interface shared by split file discovery code.
- Risks: API assumes valid UTF-8 when `MATCH_MODE_UTF8` is chosen.
- Study notes: `MATCH_MODE_AUTO` is usually safest for mixed filename environments.

### `test-splitmuxpartreader.c`
- Purpose: Small standalone test harness for `GstSplitMuxPartReader`.
- Important symbols/configuration: fixed input path `out001.mp4`, bus watch for ERROR/EOS, callback that creates dummy `SplitMuxSrcPad`-compatible output pads.
- Dependencies: GStreamer core, `gstsplitmuxpartreader`, `gstsplitmuxsrc` (for pad type).
- Integration role: sanity test/manual debug utility for part-reader prepare/unprepare and pad callback flow.
- Risks: hardcoded filename and minimal assertions make it unsuitable as exhaustive automated validation.
- Study notes: useful as a template when reproducing part-reader issues outside full `splitmuxsrc` pipeline.

