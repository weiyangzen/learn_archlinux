# Research: sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/gst-play/gst-play-kb.h

Source group: `group-024025-b662233ec34c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gst-play-kb.c`
**Purpose**
Implements terminal keyboard input plumbing for `gst-play` on Unix: switches stdin to non-canonical mode, reads key bytes asynchronously, and forwards them to a callback.

**Important Symbols / Configuration**
- `gst_play_kb_set_key_handler(GstPlayKbFunc, gpointer)`: main API to enable/disable keyboard handling.
- Unix-only static state:
  - `term_settings`, `term_settings_saved` for tty restore.
  - `kb_callback`, `kb_callback_data` for dispatch.
  - `io_watch_id` for GLib source lifetime.
- `gst_play_kb_io_cb(...)`: `GIOChannel` watch callback, reads up to 15 bytes and calls `kb_callback`.
- `#ifdef G_OS_UNIX`: non-Unix path is a stub returning `FALSE`.

**Dependencies**
- GLib I/O main-loop APIs (`GIOChannel`, `g_io_add_watch_full`, source removal).
- POSIX tty APIs (`isatty`, `termios`, `tcgetattr`, `tcsetattr`).
- GStreamer logging macros for diagnostics.

**Integration Role**
Provides interactive input backend used by `gst-play.c` (`keyboard_cb`) when `--interactive` is enabled.

**Risks**
- Explicitly not thread-safe; relies on single-main-loop usage.
- Terminal restore depends on normal process exit path (`atexit` in caller); abnormal exit can leave terminal altered.
- Reads arbitrary byte chunks; multi-byte escape handling depends on caller parsing raw strings.
- Non-Unix platforms have no implementation.

**Study Notes**
Focus on how raw tty mode + nonblocking GLib watch enables key handling without blocking playback loop.

---

## `gst-play-kb.h`
**Purpose**
Public header for keyboard helper module used by `gst-play`.

**Important Symbols / Configuration**
- Arrow key escape sequence macros:
  - `GST_PLAY_KB_ARROW_UP/DOWN/RIGHT/LEFT`
- Callback type:
  - `typedef void (*GstPlayKbFunc)(const gchar *kb_input, gpointer user_data);`
- API:
  - `gboolean gst_play_kb_set_key_handler(...)`

**Dependencies**
- `glib.h` types/macros.

**Integration Role**
Defines minimal contract between playback app (`gst-play.c`) and tty keyboard backend (`gst-play-kb.c`).

**Risks**
- Escape sequence constants are terminal-dependent assumptions (works for typical ANSI terminals).
- Interface passes raw byte string; consumer must handle partial/combined sequences robustly.

**Study Notes**
Header is intentionally small; behavior details (tty mode, IO watch lifecycle) are entirely in `.c`.

---

## `gst-play.c`
**Purpose**
CLI media player example built on `gst/play/play.h`: playlist assembly, playback control, signal handling, stream/tag introspection, and optional interactive keyboard control.

**Important Symbols / Configuration**
- `Player` struct: owns playlist (`uris`, index), `GstPlay*`, signal adapter, desired state, repeat flag, and `GMainLoop`.
- Playback flow:
  - `play_new` → configure player + signal adapter.
  - `do_play` + `g_main_loop_run`.
  - `play_next`/`play_prev`/`play_uri`.
- Signal callbacks:
  - `end_of_stream_cb`, `error_cb`, `position_updated_cb`, `state_changed_cb`, `buffering_cb`, `media_info_cb`.
- Metadata/stream printing helpers:
  - `print_*_info`, `print_all_*`, `print_one_tag`, `print_current_tracks`.
- Interactive controls:
  - `keyboard_cb` maps keys to pause/resume, seek, volume, track info dump, quit, next/prev.
- CLI options:
  - `--version`, `--shuffle`, `--interactive`, `--volume`, `--playlist`, `--loop`.
- Constants:
  - `VOLUME_STEPS 20` for quantized volume changes.

**Dependencies**
- GStreamer core + Play library (`gst/play/play.h`).
- GLib main loop, option parsing, containers (`GPtrArray`, `GList`, `GOptionContext`), filesystem helpers.
- Local keyboard helper module (`gst-play-kb.h`).
- C stdlib/math (`round`).

**Integration Role**
Main executable entrypoint coordinating:
1. input normalization (filenames/URIs/directories/playlist file),
2. player runtime and event loop,
3. optional terminal interaction layer.

**Risks**
- `media_info_cb` uses `static int once`; prints media info only once for process lifetime, not per track.
- `add_to_playlist` recursively traverses directories without filtering/sorting; can include non-media files and deep trees.
- `shuffle_uris` is simple swap-based randomization; acceptable but not a strict Fisher-Yates implementation style.
- `position_updated_cb` repeatedly queries `"duration"` property and prints with carriage return; terminal output can be noisy.
- `play_reset` is empty placeholder, so no per-track state reset beyond current behavior.
- Interactive path depends on tty availability and Unix implementation in helper module.

**Study Notes**
Key architectural point: uses `GstPlaySignalAdapter` bound to the same `GMainContext` as its loop, simplifying async event handling in a CLI app.

---

## `meson.build`
**Purpose**
Defines build target for `gst-play` example executable.

**Important Symbols / Configuration**
- `executable('gst-play', [...])` sources:
  - `gst-play.c`, `gst-play-kb.c`, `gst-play-kb.h`
- Dependencies:
  - `gst_dep`
  - `dependency('gstreamer-play-1.0')`
  - `m_dep` (math library)

**Dependencies**
Meson build system + GStreamer development packages.

**Integration Role**
Connects app sources to required link dependencies so this sample can build in gst-examples tree.

**Risks**
- Assumes upstream build defines `gst_dep` and `m_dep`; this file is not standalone.
- Platform variance: keyboard source compiles with stubs on non-Unix, so feature parity differs by OS.

**Study Notes**
Useful as a minimal example of linking against `gstreamer-play-1.0` plus common gst base deps.

