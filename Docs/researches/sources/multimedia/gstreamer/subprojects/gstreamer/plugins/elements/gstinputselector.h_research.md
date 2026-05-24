# Research: sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstinputselector.h

Source group: `group-025268-b1dd1236946f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfdsink.h`
- **Purpose:** Declares `GstFdSink`, a `GstBaseSink` subclass for writing to an existing file descriptor.
- **Important symbols/config:** Type macros (`GST_TYPE_FD_SINK`, casts/checks), instance fields `fd`, `fdset` (`GstPoll`), `uri`, `current_pos`, `seekable`, `unlock`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstbasesink.h`, GLib/GObject type system.
- **Integration role:** Public/semipublic ABI surface for fd sink implementation in coreelements plugin.
- **Risks:** `unlock` and poll-related fields imply lock-sensitive behavior; misuse in implementation can cause flush/unlock races.
- **Study notes:** Header shows sink state model (fd + poll + seekability) but not behavior; actual I/O/error semantics are in the `.c` implementation (not included here).

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfdsrc.c`
- **Purpose:** Implements `fdsrc`, a `GstPushSrc` that reads raw bytes from a Unix/Win32 file descriptor.
- **Important symbols/config:** Properties `fd`, `timeout` (posts `GstFdSrcTimeout` element message), `is-live` (since 1.26); URI handler protocol `fd://`; seekability detection via `fstat` + `lseek`.
- **Dependencies:** `GstPushSrc`/`GstBaseSrc`, `GstPoll`, POSIX `read/lseek/fstat`, Win32 `_setmode`, URI handler interface.
- **Integration role:** Source element for pipelines needing descriptor-based input (stdin, pipes, sockets, inherited fds); registered as `fdsrc` when socket support/Win32 is available.
- **Risks:** Thread-safety note in `get_uri` (“FIXME: make thread-safe”); property changes above READY are deferred; timeout loop can repeatedly post messages; platform-specific behavior differs.
- **Study notes:** `unlock`/`unlock_stop` use poll flushing; `create()` handles EINTR/EAGAIN; size may come from URI query (`?size=`) but can be unknown (`-1`).

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfdsrc.h`
- **Purpose:** Declares `GstFdSrc` object layout and class for fd-based source.
- **Important symbols/config:** `new_fd` vs active `fd` (applied on state transition), `seekable_fd`, `size`, `timeout`, `fdset`, `curoffset`, optional `timeout` signal slot in class.
- **Dependencies:** `gst/base/gstpushsrc.h`, GObject type macros.
- **Integration role:** Defines runtime state consumed by `gstfdsrc.c` methods and property handlers.
- **Risks:** Exposed struct fields are lock/state-transition sensitive; direct assumptions about `fd` vs `new_fd` can be wrong.
- **Study notes:** Comments explicitly document delayed fd activation (`READY->PAUSED`), important for debugging property/URI timing.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfilesink.c`
- **Purpose:** Implements `filesink`, a `GstBaseSink` that writes stream data to filesystem paths.
- **Important symbols/config:** Properties `location`, `buffer-mode`, `buffer-size`, `file-mode` (since 1.24), deprecated `append`, `o-sync`, `max-transient-error-timeout`; URI protocol `file://`.
- **Dependencies:** GLib file APIs, stdio/`open`/`fdopen`/`fsync`/`ftruncate`, GStreamer write helpers (`gst_writev_*`), base sink/query/event APIs.
- **Integration role:** Primary file output element (`GST_RANK_PRIMARY`) used broadly for recording/dumps.
- **Risks:** `location` change forbidden while open; buffering paths (full/list/unbuffered) increase complexity; transient error retry behavior depends on helper functions; seek/flush/event interactions can cause write/seek failures.
- **Study notes:** Supports synchronous durability via `GST_BUFFER_FLAG_SYNC_AFTER` + `fsync`; handles SEGMENT seeks in byte format; supports overwrite-without-truncate mode (`rb+`).

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfilesink.h`
- **Purpose:** Declares `GstFileSink` type, enums, and internal state.
- **Important symbols/config:** `GstFileSinkBufferMode` enum, `GstFileSinkFileMode` enum (TRUNC/APPEND/OVERWRITE), fields for filename/uri/file handle, buffering (`buffer` or `buffer_list`), `current_pos`, `flushing`, transient retry timeout.
- **Dependencies:** stdio `FILE*`, `GstBaseSink`, `GstBufferList`.
- **Integration role:** Contract between filesink implementation and plugin ABI/type registration.
- **Risks:** Multiple buffering strategies in one struct raise state consistency risk (buffer vs buffer_list mutual exclusivity).
- **Study notes:** Header shows backwards-compat path (`append`) coexisting with newer `file-mode`.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfilesrc.c`
- **Purpose:** Implements `filesrc`, a `GstBaseSrc` reading bytes from local files.
- **Important symbols/config:** `location` property, `fill()` with seek-on-demand using `lseek`, dynamic size enabled only for seekable regular files, URI handler for `file://`.
- **Dependencies:** GLib `g_open/g_close`, POSIX/Win32 stat and read APIs, base source API.
- **Integration role:** Primary file input element (`GST_RANK_PRIMARY`) for demux/decode pipelines.
- **Risks:** Non-regular files (dirs/sockets) are rejected; partial reads and EINTR/EAGAIN handled but still OS-dependent; URI hostname restrictions (`localhost` only) may surprise callers.
- **Study notes:** Seekability is tested operationally (`lseek` end then back to 0), then additionally constrained to regular files for meaningful length/seek semantics.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfilesrc.h`
- **Purpose:** Declares `GstFileSrc` structure and type macros.
- **Important symbols/config:** Fields `filename`, `uri`, `fd`, `read_position`, `seekable`, `is_regular`.
- **Dependencies:** `gst/base/gstbasesrc.h`.
- **Integration role:** State container used by `filesrc` start/fill/stop/URI logic.
- **Risks:** `fd` lifecycle and `read_position` correctness are critical for random-access reads.
- **Study notes:** Minimal, but clearly models distinction between “seekable” and “regular file”.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfunnel.c`
- **Purpose:** Implements `funnel`, an N-to-1 mux-like pass-through that forwards buffers from multiple sink request pads to one src pad.
- **Important symbols/config:** `forward-sticky-events` property (default TRUE), per-pad subclass `GstFunnelPad` with `got_eos`, EOS aggregation logic, sticky-event forwarding on active pad changes.
- **Dependencies:** Core `GstElement`/`GstPad` APIs, stream lock handling, sticky event iteration.
- **Integration role:** Generic graph utility for merging parallel streams where only one output stream is needed without timestamp arbitration.
- **Risks:** Event ordering/sticky propagation correctness is subtle; EOS behavior depends on all sink pads; locking around src stream lock and object lock must remain consistent.
- **Study notes:** Buffers are forwarded as-is; no scheduling/sync logic beyond serialized event and sticky handling.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfunnel.h`
- **Purpose:** Declares `GstFunnel` type and private core fields.
- **Important symbols/config:** `srcpad`, `last_sinkpad`, `forward_sticky_events`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** ABI/state declaration for funnel runtime behavior in `.c`.
- **Risks:** `last_sinkpad` tracking is central to correct sticky event forwarding.
- **Study notes:** Very compact header; most complexity sits in pad/event logic in implementation.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstidentity.c`
- **Purpose:** Implements `identity`, a pass-through `GstBaseTransform` with diagnostics, timing controls, and fault/drop simulation features.
- **Important symbols/config:** Many properties: `sleep-time`, `error-after`, `eos-after`, `drop-probability`, `drop-buffer-flags`, `datarate`, `single-segment`, `sync`, `ts-offset`, imperfect timestamp/offset checks, `drop-allocation`, `stats`; `handoff` signal.
- **Dependencies:** `GstBaseTransform`, clock APIs (`GstClockID` wait/unschedule), event/query handling, buffer metadata helpers.
- **Integration role:** Debug/test/measurement element used in pipelines to inspect flow, emulate conditions, and enforce timing.
- **Risks:** Sync mode can block waiting on clock; flush/unlock path must unschedule clock IDs safely; `single-segment` rewrites timing semantics and can hide upstream segment boundaries.
- **Study notes:** Emits bus element messages (`imperfect-timestamp`, `imperfect-offset`) for stream continuity diagnostics; rejects simultaneous `error-after` and `eos-after`.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstidentity.h`
- **Purpose:** Declares `GstIdentity` fields and class signal hook.
- **Important symbols/config:** Runtime state for clock sync, flush/block control (`blocked_cond`), drop/error counters, previous timestamp/offset tracking, stats counters.
- **Dependencies:** `gst/base/gstbasetransform.h`.
- **Integration role:** Backing state for identity’s runtime diagnostics and synchronization machinery.
- **Risks:** Shared mutable fields require careful locking (`GST_OBJECT_LOCK`) to avoid races between streaming and state changes.
- **Study notes:** Header reflects identity’s dual role: transparent transform + instrumentation/control point.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstinputselector.c`
- **Purpose:** Implements `input-selector`, selecting one of N sink streams for output with optional synchronization and buffer caching.
- **Important symbols/config:** Element properties `active-pad`, `sync-streams`, `sync-mode` (`active-segment`/`clock`), `cache-buffers`, `drop-backwards`; pad subclass properties `running-time`, `tags`, `active`, `always-ok`.
- **Dependencies:** Custom `GstSelectorPad` subclass, GRWLock + mutex/cond synchronization, segment/time math, clock waiting, sticky event storage/forwarding.
- **Integration role:** Core switching primitive for live/program switching, alternate source selection, and seamless stream handoff.
- **Risks:** Concurrency is complex (documented lock ordering and writer lock upgrade in active-pad commit); EOS/group-done handling and cached-buffer replay can deadlock/regress if lock discipline changes.
- **Study notes:** `pending_active_sinkpad` + `maybe_commit_active_pad()` decouples user pad selection from safe streaming-time commit; supports latency query folding across all sink pads, not only active one.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstinputselector.h`
- **Purpose:** Declares `GstInputSelector` state, sync-mode enum, and locking macros.
- **Important symbols/config:** `active_sinkpad_lock` with explicit lock-order documentation, `active_sinkpad`/`pending_active_sinkpad`, sync/cache/drop flags, cond/mutex state (`eos`, `flushing`, `playing`), latency/time tracking.
- **Dependencies:** `gst/gst.h`, GLib threading primitives.
- **Integration role:** Critical contract for selector concurrency model and pad switching semantics.
- **Risks:** Violating documented lock order can cause deadlocks during preroll/switching; mixed use of RW lock and selector mutex must stay consistent.
- **Study notes:** Header comments are essential reading; they encode intended correctness constraints for nearly all `.c` streaming paths.

