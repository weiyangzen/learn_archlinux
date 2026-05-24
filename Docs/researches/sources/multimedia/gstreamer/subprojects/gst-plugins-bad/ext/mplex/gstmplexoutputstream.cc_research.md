# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplexoutputstream.cc

Source group: `group-024289-a8323f7e168c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplex.cc`
- **Purpose:** Main GStreamer element implementation for `mplex`, wrapping mjpegtools’ `Multiplexor` to mux MPEG video + audio inputs into an MPEG system stream output.
- **Important symbols/config:** `GstMplex` type registration, static pad templates (`src`, `video_%u`, `audio_%u`), `gst_mplex_setcaps`, `gst_mplex_chain`, `gst_mplex_loop`, `gst_mplex_start_task`, state/change/event handlers, plugin init/registration.
- **Dependencies:** GStreamer core/audio APIs, `GstAdapter`, local wrappers (`GstMplexJob`, `GstMplexIBitStream`, `GstMplexOutputStream`), mjpegtools classes (`Multiplexor`, `JobStream`, `VideoParams`, `LpcmParams`).
- **Integration role:** Converts per-pad pushed buffers into blocking pull reads for mjpegtools input streams, runs mux task when all requested tracks are configured, and pushes muxed bytes downstream through `src`.
- **Risks:** Concurrency is lock/cond-heavy (deadlock/livelock sensitivity), renegotiation is refused once muxing started, global mjpegtools log handler is process-wide (cross-element side effects), and lifecycle relies on manual C++ object cleanup.
- **Study notes:** Trace state machine around `srcresult` (`CUSTOM_SUCCESS` -> `OK` -> error/flush), and confirm EOS/flush signaling paths between chain threads and mux task.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplex.hh`
- **Purpose:** Declares core `GstMplex`/`GstMplexPad` data structures and synchronization/debug macros.
- **Important symbols/config:** Type macros (`GST_TYPE_MPLEX`, casts/checks), mutex/cond macros (`GST_MPLEX_MUTEX_LOCK`, `WAIT`, `SIGNAL`, `SIGNAL_ALL`), pad state (`adapter`, `needed`, `eos`, `bs`), element state (`pads`, `job`, `tlock`, `eos`, `srcresult`).
- **Dependencies:** GStreamer core + `gst/base/gstadapter.h`, mjpegtools `multiplexor.hpp`, local `gstmplexibitstream.hh` and `gstmplexjob.hh`.
- **Integration role:** Shared contract between element and stream wrapper classes; exposes the synchronization primitives that coordinate producer pads with muxer consumers.
- **Risks:** `GST_IS_MPLEX_CLASS` macro appears to reference `klass` instead of macro arg (likely typo risk); macro-based locking/signaling can hide control-flow complexity.
- **Study notes:** This header is the threading contract; any behavior debugging should start with these fields/macros.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplexibitstream.cc`
- **Purpose:** Implements mjpegtools `IBitStream` adapter reading bytes from a `GstAdapter`-backed sink pad.
- **Important symbols/config:** `ReadStreamBytes` waits until enough bytes or EOS/stop conditions; uses `mpad->needed` to request more data and cond-signals chain side; `ReadBuffer` delegates to base `ReadIntoBuffer`.
- **Dependencies:** `gstmplex.hh` for shared lock/cond state; mjpegtools `IBitStream` base.
- **Integration role:** Pull-side bridge consumed by `JobStream`/`Multiplexor`; transforms asynchronous GStreamer input into synchronous byte reads.
- **Risks:** Local `eos` flag is initialized but never updated here, so `EndOfStream()` may not reflect real pad/mux EOS directly; correctness depends on read-size behavior and external stop conditions.
- **Study notes:** Verify mjpegtools base-class EOS semantics (`ReadIntoBuffer`/`eobs`) to ensure no infinite-read edge cases.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplexibitstream.hh`
- **Purpose:** Declares `GstMplexIBitStream` interface/class used as per-pad input stream adapter for mjpegtools.
- **Important symbols/config:** Constructor with optional buffer size, overrides `ReadStreamBytes` and `EndOfStream`, keeps `GstMplex*` and `GstMplexPad*`.
- **Dependencies:** mjpegtools headers (`mjpeg_types.h`, `bits.hpp`), GStreamer types, and `gstmplex.hh`.
- **Integration role:** Type boundary between C-style element state and C++ mjpegtools stream API.
- **Risks:** Circular include handling is delicate (forward declarations + including `gstmplex.hh`); any header refactor can easily break compile order.
- **Study notes:** Keep this minimal and stable; behavior lives mostly in `.cc`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplexjob.cc`
- **Purpose:** Implements `GstMplexJob`, a property-facing wrapper over mjpegtools `MultiplexJob`.
- **Important symbols/config:** Property enum IDs, `GstMplexFormat` enum registration, `initProperties`, `getProperty`, `setProperty`, bitrate unit conversion (kbps property <-> bytes/sec internal rounded to 50-byte steps), `bufsize` override.
- **Dependencies:** GLib/GObject property system, GStreamer plugin API marker, mjpegtools `MultiplexJob` fields.
- **Integration role:** Exposes mux configuration as GObject properties on the `mplex` element.
- **Risks:** Some enum cases (`SPLIT_SEQUENCE`, `SEGMENT_SIZE`) are handled but property installation is disabled with `#if 0`, so they are effectively unreachable externally; unit conversions can surprise callers.
- **Study notes:** Map each property to underlying mjpegtools field semantics when validating runtime behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplexjob.hh`
- **Purpose:** Declares `GstMplexJob` subclass and property helper API.
- **Important symbols/config:** `initProperties`, `getProperty`, `setProperty`, extra public `bufsize` member.
- **Dependencies:** GLib object types and mjpegtools `interact.hpp` (`MultiplexJob`).
- **Integration role:** Shared config object held by `GstMplex` and consumed when creating `Multiplexor`.
- **Risks:** Public mutable field (`bufsize`) bypasses encapsulation; changes must stay consistent with property handlers.
- **Study notes:** Straightforward wrapper; main complexity is in value semantics inherited from mjpegtools.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplexoutputstream.cc`
- **Purpose:** Implements mjpegtools `OutputStream` adapter that pushes muxed bytes to the element `src` pad.
- **Important symbols/config:** `Open` no-op success, `Close` sends EOS and wakes waiting pads, `SegmentSize`, `NextSegment` warning (multifile unsupported), `Write` allocates GstBuffer and calls `gst_pad_push`.
- **Dependencies:** GStreamer buffer/event APIs, shared `GstMplex` synchronization state, mjpegtools `OutputStream`.
- **Integration role:** Final sink for `Multiplexor` output into GStreamer downstream pipeline.
- **Risks:** `Write` sets shared `srcresult` under lock but downstream backpressure/errors propagate indirectly; multiple-segment output unsupported despite job fields for segmentation.
- **Study notes:** Check downstream flow-return transitions to understand abort behavior on write failures.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/gstmplexoutputstream.hh`
- **Purpose:** Declares `GstMplexOutputStream` class used by the mux loop.
- **Important symbols/config:** OutputStream overrides (`Open`, `Close`, `SegmentSize`, `NextSegment`, `Write`), tracks cumulative `size`.
- **Dependencies:** mjpegtools output stream API (`outputstrm.hpp`) and GStreamer types.
- **Integration role:** C++ output adapter boundary consumed directly by `Multiplexor`.
- **Risks:** API-type conditional (`uint64_t` vs `off_t`) tied to `GST_MJPEGTOOLS_API` can create ABI/compile fragility across mjpegtools versions.
- **Study notes:** Keep aligned with meson compile define for mjpegtools API version.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mplex/meson.build`
- **Purpose:** Build wiring for the `mplex` plugin in `gst-plugins-bad`.
- **Important symbols/config:** `mplex` option gated by `gpl_allowed`; required deps `mjpegtools >= 2.0.0` and `mplex2` library; source/header lists; compile define `-DGST_MJPEGTOOLS_API=20000`; plugin installation path wiring.
- **Dependencies:** Meson option system, C++ toolchain, external mjpegtools/mplex2 packages, GStreamer audio dep.
- **Integration role:** Controls whether plugin is built and ensures docs/source registration via `plugin_sources`.
- **Risks:** Hard dependency on both `mjpegtools` and `mplex2` means plugin silently skipped if either missing; GPL gating can disable even when explicitly requested unless `-Dgpl=enabled`.
- **Study notes:** For portability/debugging build failures, inspect option resolution and library discovery first.

