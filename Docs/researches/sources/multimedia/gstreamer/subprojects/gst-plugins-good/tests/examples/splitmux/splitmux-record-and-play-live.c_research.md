# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/splitmux/splitmux-record-and-play-live.c

Source group: `group-025097-23f6540dbdb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/splitmux/meson.build`
- **Purpose**: Registers four non-installed example executables for splitmux test/demo workflows.
- **Important symbols/config**:
  - Targets: `splitmuxsink-fragment-info`, `splitmuxsrc-extract`, `splitmuxsrc-add-fragment`, `splitmux-record-and-play-live`.
  - Shared build inputs: `dependencies: [gst_dep]`, `c_args: gst_plugins_good_args`, `include_directories: [configinc]`, `install: false`.
- **Dependencies**: GStreamer development dependency via `gst_dep`; project-wide plugin-good compile flags/includes.
- **Integration role**: Build glue only; enables local test/example binaries used to demonstrate splitmux sink/source metadata flows.
- **Risks**: Examples are not installed, so downstream packagers/users won’t see them unless they run from build tree.
- **Study notes**: This file defines the example set and confirms all examples are intended for developer/test usage, not production install.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/splitmux/splitmux-record-and-play-live.c`
- **Purpose**: Demonstrates live handoff from recording (`splitmuxsink`) to playback (`splitmuxsrc` via `playbin3`) as fragments close.
- **Important symbols/config**:
  - `State` struct coordinates pipelines, synchronization (`GMutex`, `GCond`), first-fragment bootstrap, fragment count.
  - Bus handlers: `record_message_handler`, `playback_message_handler`.
  - `setup_splitmuxsrc` handles `playbin3::source-setup` and injects initial fragment using `add-fragment`.
  - Recording pipeline (`gst_parse_launch`): `videotestsrc` + `audiotestsrc` encoded to MP4 fragments, `splitmuxsink name=sink`.
  - `splitmuxsink` properties: `location="%s/test%05d.mp4"`, `max-size-time=GST_SECOND`.
  - Message contract: listens for `"splitmuxsink-fragment-closed"`; extracts `location`, `fragment-offset`, `fragment-duration`.
- **Dependencies**: GLib main loop/thread primitives; GStreamer core + elements (`playbin3`, `splitmuxsink`, `splitmuxsrc`, encoders/parsers).
- **Integration role**: End-to-end example of producer/consumer fragment streaming without precomputed manifest file.
- **Risks**:
  - Potential leak: `file_pattern` from `g_strdup_printf` is not freed.
  - Error path dereferences `error->message` when `pipe == NULL || error != NULL`; fragile if `pipe==NULL` but `error==NULL`.
  - Tight coupling to element message schema and `add-fragment` signal success.
- **Study notes**: Key pattern is race avoidance: wait for `source-setup`, then seed first fragment before ongoing incremental `add-fragment` calls.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/splitmux/splitmuxsink-fragment-info.c`
- **Purpose**: Generates splitmux recording and exports fragment timeline metadata to CSV.
- **Important symbols/config**:
  - Global `loop`, `out_csv`.
  - `message_handler` listens for `"splitmuxsink-fragment-closed"` and writes `"location,offset,duration"` rows.
  - Same generator pipeline style as live example; `splitmuxsink` configured with `location` pattern and `max-size-time=GST_SECOND`.
- **Dependencies**: GStreamer bus/message API; stdio for CSV output; GLib main loop.
- **Integration role**: Producer-side metadata extractor; CSV output can feed `splitmuxsrc-add-fragment`.
- **Risks**:
  - `file_pattern` allocated but not freed.
  - Similar null-safety issue when printing `error->message` on parse-launch failure.
  - CSV format assumes filenames can be safely quoted with simple `"%s"` (no escaping logic beyond quotes in format).
- **Study notes**: This is the canonical source for fragment metadata when recording with `splitmuxsink`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/splitmux/splitmuxsrc-add-fragment.c`
- **Purpose**: Replays splitmux content by manually feeding fragment metadata (from CSV) to `splitmuxsrc` through `add-fragment`.
- **Important symbols/config**:
  - Globals: `loop`, `fragment_lines`.
  - `setup_splitmuxsrc` parses each CSV line via `sscanf("\"%m[^\"]\",...")`, then emits `add-fragment`.
  - Playback uses `playbin3` with `uri="splitmux://"` and `source-setup` hook.
- **Dependencies**: GStreamer `playbin3` + splitmux source support; GLib file I/O/string split; GNU `%m` `sscanf` extension.
- **Integration role**: Consumer-side manual manifest loader; complements `splitmuxsink-fragment-info`/`splitmuxsrc-extract`.
- **Risks**:
  - Portability concern: `%m` in `sscanf` is POSIX/GNU-specific, not strict ISO C.
  - `fragment_lines` from `g_strsplit` is never freed (`g_strfreev` missing).
  - Parsing is strict; malformed CSV line aborts playback.
- **Study notes**: Good reference for programmatic `add-fragment` usage and expected CSV schema.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/splitmux/splitmuxsrc-extract.c`
- **Purpose**: Scans splitmux files using `splitmuxsrc`, captures emitted fragment metadata, and writes CSV.
- **Important symbols/config**:
  - Globals: `loop`, `out_csv`, `num_fragments`.
  - `message_handler` captures `"splitmuxsrc-fragment-info"` fields (`location`, `fragment-offset`, `fragment-duration`).
  - Exits once pipeline reaches `GST_STATE_PLAYING` (after scan), printing scanned file count.
  - `on_pad_added` dynamically creates `fakesink` per pad to satisfy linking while focusing on metadata extraction.
  - `splitmuxsrc` configured via `location` glob argument.
- **Dependencies**: GStreamer dynamic pad handling; GLib main loop; stdio.
- **Integration role**: Source-side metadata extractor (existing files -> CSV), enabling round-trip workflows with `splitmuxsrc-add-fragment`.
- **Risks**:
  - No explicit handling for `GST_MESSAGE_ERROR`; failures may be less visible than other examples.
  - Dynamic sink creation per pad is simple but may obscure media-type-specific validation.
- **Study notes**: Demonstrates that `splitmuxsrc` can be used in “scan/index” mode by observing bus messages rather than full decode/playback.

