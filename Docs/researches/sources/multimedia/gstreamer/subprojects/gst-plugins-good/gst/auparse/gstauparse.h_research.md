# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/auparse/gstauparse.h

Source group: `group-024971-4ebd88a6cd5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/auparse/gstauparse.c`

- **Purpose:** Implements the `auparse` GStreamer element (`Codec/Demuxer/Audio`) that parses AU container headers and outputs timed audio buffers with negotiated caps.
- **Important symbols/configuration:**  
  `GST_ELEMENT_REGISTER_DEFINE(auparse, ...)`, sink caps `audio/x-au`, src caps union of `audio/x-raw`, `audio/x-alaw`, `audio/x-mulaw`, `audio/x-adpcm`; `AU_HEADER_SIZE=24`; core methods `gst_au_parse_chain`, `gst_au_parse_parse_header`, query/event handlers, `gst_au_parse_src_convert`.
- **Header parsing behavior:** Detects AU magic in BE/LE variants, reads `offset/size/encoding/samplerate/channels`, accepts sample rates `8000..192000` and channels `1..2`, maps AU encoding IDs to GStreamer formats (PCM/F32/F64, G.711 laws, selected ADPCM layouts), then flushes adapter to `offset` and sets src caps.
- **Dataflow/timing:** Uses `GstAdapter` to accumulate bytes; pushes frame-aligned buffers for known `sample_size`; computes `GST_BUFFER_OFFSET`, `TIMESTAMP`, `DURATION` via byte/default/time conversion; answers duration/position/seeking queries by converting from upstream byte domain.
- **Integration role:** Acts as a lightweight demux/parser between file/source elements and decoders/sinks; translates AU header semantics into standard caps and timeline metadata; forwards/rewrites segment and seek events.
- **Risks/edge cases:**  
  Seeks are converted TIME->BYTES but not obviously re-offset by AU header start before sending upstream, which can misaddress byte seeks for files with nontrivial header offsets.  
  Header flush uses declared `offset` after only requiring 24 bytes available; large annotation headers may require additional buffering logic.  
  `gst_au_parse_handle_seek` overwrites intermediate conversion status (`res`) and may hide first-conversion failure.  
  EOS check `if (!auparse->srcpad)` is likely ineffective as `srcpad` is always created in init.
- **Study notes:** Useful reference for parser patterns in GStreamer: adapter-based framing, caps negotiation only after enough header bytes, segment deferral (`need_segment`) until caps are known, and format conversion helper reuse across chain/query/seek paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/auparse/gstauparse.h`

- **Purpose:** Declares the `GstAuParse` element type, class macros, state fields, and plugin registration declaration.
- **Important symbols/configuration:**  
  Type macros (`GST_TYPE_AU_PARSE`, `GST_AU_PARSE`, etc.), `GstAuParse` struct fields: pads, `src_caps`, `GstAdapter`, `GstSegment`, `need_segment`, AU parse/runtime fields (`offset`, `buffer_offset`, `sample_size`, `encoding`, `samplerate`, `channels`), `GST_ELEMENT_REGISTER_DECLARE(auparse)`.
- **Dependencies:** `gst/gst.h` and `gst/base/gstadapter.h`; no direct codec deps here.
- **Integration role:** Defines shared contract between implementation and plugin loader/type system; field layout shows this element owns both parsing state and stream-position conversion state.
- **Risks:** Minimal in header itself; mutable shared fields (`sample_size`, `samplerate`, offsets) require lock discipline, which implementation partly enforces via `GST_OBJECT_LOCK` in conversions.
- **Study notes:** Good example of compact GObject/GStreamer element declaration with all runtime state in instance struct and no private struct indirection.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/auparse/meson.build`

- **Purpose:** Build-system definition for the `gstauparse` plugin library.
- **Important symbols/configuration:**  
  `auparse_sources = ['gstauparse.c']`, `auparse_headers = ['gstauparse.h']`, `plugin_sources += {'auparse': ...}` for docs/plugin metadata wiring, feature gate `get_option('auparse').disabled() -> subdir_done()`, shared library target `library('gstauparse', ...)`.
- **Dependencies:** Links against `gstaudio_dep` and `gstbase_dep`; includes `configinc`; uses common plugin args `gst_plugins_good_args`.
- **Integration role:** Registers this element’s source/header for plugin packaging and documentation indexing, installs produced shared object into `plugins_install_dir`, and appends it to global `plugins` list.
- **Risks:** Build is straightforward; primary operational risk is feature option disabling silently skipping this plugin in configured builds.
- **Study notes:** Demonstrates standard gst-plugins-good meson pattern: per-plugin source lists, optional build gate, and aggregation into top-level plugin collections.

