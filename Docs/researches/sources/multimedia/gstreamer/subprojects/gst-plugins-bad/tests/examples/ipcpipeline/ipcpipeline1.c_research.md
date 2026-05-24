# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/ipcpipeline/ipcpipeline1.c

Source group: `group-024658-1cf18960a01b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/ipcpipeline/ipc-play.c`

**Purpose**
- Advanced IPC pipeline demo that splits playback across two processes:
- Master process: `uridecodebin` source/demux + `ipcpipelinesink` endpoints.
- Slave process: `ipcpipelinesrc` + decode/sink chain.
- Demonstrates dynamic stream handoff (including HLS-like pad churn), playback control, and navigation-driven seeking.

**Important symbols / configuration**
- Global runtime state: `loop`, `pipes[2]`, `arg_video_sink`, `arg_audio_sink`, `cur_rate`, `trick_mode`, `buffering`, `desired_state`.
- CLI options via `init()`: `--audio-sink`, `--video-sink`.
- Playback control:
- `keyboard_cb()`, `toggle_paused()`, `relative_seek()`, `play_do_seek()`, `play_switch_trick_mode()`.
- Trick mode enum: `GstPlayTrickMode` with key-unit/no-audio variants mapped to `GST_SEEK_FLAG_TRICKMODE*`.
- Master dynamic pad handling:
- `on_autoplug_select()` exposes decoder-input pads instead of decoding in master.
- `on_pad_added()` creates/reuses `ipcpipelinesink`, links by caps, creates per-stream socketpair, passes fd to slave via `sendfd()`.
- Pad churn handling: `on_pad_unlinked()` stores caps-name on sink object to relink future matching pads.
- Slave dynamic assembly:
- `pipe_reader()` polls control pipe, receives fds (`recvfd()`), instantiates `ipcpipelinesrc -> multiqueue -> decodebin`, then `on_decoded_pad_added()` builds conversion + chosen sinks.
- Process split in `main()` via `fork()`, per-process `GST_DEBUG_FILE` (`gstsrc.log` / `gstsink.log`).

**Dependencies**
- POSIX/Unix: `socketpair`, `fork`, `fcntl(O_NONBLOCK)`, `sendmsg/recvmsg` with `SCM_RIGHTS`, `select`, `kill`.
- GStreamer core + video/navigation APIs and elements:
- `uridecodebin`, `decodebin`, `ipcpipelinesink/src`, `ipcslavepipeline`, `multiqueue`, `videoconvert`, `audioconvert`, sink elements, `fakesink`.
- GLib main loop/signals/options.

**Integration role**
- Serves as a comprehensive reference example for `ipcpipeline` plugin behavior under real playback conditions.
- Bridges user interaction (keyboard/navigation events) with cross-process pipeline state/control.
- Exercises bus-message handling patterns relevant to buffering, state requests, latency, EOS, and diagnostics (`GST_DEBUG_BIN_TO_DOT_FILE_WITH_TS`).

**Risks / caveats**
- Frequent `exit(1)` on dynamic runtime failures (link/socket errors) can hard-abort process.
- File descriptor lifecycle is implicit; leaks/double-close risks are easy in adaptations.
- `pipe_reader()` polling every 10ms is simple but not optimal for scale/power.
- Dynamic pad naming assumption (`multiqueue` static pads `src_%u`) must match element behavior.
- Debug and control behavior depends on plugin availability and platform Unix semantics.

**Study notes**
- Good template for Unix FD passing + GStreamer dynamic graph construction.
- Key pattern: offload decode by intercepting `autoplug-select` and exposing pre-decoder pads.
- HLS resilience trick (`on_pad_unlinked` + caps-name matching) is a notable design detail to preserve stream-to-sink mapping across bitrate switches.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/ipcpipeline/ipcpipeline1.c`

**Purpose**
- Minimal introductory IPC pipeline sample: `videotestsrc` in master process, rendering in slave process via `ipcpipelinesink/src`.

**Important symbols / configuration**
- `start_source(fdin, fdout)`:
- Builds `videotestsrc(pattern=18,num-buffers=50) -> capsfilter(640x480) -> ipcpipelinesink`.
- `start_sink(fdin, fdout)`:
- Builds `ipcpipelinesrc -> navseek(seek-offset=1.0) -> autovideosink` inside `ipcslavepipeline`.
- `master_bus_msg()` handles ERROR/WARNING/ASYNC_DONE/EOS and dot graph dumps.
- `main()` creates one `socketpair`, sets non-blocking, forks, and initializes each side with separate `GST_DEBUG_FILE`.

**Dependencies**
- POSIX: `socketpair`, `fork`, `fcntl`, `kill`.
- GStreamer core/base and relevant elements: `videotestsrc`, `capsfilter`, `ipcpipelinesink/src`, `ipcslavepipeline`, `navseek`, `autovideosink`.

**Integration role**
- Baseline sanity-check example for the `ipcpipeline` elements and the synchronized master/slave state model.
- Simpler counterpart to `ipc-play.c`, useful for first-pass debugging and plugin validation.

**Risks / caveats**
- No slave bus watch/error loop handling in this file; diagnostics are master-centric.
- Uses fixed pattern/caps and short finite stream (`num-buffers=50`), so not representative of complex/long-lived media sessions.
- Like `ipc-play.c`, assumes Unix primitives and available plugin elements.

**Study notes**
- Best starting point before `ipc-play.c`.
- Demonstrates the core invariant: slave pipeline state follows master, so slave side omits explicit `set_state()`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/ipcpipeline/meson.build`

**Purpose**
- Conditional build script for IPC example binaries, gating on feature option and host capability.

**Important symbols / configuration**
- Feature gate: `get_option('ipcpipeline').disabled()` -> `subdir_done()`.
- Capability checks:
- Header: `sys/socket.h`.
- Functions: `kill`, `socketpair`, `fcntl`, `fork` via `cc.has_function`.
- Targets:
- `ipcpipeline1` (`ipcpipeline1.c`) with deps `[gst_dep, gstbase_dep]`.
- `ipc-play` (`ipc-play.c`) with deps `[gst_dep, gstbase_dep, gstvideo_dep]`.
- Common compile args: `gst_plugins_bad_args`; not installed (`install: false`).

**Dependencies**
- Meson compiler feature checks and GStreamer dependency objects from parent build context (`gst_dep`, `gstbase_dep`, `gstvideo_dep`, `configinc`).

**Integration role**
- Prevents building unsupported examples on non-Unix or restricted toolchains.
- Encodes extra dependency for navigation/video handling in `ipc-play`.

**Risks / caveats**
- Build is silently skipped when prerequisites fail; users may miss why examples are absent unless inspecting configuration logs.
- Capability checks are compile-time only; runtime plugin availability is not validated here.

**Study notes**
- Confirms these examples are test/demo artifacts (no install), not production-installed tools.
- Useful map of minimum platform APIs required by IPC examples.

