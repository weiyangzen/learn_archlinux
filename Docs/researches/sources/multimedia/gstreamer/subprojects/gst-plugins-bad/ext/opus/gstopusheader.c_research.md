# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opus/gstopusheader.c

Source group: `group-024307-3a284fb25e2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opus/gstopus.c`
- **Purpose:** Plugin entrypoint for the Opus parser plugin module; wires GStreamer plugin loading to element registration.
- **Important symbols/configuration:**
  - `plugin_init(GstPlugin *plugin)` calls `GST_ELEMENT_REGISTER(opusparse, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` declares plugin metadata (`name=opusparse`, description, license, package/origin, `VERSION`).
- **Dependencies:** `gstopusparse.h` and GStreamer plugin macros/types.
- **Integration role:** Minimal bootstrap layer that exposes the `opusparse` element to the GStreamer registry.
- **Risks:** Very low logic complexity; failures are mostly registration/build macro/config mismatches.
- **Study notes:** This file is mostly declarative; behavior lives in `gstopusparse.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opus/gstopusheader.c`
- **Purpose:** Helper routines to identify and validate Opus header packet types (`OpusHead`, `OpusTags`).
- **Important symbols/configuration:**
  - `gst_opus_header_is_header(...)`: generic magic-prefix check.
  - `gst_opus_header_is_id_header(...)`: validates minimum size, magic, version, channels, and channel mapping consistency.
  - `gst_opus_header_is_comment_header(...)`: checks `"OpusTags"` prefix.
- **Dependencies:** `gst/tag/tag.h`, `gst/base/gstbytewriter.h`, `gstopusheader.h`, `GstBuffer` map/memcmp APIs.
- **Integration role:** Used by parser to separate stream headers from audio packets and gate downstream caps/header handling.
- **Risks:**
  - Strict validation may reject malformed-but-playable streams.
  - Multiple early exits rely on correct map/unmap discipline (handled via `beach` label).
- **Study notes:** Validation tracks Opus header structure (incl. channel mapping family rules), so this is the key robustness gate before frame parsing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opus/gstopusheader.h`
- **Purpose:** Public/internal declarations for Opus header detection helpers.
- **Important symbols/configuration:**
  - Macro aliases:
    - `gst_opus_header_is_header -> gst_opusparse_header_is_header`
    - `gst_opus_header_is_id_header -> gst_opusparse_header_is_id_header`
    - `gst_opus_header_is_comment_header -> gst_opusparse_header_is_comment_header`
  - Function declarations for the three helpers.
- **Dependencies:** `gst/gst.h` for `GstBuffer`, `gboolean`, `guint`.
- **Integration role:** Shared interface between header parsing helpers and parser implementation.
- **Risks:** Macro renaming is non-obvious; could affect symbol naming expectations during maintenance/refactors.
- **Study notes:** Check call sites for whether they rely on macro-renamed identifiers (useful when grepping symbols).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opus/gstopusparse.c`
- **Purpose:** Core `opusparse` element implementation (`GstBaseParse` subclass) for packet boundary detection, header handling, timestamp/duration derivation, and caps setup.
- **Important symbols/configuration:**
  - Type/registration: `G_DEFINE_TYPE(GstOpusParse, ...)`, `GST_ELEMENT_REGISTER_DEFINE_CUSTOM(opusparse, ...)`.
  - Pad templates:
    - sink: `audio/x-opus`
    - src: `audio/x-opus, framed=(boolean)true`
  - Core methods:
    - lifecycle: `gst_opus_parse_start`, `gst_opus_parse_stop`
    - parsing: `gst_opus_parse_handle_frame`, `gst_opus_parse_parse_frame`
    - timing helper: `packet_duration_opus`
  - Constants: `MAX_PAYLOAD_BYTES 1500`.
- **Dependencies:**
  - External codec lib: `<opus.h>` (`opus_packet_parse`).
  - GStreamer subsystems: baseparse, audio, pbutils (`gst_codec_utils_opus_*`), tags.
  - Header helpers from `gstopusheader.h`.
- **Integration role:**
  - Consumes raw Opus packets, identifies/collects headers, creates/sets source caps (including synthesized header if needed), emits framed packets with timestamps/durations/offsets.
  - Registers MusicBrainz tags support in `opusparse_element_init`.
- **Risks:**
  - Mixed framing handling includes special “test vector framing” path; offset math is easy to regress.
  - Timestamp/offset semantics depend on `packet_duration_opus`; malformed TOC can produce zero duration.
  - Comment in code notes buffer mutation/copy pattern as technical debt (`FIXME`).
  - Header/caps fallback to canonical stereo when metadata unavailable may be inaccurate for some streams.
- **Study notes:**
  - `handle_frame` decides packet boundaries and skip behavior; this is first place to inspect for sync issues.
  - `parse_frame` owns header state machine (`got_headers`, `header_sent`) and final metadata on outgoing buffers.
  - `packet_duration_opus` includes explicit max 120 ms guard per packet.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opus/gstopusparse.h`
- **Purpose:** Type definition and state structure for `GstOpusParse`.
- **Important symbols/configuration:**
  - GObject type macros (`GST_TYPE_OPUS_PARSE`, cast/check helpers).
  - `struct _GstOpusParse` fields:
    - parser state: `got_headers`, `header_sent`
    - timing/state: `pre_skip`, `next_ts`
    - stored headers: `id_header`, `comment_header`
  - `GST_ELEMENT_REGISTER_DECLARE(opusparse)`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstbaseparse.h`.
- **Integration role:** Shared contract between parser implementation and registration/consumers in plugin code.
- **Risks:** Stateful fields must be reset correctly across start/stop; leaks/dangling buffers possible if lifecycle changes.
- **Study notes:** Header state and `next_ts` are the critical mutable fields to track in debugging.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opus/meson.build`
- **Purpose:** Build configuration for the Opus parser plugin library.
- **Important symbols/configuration:**
  - Source list: `gstopus.c`, `gstopusheader.c`, `gstopusparse.c`.
  - Header list and `doc_sources` aggregation into `plugin_sources['opusparse']`.
  - Dependency gate: `dependency('opus', version: '>= 0.9.4', required: get_option('opus'))`.
  - Library target: `library('gstopusparse', ...)` with install enabled to `plugins_install_dir`.
- **Dependencies:** GStreamer deps (`gstrtp_dep`, `gstpbutils_dep`, `gstaudio_dep`, `gsttag_dep`), `opus_dep`, `libm`, shared args (`gst_plugins_bad_args`, `noseh_link_args`).
- **Integration role:** Controls whether plugin is built at all (conditional on `opus` dep found) and ties it into plugin packaging/docs metadata.
- **Risks:**
  - Feature silently unavailable if `opus` dependency not found (expected but operationally important).
  - Dependency list includes RTP/pbutils/audio/tag; ABI/version mismatches can break build.
- **Study notes:** For build failures or missing element at runtime, first verify Meson option `opus` and `opus_dep.found()` path.

