# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegdemux/gstpesfilter.c

Source group: `group-024469-a25ff78fcc32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegdemux/gstmpegdefs.h`

- **Purpose:** Central constants/macros for MPEG-PS/TS parsing: start codes, PID/stream types, clock conversion, timestamp bit parsing, and internal flow return aliases.
- **Important symbols/config:**
  - Start codes (`ID_PS_*`, `PACKET_*`, `PICTURE_*`) drive parser dispatch.
  - Stream type IDs (`ST_*`) include standard MPEG + private/DVD/Blu-ray + internal pseudo-types (`>=0x100`).
  - Timebase (`CLOCK_BASE=9`, `CLOCK_FREQ=90000`) and conversion macros between MPEG ticks and GStreamer time.
  - `READ_TS` macro parses 33-bit PTS/DTS with marker-bit validation.
  - Internal flow codes: `GST_FLOW_NEED_MORE_DATA`, `GST_FLOW_LOST_SYNC`.
- **Dependencies:** Relies on GStreamer core types/macros (`guint64`, `gst_util_uint64_scale`, `GST_MSECOND`, flow enums).
- **Integration role:** Shared protocol vocabulary used by both demux and PES filter; keeps bitstream semantics consistent across files.
- **Risks:** Macro-heavy parsing (`READ_TS`) can be fragile if caller pointer/length checks are wrong; many private stream IDs are convention-based and may be misclassified for unusual files.
- **Study notes:** Keep this open while reading parser code; nearly every branch in `gstmpegdemux.c`/`gstpesfilter.c` maps directly to these constants.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegdemux/gstmpegdemux.c`

- **Purpose:** Main `mpegpsdemux` GStreamer element implementation: pad setup, PS/PES parsing loop, stream creation, timestamping, seeking, event/query handling.
- **Important symbols/config:**
  - Pull/push processing constants: `BLOCK_SZ`, scan sizes, `DURATION_SCAN_LIMIT`.
  - Property `ignore-scr` (since 1.18) to bypass SCR timing for broken files.
  - Pad templates for sink + dynamic source pads (`video_%02x`, `audio_%02x`, etc.).
  - Core state flows: `gst_ps_demux_chain`, `gst_ps_demux_loop`, `gst_ps_demux_parse_*`, `gst_ps_demux_scan_*`, `gst_ps_demux_handle_seek_*`.
  - Uses `GstFlowCombiner` to merge per-pad downstream flow returns.
- **Dependencies:** GStreamer core/base/tag/pbutils (`GstAdapter`, `GstSegment`, events/queries, codec-description tagging) and local `gstpesfilter`.
- **Integration role:**
  - Consumes PS bytes from sink, delegates PES extraction to `GstPESFilter`.
  - Maps stream IDs/types to dynamic pads and caps.
  - Maintains timeline via SCR/PTS/DTS and emits segments/gap events.
  - Supports pull-mode random access seeks by scanning SCR/PTS positions.
- **Risks:**
  - Complex sync-recovery and reverse-playback paths are error-prone.
  - Timestamp adjustment (`scr_adjust`, base-time alignment) can drift with malformed streams.
  - `gst_ps_demux_create_stream()` returns `FALSE` in pointer-return function (works as `NULL` but non-idiomatic).
  - Gap logic depends on heuristics (`gap_threshold`, buffer counters); possible under/over-gap signaling.
- **Study notes:** Read in order: init/reset → chain/resync → `parse_pack_start`/`parse_psm` → `data_cb` → seek/scan functions. This gives the cleanest mental model.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegdemux/gstmpegdemux.h`

- **Purpose:** Public/internal type definitions for demux element, stream objects, enums, and registration macros.
- **Important symbols/config:**
  - `GstPsStream` tracks per-output-pad runtime state (discont, last_ts, gap tracking, pending tags).
  - `GstPsDemux` holds parser state, adapters, SCR/PTS bookkeeping, segments, stream maps (`psm`), flow combiner.
  - Limits/constants: `GST_PS_DEMUX_MAX_STREAMS`, `GST_PS_DEMUX_MAX_PSM`, DVD stream limits.
- **Dependencies:** GStreamer (`gst.h`, `gstadapter.h`, `gstflowcombiner.h`) and local `gstpesfilter.h`.
- **Integration role:** Contract between demux implementation and plugin registration; data layout used throughout `gstmpegdemux.c`.
- **Risks:** Macro typo risk: `GST_IS_PS_DEMUX_CLASS(obj)` references `klass` instead of `obj` in macro body.
- **Study notes:** Track which fields are lifecycle-reset (`gst_ps_demux_reset`) vs persistent config (`ignore_scr`) to avoid misreading behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegdemux/gstpesfilter.c`

- **Purpose:** Reusable PES parser/state machine that slices payload from PS packets and extracts timing metadata (PTS/DTS).
- **Important symbols/config:**
  - State machine: `STATE_HEADER_PARSE` → `STATE_DATA_PUSH`/`STATE_DATA_SKIP`.
  - `gst_pes_filter_parse()` handles MPEG-1/2 PES headers, optional fields, bounded/unbounded packet logic.
  - Callback model: `data_cb` for payload delivery, `resync_cb` slot (currently not used by demux path).
  - `gather_pes` decides whole-packet accumulation before output.
- **Dependencies:** GStreamer adapter/buffer APIs and MPEG constants/macros from `gstmpegdefs.h`.
- **Integration role:** Demux’s low-level PES boundary detector and header parser; decouples packet parsing from stream/pad management.
- **Risks:**
  - Manual pointer arithmetic across many optional header fields has high boundary-check complexity.
  - Unbounded packet handling is guarded by start-code heuristics; malformed streams may force frequent lost-sync.
- **Study notes:** Compare `gst_pes_filter_parse()` with `gst_ps_demux_scan_ts()`; they implement similar PES header logic for different purposes (streaming vs random-access scanning).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegdemux/gstpesfilter.h`

- **Purpose:** PES filter API and struct definition.
- **Important symbols/config:**
  - Callback typedefs (`GstPESFilterData`, `GstPESFilterResync`).
  - Public state enum and runtime fields (`length`, `unbounded_packet`, `pts/dts`, flags).
  - API: init/uninit, set callbacks, push/process, flush/drain.
- **Dependencies:** GStreamer core and adapter.
- **Integration role:** Interface consumed by `gstmpegdemux.c`; can be reused by other MPEG demux paths needing PES framing.
- **Risks:** Struct is fully exposed; misuse by callers can violate invariants (state/length/flags coupling).
- **Study notes:** Treat `gst_pes_filter_process()` as the main driver in adapter-based pipelines; `gst_pes_filter_push()` is alternate direct-buffer entry.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegdemux/meson.build`

- **Purpose:** Build wiring for `gstmpegpsdemux` plugin library and doc source indexing.
- **Important symbols/config:**
  - Source set: `plugin.c`, `gstmpegdemux.c`, `gstpesfilter.c`.
  - Header/doc listing exported via `plugin_sources['mpegpsdemux']`.
  - Conditional feature gate: `if get_option('mpegdemux').disabled()`.
  - Library deps: `gstbase_dep`, `gsttag_dep`, `gstpbutils_dep`.
- **Dependencies:** Meson options/tooling and parent project variables (`gst_plugins_bad_args`, `plugins_install_dir`, etc.).
- **Integration role:** Connects this subdir into gst-plugins-bad build and installation pipeline.
- **Risks:** Minor naming typo (`gstmpedpsdemux` variable) is harmless but reduces readability.
- **Study notes:** If build/link issues occur, verify option `mpegdemux` and dependency availability first.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegdemux/plugin.c`

- **Purpose:** GStreamer plugin entry point for registering `mpegpsdemux` element.
- **Important symbols/config:**
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(mpegpsdemux, plugin)`.
  - `GST_PLUGIN_DEFINE` metadata: name `mpegpsdemux`, description `"MPEG-PS demuxer"`, version/package fields.
- **Dependencies:** `gstmpegdemux.h` registration declaration and GStreamer plugin macros.
- **Integration role:** Final glue so runtime plugin loader can discover and instantiate the demux element.
- **Risks:** Uses `GST_LICENSE_UNKNOWN` despite dual-license headers; metadata inconsistency may affect packaging/compliance checks.
- **Study notes:** Runtime discovery issues usually start here (plugin registration/metadata), not in parser logic.

