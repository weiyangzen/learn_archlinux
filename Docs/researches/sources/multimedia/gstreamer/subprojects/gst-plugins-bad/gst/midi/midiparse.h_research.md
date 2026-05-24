# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/midi/midiparse.h

Source group: `group-024468-57e30c622e8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/midi/meson.build`
- **Purpose**: Builds and installs the `gstmidi` plugin library for `gst-plugins-bad`, and wires source/header paths into plugin-doc metadata (`plugin_sources['midi']`).
- **Important symbols/config**
  - `midi_sources`: `midi.c`, `midiparse.c`
  - `midi_headers`: `midiparse.h`
  - Feature gate: `if get_option('midi').disabled() subdir_done()`
  - Target: `library('gstmidi', ..., install_dir : plugins_install_dir)`
- **Dependencies**
  - Build deps: `gstbase_dep`, `gsttag_dep`, `libm`
  - Include dirs: `configinc`, `libsinc`
  - Shared compile args via `gst_plugins_bad_args`
- **Integration role**: Registers this directory as one plugin unit in the larger `gst-plugins-bad` Meson build (`plugins += [gstmidi]`), so runtime discovery can load `midi` elements.
- **Risks**
  - Hard dependency on `gsttag_dep` even if parsing path may use little/no tag functionality.
  - If `midi` option is off, all element registration disappears silently (expected but important for downstream packaging/tests).
- **Study notes**
  - Confirm where `option('midi')` is defined and defaulted.
  - Check whether doc tooling relies on `plugin_sources` being pathsep-joined strings (non-obvious format contract).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/midi/midi.c`
- **Purpose**: Plugin entrypoint; sets i18n domain and registers the `midiparse` element with GStreamer.
- **Important symbols/config**
  - `plugin_init(GstPlugin*)` calls `GST_ELEMENT_REGISTER(midiparse, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` declares plugin metadata: name `midi`, description `"Parse MIDI files"`, version/license/package/origin macros.
  - `ENABLE_NLS` block binds gettext domain to `LOCALEDIR`.
- **Dependencies**
  - GStreamer core/plugin API and tags headers.
  - GLib i18n APIs (`bindtextdomain`, codeset setup).
- **Integration role**: This file is the bridge from shared object load to element factory registration; without it, `midiparse` type exists but is not exposed as plugin element.
- **Risks**
  - Registration failure returns `FALSE` and plugin won’t load; no fallback path.
  - i18n macros (`GETTEXT_PACKAGE`, `LOCALEDIR`) must be correctly generated in build config.
- **Study notes**
  - Verify runtime plugin name (`midi`) vs element factory name (`midiparse`) in gst-inspect outputs.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/midi/midiparse.c`
- **Purpose**: Implements `midiparse`, a parser/demux-style element converting MIDI file streams (`audio/midi`, `audio/riff-midi`) into timestamped MIDI event buffers (`audio/x-midi-event`).
- **Important symbols/config**
  - Type/registration: `G_DEFINE_TYPE(GstMidiParse, ...)`, `GST_ELEMENT_REGISTER_DEFINE(midiparse, ...)`.
  - Pads:
    - Sink caps: `"audio/midi; audio/riff-midi"`
    - Src caps: `"audio/x-midi-event"`
  - Internal state machine: `GST_MIDI_PARSE_STATE_LOAD -> PARSE -> PLAY`
  - Core parsing helpers: `parse_MThd`, `parse_MTrk`, `parse_varlen`, `handle_next_event`, `find_midi_chunk`
  - Tempo mapping:
    - `TempoSet { pulse, tempo, duration }`
    - `save_tempo`, `get_duration` over `GSequence` ordered by pulse.
  - Scheduling/streaming:
    - Supports push and pull activation (`gst_midi_parse_activate`, `gst_midi_parse_activatemode`)
    - Uses task loop `gst_midi_parse_loop`
    - Handles seek on src events (`gst_midi_parse_perform_seek`)
- **Dependencies**
  - GStreamer core (`GstElement`, pads/events/segment/queries/tasks)
  - `gst/base/gstadapter` for buffering whole input
  - GLib containers (`GList`, `GSequence`) and utilities
- **Integration role**
  - Buffers entire song, parses header/tracks, computes duration/timing, then emits MIDI events with PTS/DTS.
  - Emits periodic `0xF9` tick events every 10ms to advance downstream timing between actual MIDI events.
  - Downstream expected to be a renderer/synth (e.g., `fluiddec`).
- **Risks**
  - **Memory growth**: full-song buffering in adapter + copied `midiparse->data`; large MIDI files scale linearly in RAM.
  - **Seek behavior**: seek logic resets to pulse 0 regardless of requested target; relies on clipping/segment handling rather than true random-access parse.
  - **Format limits**: rejects MIDI format 2 and SMPTE division (`division & 0x8000`), so valid but unsupported files fail.
  - **Robustness edge cases**:
    - Heavy reliance on manual offset arithmetic; malformed data paths return `GST_FLOW_ERROR`.
    - `track->running_status` handling may fail hard on ambiguous status/data byte sequences.
  - **Behavioral coupling**: injected `0xF9` timing ticks may surprise downstream components expecting only source MIDI events.
- **Study notes**
  - Validate event semantics of emitted `audio/x-midi-event` buffers (first byte status/event, remainder payload) against downstream element expectations.
  - Review whether full pre-parse is required for duration/tempo correctness or could be streamed incrementally.
  - Confirm if tempo changes from multiple tracks are intentionally merged globally by pulse order.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/midi/midiparse.h`
- **Purpose**: Declares `GstMidiParse` type, class, state enum, and instance fields used by `midiparse.c`.
- **Important symbols/config**
  - GObject/GStreamer type macros (`GST_TYPE_MIDI_PARSE`, casts/checks).
  - `GstMidiParseState` enum (`LOAD`, `PARSE`, `PLAY`).
  - `GstMidiParse` struct fields for pads, stream IDs/group IDs, parser state, track metadata, adapter/data storage, output segment/seqnum/discont, tempo list.
  - Registration declarations: `gst_midi_parse_get_type`, `GST_ELEMENT_REGISTER_DECLARE(midiparse)`.
- **Dependencies**
  - `gst/gst.h`, `gst/base/gstadapter.h`, GLib/GStreamer types.
- **Integration role**: Shared ABI contract for the element implementation and plugin registration macro usage.
- **Risks**
  - Uses `#include <midiparse.h>` inside the same header; unusual self-include style (guard prevents recursion, but include path resolution assumptions could be fragile/confusing).
  - Public struct exposes many mutable internals; reduces encapsulation flexibility.
- **Study notes**
  - Check whether `midiparse.h` is meant to be private-only (likely under plugin source tree) versus installed API.
  - Track field ownership/lifecycle (`tracks`, `tempo_list`, `data`, `adapter`) is managed in `.c`; verify reset/finalize paths stay consistent with future edits.

