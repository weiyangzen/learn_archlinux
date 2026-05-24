# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/key-handler.c

Source group: `group-024645-b757542cee39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/key-handler.c`

- **Purpose**: Cross-platform helper to capture keyboard input for example apps and normalize arrow keys plus ASCII input into a callback API.
- **Important symbols/config**:
  - `set_key_handler()`, `unset_key_handler()`: singleton lifecycle (`_handler` global).
  - `KeyInputCallbackData`, `handler_source_func()`: Windows path marshals key events onto GLib main context thread.
  - `KB_ARROW_*` mapping from native key codes/escape sequences.
  - Linux switches terminal to non-canonical/no-echo mode (`termios`), nonblocking (`VMIN=0`, `VTIME=0`), then restores settings on teardown.
- **Dependencies**:
  - GLib (`GThread`, `GSource`, `GIOChannel`, `g_main_context_invoke_full`).
  - Windows API (`WaitForMultipleObjects`, `PeekConsoleInput`, `ReadConsoleInput`, `CreateEvent`) under `G_OS_WIN32`.
  - POSIX terminal I/O (`termios`, `unistd`, `stdio`) on non-Windows.
- **Integration role**: Reusable utility for interactive test/examples; decouples key polling from app logic by emitting normalized key events via callback.
- **Risks**:
  - Global singleton prevents multiple independent handlers.
  - Linux path compares full escape strings from a single read; partial reads or extra bytes may mis-detect arrows.
  - Windows path relies on console handle semantics; failure paths mostly log/return without recovery.
  - Callback lifetime/thread assumptions depend on caller correctness.
- **Study notes**:
  - Compare this utility with any in-tree users to see expected key semantics (`is_ascii` behavior).
  - If extending keys, update both Win32 virtual-key switch and Linux escape-sequence parsing in lockstep.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/key-handler.h`

- **Purpose**: Public interface for the key-handler utility.
- **Important symbols/config**:
  - `VirtualKeyValue` enum (`KB_ARROW_UP/DOWN/LEFT/RIGHT`).
  - `KeyInputCallback(gchar input, gboolean is_ascii, gpointer user_data)`.
  - API: `set_key_handler()`, `unset_key_handler()`.
- **Dependencies**: `gst/gst.h` (pulls GLib/GStreamer types/macros), `G_BEGIN_DECLS` for C++ compatibility.
- **Integration role**: Contract used by example programs; keeps platform-specific implementation hidden in `key-handler.c`.
- **Risks**:
  - `gchar` + `is_ascii` is compact but limited for non-ASCII/UTF input.
  - Enum starts at `0`, so consumers must not confuse enum values with literal character codes.
- **Study notes**:
  - Verify all consumers treat `is_ascii == FALSE` as virtual-key domain only.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/meson.build`

- **Purpose**: Builds example subtree targets and defines standalone `playout` example executable.
- **Important symbols/config**:
  - `subdir(...)` entries enumerate many example categories (cuda, d3d11, vulkan, webrtc, etc.).
  - `subdir('opencv', if_found: opencv_dep)` is conditional.
  - `executable('playout', 'playout.c', install: true, dependencies: [gstbase_dep, gstvideo_dep], c_args: ['-DGST_USE_UNSTABLE_API'])`.
- **Dependencies**: Meson project variables (`gstbase_dep`, `gstvideo_dep`, `opencv_dep`) must be defined by parent build scripts.
- **Integration role**: Hooks this example into gst-plugins-bad test/examples build/install flow.
- **Risks**:
  - `GST_USE_UNSTABLE_API` implies reliance on APIs that may change.
  - Install-enabled example may ship into user PATH depending on packaging policy.
- **Study notes**:
  - Check parent Meson files for option gating of examples and install behavior in distro builds.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/playout.c`

- **Purpose**: Demonstration app for sequential, near-seamless playout of multiple A/V (or V-only) files using `compositor` + `audiomixer`, with runtime pad-probe orchestration.
- **Important symbols/config**:
  - Output config macros: `OUTPUT_VIDEO_WIDTH/HEIGHT`, `RAW_VIDEO_CAPS_STR`, `RAW_AUDIO_CAPS_STR`.
  - State machines:
    - `PlayoutAppState` (`READY/PLAYING/EOS`).
    - `PlayoutItemState` (`NEW` through `EOS`, including `FIRST_VBUFFER`, `AGGREGATING`).
  - Core structs:
    - `PlayoutApp`: queue, pipeline, mixers/sinks, `elapsed_duration`.
    - `PlayoutItem`: decoder bin, ghost pads, probe IDs, running-time tracking.
  - Key flow:
    - Build pipeline with compositor/capsfilter/video sink (`playout_app_new`).
    - Per-item `uridecodebin` pad handling (`playout_item_new_pad`), add converters/queues, ghost pads.
    - Prepare/activate transitions (`playout_app_prepare_item`, `playout_app_activate_item`).
    - EOS/probe-driven handoff (`playout_item_pad_probe_event`, `playout_item_pad_probe_video_pad_eos_on_buffer`).
    - Optional forced early switch (`--switch-after`, `playout_app_activate_next_item_early`).
- **Dependencies**:
  - GStreamer core/video APIs (`gst/gst.h`, `gst/video/gstvideosink.h`).
  - GLib main loop, options parsing, pointer arrays, mutexes.
  - Plugins expected at runtime: `uridecodebin`, `compositor`, `audiomixer`, converters/resamplers, auto sinks.
- **Integration role**: Reference implementation for advanced pad-probe sequencing and dynamic mixer pad management; useful for testing stitching behavior and timing edge cases.
- **Risks**:
  - Explicit FIXME: EOS handling lacks locking when audio/video pads EOS simultaneously.
  - Several element/pad link operations assume success without full error checks.
  - Architecture explicitly does not support mixed A/V and V-only playlists reliably once audio branch exists.
  - Timed delayed cleanup (`g_timeout_add(500/600ms)`) is heuristic and may be fragile on slow pipelines.
  - Queue/index mutation occurs across callbacks; partial locking may still permit subtle races.
- **Study notes**:
  - Focus on EOS transition logic first; that is the correctness-critical section.
  - Track `elapsed_duration` and pad offsets to understand glitch minimization strategy.
  - Compare normal switch vs early switch paths to see how audio-leading EOS is enforced.

