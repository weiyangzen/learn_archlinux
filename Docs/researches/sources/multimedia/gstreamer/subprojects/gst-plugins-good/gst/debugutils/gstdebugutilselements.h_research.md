# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstdebugutilselements.h

Source group: `group-024976-06032afaace7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/breakmydata.c`
- **Purpose:** `breakmydata` is an in-place `GstBaseTransform` test element that randomly mutates buffer bytes.
- **Key symbols/config:** Properties `seed`, `set-to` (`-1` = random byte), `skip` (bytes to leave unchanged at stream start), `probability` (per-byte mutation chance); `start/stop` allocate/free `GRand`.
- **Dependencies:** GStreamer core/base transform APIs, GLib random API.
- **Integration role:** Registered in `debug` plugin; useful for fault-injection and robustness testing downstream.
- **Risks:** Holds `GST_OBJECT_LOCK` while mapping and iterating full buffers; very high log volume (`GST_INFO`) when mutating many bytes; requires writable buffers (`GST_FLOW_ERROR` if not writable).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/cpureport.c`
- **Purpose:** `cpureport` posts per-buffer CPU/runtime telemetry via element bus messages while passing data through.
- **Key symbols/config:** `transform_ip` posts `cpu-report` structure with `cpu-time`, `actual-time`, `buffer-time`; `start` initializes timestamps.
- **Dependencies:** `GstBaseTransform`, GLib time (`g_get_real_time`), C `clock()`.
- **Integration role:** Debug instrumentation element for profiling pipeline behavior under real flow.
- **Risks:** `clock()` is process CPU time ticks, not normalized wall time; message-per-buffer overhead can be significant.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/cpureport.h`
- **Purpose:** Type/macros and instance layout for `GstCpuReport`.
- **Key symbols/config:** Stores `start_time`, `last_time`, `last_cpu_time`.
- **Dependencies:** `gstbasetransform.h`, `<time.h>`.
- **Integration role:** Shared ABI surface between `cpureport.c` and plugin registration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstcapsdebug.c`
- **Purpose:** `capsdebug` element logs caps negotiation paths (`getcaps`, `acceptcaps`, `bufferalloc`) while forwarding buffers.
- **Key symbols/config:** Manual `GstElement` with src/sink pads; chain forwards with `gst_pad_push`; verbose `GST_INFO` logging.
- **Dependencies:** GStreamer pad/caps APIs, custom element class.
- **Integration role:** Negotiation tracer for debugging caps behavior; not enabled in current `debug` plugin registration path.
- **Risks:** Uses legacy pad callback patterns (`getcaps/acceptcaps/bufferalloc`) and older buffer-caps model; maintenance/compatibility burden.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstcapsdebug.h`
- **Purpose:** Declarations/macros/struct for `GstCapsDebug`.
- **Key symbols/config:** `GstCapsDebug` holds `srcpad` and `sinkpad`.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Header for `gstcapsdebug.c`.
- **Risks:** Macro typo in `GST_IS_CAPS_DEBUG_CLASS(obj)` references `klass` identifier, likely incorrect if used.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstcapssetter.c`
- **Purpose:** `capssetter` merges or replaces fields in negotiated caps for stream correction/debugging.
- **Key symbols/config:** Properties `caps`, `join` (match by mime-type), `replace` (clear incoming fields first); logic in `transform_caps`.
- **Dependencies:** `GstBaseTransform`, `GstCaps/GstStructure` manipulation APIs.
- **Integration role:** Inline caps-rewriter in debug plugin; can fix metadata/caps mismatches in pipelines.
- **Risks:** `join`/`replace` read in `transform_caps` without lock while properties can change; behavior with multi-structure caps can be non-obvious; `transform_ip` is a no-op dummy.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstcapssetter.h`
- **Purpose:** Type/macros and instance fields for `GstCapsSetter`.
- **Key symbols/config:** Stores configured `caps`, `join`, `replace`.
- **Dependencies:** `gstbasetransform.h`.
- **Integration role:** Public/internal definition used by implementation and registration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstdebug.c`
- **Purpose:** Plugin entry-point for `debug` plugin; registers debug/test elements.
- **Key symbols/config:** `plugin_init()` calls `GST_ELEMENT_REGISTER(...)` for `breakmydata`, `capssetter`, `rndbuffersize`, `navseek`, `pushfilesrc`, `progressreport`, `taginject`, `testsink`, `cpureport`; `capsdebug` disabled with `#if 0`.
- **Dependencies:** GStreamer plugin macros, declarations in `gstdebugutilselements.h`.
- **Integration role:** Central wiring that makes elements discoverable by GStreamer.
- **Risks:** `ret |= ...` means plugin init succeeds if any registration succeeds, masking partial registration failures.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstdebugutilselements.h`
- **Purpose:** Shared registration declarations for debugutils elements.
- **Key symbols/config:** `GST_ELEMENT_REGISTER_DECLARE(...)` list, with `capsdebug` intentionally disabled.
- **Dependencies:** GStreamer core, optional `config.h`.
- **Integration role:** Compile-time contract between element implementations and plugin init code.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstnavigationtest.c`
- **Purpose:** Video filter that visualizes navigation input (mouse/touch/key/command) by drawing markers on I420 frames.
- **Key symbols/config:** Properties `display-mouse`, `display-touch`; `src_event` parses `GST_EVENT_NAVIGATION`; `transform_frame` overlays boxes; keeps click/touch state with fade-out (`images_left`).
- **Dependencies:** `GstVideoFilter`, `gst/video/navigation.h`, frame plane access APIs, GLib lists/mutex.
- **Integration role:** Separate `navigationtest` plugin for UI/event-path validation and interactive debugging.
- **Risks:** `get_property` for `PROP_DISPLAY_TOUCH` returns `display_mouse` (likely bug); shared state (`clicks`, mouse coords/modifiers) is not fully synchronized across event/render paths.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstnavigationtest.h`
- **Purpose:** Declarations and state structs for `navigationtest`.
- **Key symbols/config:** `ButtonClick`, `TouchPoint`, and `GstNavigationtest` fields (mouse/touch state, lists, mutex).
- **Dependencies:** `gst/video/video.h`, `gstvideofilter.h`.
- **Integration role:** Defines persistent event visualization state used by `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstnavseek.c`
- **Purpose:** `navseek` maps keyboard navigation events to seek/rate/loop/play-pause controls in-stream.
- **Key symbols/config:** Properties `seek-offset` and `hold-eos`; handles keys `Left/Right/s/e/l/f/r/n/space/Return`; supports segment loop seeks and deferred EOS forwarding.
- **Dependencies:** `GstBaseTransform`, navigation event APIs, seek/query APIs.
- **Integration role:** Interactive transport-control helper in debug pipelines.
- **Risks:** Complex state (`segment_start/end`, `eos`, loop flags) can be brittle under concurrent events/state changes; seek logic assumes upstream supports time queries/seeks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstnavseek.h`
- **Purpose:** Type/macros and state container for `GstNavSeek`.
- **Key symbols/config:** Stores seek config, loop/hold flags, deferred EOS event, segment capture state.
- **Dependencies:** GStreamer base transform headers.
- **Integration role:** Shared definition for navseek implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstpushfilesrc.c`
- **Purpose:** `pushfilesrc` wraps `filesrc` as a `pushfile://` URI source forcing push-mode behavior; optional synthetic TIME segments/timestamps.
- **Key symbols/config:** Properties `location`, `time-segment`, `stream-time`, `start-time`, `initial-timestamp`, `rate`, `applied-rate`; custom ghostpad query/event handlers and pad probes.
- **Dependencies:** `GstBin`, ghost pads, URI handler interface, filesrc factory.
- **Integration role:** Debug source for reproducing push-mode demux/decoder behavior via playbin URI selection.
- **Risks:** If `filesrc` creation fails, property forwards can dereference NULL unless caller handles errors; `seen_first_buffer` only initialized once (state-reset behavior should be reviewed for repeated runs).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gstpushfilesrc.h`
- **Purpose:** Declarations and instance fields for `GstPushFileSrc`.
- **Key symbols/config:** Embedded `filesrc`, ghost `srcpad`, time-segment control fields.
- **Dependencies:** `gstbin.h`.
- **Integration role:** Structural definition used by implementation and plugin system.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gsttaginject.c`
- **Purpose:** `taginject` injects/merges metadata tags while leaving buffers unchanged.
- **Key symbols/config:** Properties `tags` (string-parsed list), `scope` (`stream`/`global`), `merge-mode`; sends tag event once on data path or merges incoming `TAG` events.
- **Dependencies:** `GstBaseTransform`, tag list/event APIs.
- **Integration role:** Metadata manipulation tool for muxing/export test scenarios.
- **Risks:** Reassigning `tags` in `set_property` does not unref prior list first (potential leak); no explicit locking around tag updates vs streaming path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/gsttaginject.h`
- **Purpose:** Type/macros and private state for `GstTagInject`.
- **Key symbols/config:** `tags`, `tags_sent`, `tags_scope`, `merge_mode`.
- **Dependencies:** GStreamer core/base transform.
- **Integration role:** Shared ABI for taginject implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/meson.build`
- **Purpose:** Build wiring for debugutils plugins and doc source aggregation.
- **Key symbols/config:** Builds two shared libraries: `gstnavigationtest` and `gstdebug`; `debugutils` option can short-circuit via `subdir_done()`.
- **Dependencies:** `gst_dep`, `gstbase_dep`, `gstvideo_dep`, `libm`; shared compile args/include dirs.
- **Integration role:** Controls which sources become installable plugins and which are exposed for docs.
- **Risks:** `capsdebug` exists in tree but not compiled into `debug_sources`, so code can silently drift untested.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/progressreport.c`
- **Purpose:** `progressreport` periodically reports pipeline progress (query- or metadata-based), prints optional console output, posts bus element messages.
- **Key symbols/config:** Properties `update-freq`, `silent`, `do-query`, `format`; posts `"progress"` structure (`percent`, `current`, `total`, `format`); reports on EOS too.
- **Dependencies:** `GstBaseTransform`, query APIs, format APIs, wallclock time.
- **Integration role:** Runtime observability element for long-running/transcoding pipelines.
- **Risks:** Reporting and `g_print` happen in streaming context (possible throughput impact); chosen format may fail if upstream does not support queried format.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/progressreport.h`
- **Purpose:** Declarations/state for `GstProgressReport`.
- **Key symbols/config:** Tracks report cadence/time counters, buffer count, pending bus message, and string `format`.
- **Dependencies:** `gstbasetransform.h`.
- **Integration role:** Defines runtime state consumed across callbacks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/rndbuffersize.c`
- **Purpose:** `rndbuffersize` changes chunking by outputting random-sized buffers; supports pull-mode task and push-mode adapter draining.
- **Key symbols/config:** Properties `seed`, `min`, `max`; pull loop uses `gst_pad_pull_range`; push path collects into `GstAdapter` then emits randomized chunks.
- **Dependencies:** GStreamer pad/task/scheduling APIs, `GstAdapter`, GLib RNG.
- **Integration role:** Stress tool for downstream components’ buffer-boundary assumptions.
- **Risks:** Uses `g_rand_int_range(min,max)` (upper bound exclusive), so effective max may be `max-1`; error text says “minimum smaller than maximum” while condition checks `min > max` (message mismatch); discards tail bytes at EOS if remaining `< min`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/testplugin.c`
- **Purpose:** `testsink` runs multiple stream tests and validates expected values at EOS.
- **Key symbols/config:** Dynamically installs per-test real/expected properties from `tests[]`; lifecycle alloc/free via `tests_set/tests_unset`; EOS compares computed vs expected and posts element error on mismatch.
- **Dependencies:** `GstBaseSink`, test descriptors in `tests.h/tests.c`, GValue/property APIs.
- **Integration role:** Declarative sink-side assertion framework for pipeline regression tests.
- **Risks:** Test failures reported only at EOS; partial streams without EOS won’t surface mismatch via this path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/tests.c`
- **Purpose:** Implements concrete test algorithms used by `testsink`.
- **Key symbols/config:** `length`, `buffer-count`, timestamp continuity (`timedur`), and `md5`; exported as `const GstTestInfo tests[]`.
- **Dependencies:** GStreamer buffer APIs, GLib checksum/string/value utilities.
- **Integration role:** Pluggable test backend behind `testsink` dynamic properties.
- **Risks:** Timestamp deviation metric is average-only and can hide spikes; md5 test validates full-stream content but not timing/ordering semantics beyond bytes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/debugutils/tests.h`
- **Purpose:** Declares `GstTestInfo` function-table ABI and global `tests[]`.
- **Key symbols/config:** `TESTS_COUNT` fixed at `4`; each test defines spec/new/add/finish/get/free hooks.
- **Dependencies:** `gst/gst.h` for `GstBuffer`, `GValue`, `GParamSpec`.
- **Integration role:** Contract coupling `testplugin.c` to concrete test implementations; count must stay synchronized with `tests[]`.

