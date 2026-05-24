# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/gstgdpelements.h

Source group: `group-024457-bbefd0ff686a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/README`
- **Purpose**: Usage-oriented quick reference for GDP transport pipelines, especially replacing legacy `tcp{server,client}src/sink protocol=gdp` with explicit `gdppay`/`gdpdepay`.
- **Important symbols/configuration**: Shows `gdppay version=0.2` and client alternatives (`tcpclientsrc protocol=gdp` vs `tcpclientsrc ! gdpdepay`).
- **Dependencies**: GStreamer core plus transport (`tcpserversink`/`tcpclientsrc`) and codec/mux elements (`vorbisenc/dec`, `oggmux/demux`, `alsasink`).
- **Integration role**: Documents how GDP framing is inserted between media pipeline and byte-stream transport.
- **Risks**: Uses old-style examples (explicit `version=0.2`, `protocol=gdp`) that may differ from current preferred deployment patterns.
- **Study notes**: Good starting point for end-to-end sanity tests across raw/encoded/ogg packetization cases.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/dataprotocol.c`
- **Purpose**: Core GDP serializer/deserializer and validator for `GstBuffer`, `GstCaps`, and `GstEvent`.
- **Important symbols/configuration**:
  - Header layout via macros (`GST_DP_INIT_HEADER`, fixed `GST_DP_HEADER_LENGTH` fields written at fixed offsets).
  - Version handling: internal enum maps to protocol `0.2` and `1.0`.
  - CRC flags: optional header/payload CRC generation and validation.
  - Public API: `gst_dp_payload_*`, `gst_dp_*_from_packet`, `gst_dp_validate_*`.
- **Dependencies**: `gst/gst.h`, GDP public/private headers, GLib allocation/string helpers.
- **Integration role**: Shared protocol engine used by both `gdppay` and `gdpdepay`; isolates wire-format concerns from element state machines.
- **Risks**:
  - Strict fixed-size header offsets are fragile if format changes.
  - Version-specific event decoding divergence (`0.2` handles subset/custom payloads; `1.0` uses structure strings).
  - CRC only protects corruption, not malicious payload semantics.
- **Study notes**: Understand this file first for wire compatibility; then map how pay/depay call paths use these APIs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/dataprotocol.h`
- **Purpose**: Public GDP protocol API and constants.
- **Important symbols/configuration**:
  - `GST_DP_HEADER_LENGTH` (`62` bytes).
  - `GstDPHeaderFlag` (CRC bitmask options).
  - `GstDPPayloadType` (`BUFFER`, `CAPS`, events from offset `64`).
  - Serialize/deserialize/validate function declarations.
- **Dependencies**: Public GStreamer types (`GstBuffer`, `GstEvent`, `GstCaps`).
- **Integration role**: Contract between GDP protocol implementation and GDP elements (and any external GDP consumer).
- **Risks**: API exposes low-level byte-header interfaces; misuse without validation can cause decode failures.
- **Study notes**: Use as canonical API map while reading call sites in payloader/depayloader.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/dp-private.h`
- **Purpose**: Internal header-field accessor macros for GDP packet parsing.
- **Important symbols/configuration**: Offset macros like `GST_DP_HEADER_PAYLOAD_LENGTH(x)`, `GST_DP_HEADER_TIMESTAMP(x)`, CRC fields at bytes `58/60`.
- **Dependencies**: GStreamer endian read macros/types.
- **Integration role**: Shared private format definition consumed by `dataprotocol.c` (and conceptually any internal parser).
- **Risks**: Private ABI coupling; accidental offset drift breaks compatibility silently.
- **Study notes**: Keep alongside any protocol diagram; this is the authoritative byte-offset map in code.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/gstgdp.c`
- **Purpose**: Plugin entrypoint/registration for GDP elements.
- **Important symbols/configuration**: `plugin_init()` registers `gdpdepay` and `gdppay`; `GST_PLUGIN_DEFINE` metadata.
- **Dependencies**: GDP element declarations and GStreamer plugin macros.
- **Integration role**: Binds GDP functionality into plugin loader/runtime registry.
- **Risks**: Minimal logic; failures mostly limited to registration errors.
- **Study notes**: Useful for confirming element names and plugin identity (`gdp`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/gstgdpdepay.c`
- **Purpose**: `gdpdepay` element implementation; reconstructs caps/events/buffers from GDP byte stream.
- **Important symbols/configuration**:
  - Pads: sink `application/x-gdp`, src `ANY`.
  - Property: `ts-offset` adjusts outgoing PTS/DTS.
  - Stateful parser with adapter: `HEADER -> PAYLOAD -> {BUFFER|CAPS|EVENT}`.
  - Allocation negotiation via `gst_gdp_depay_decide_allocation()`.
- **Dependencies**: `GstAdapter`, dataprotocol APIs, core element/pad/event/flow APIs.
- **Integration role**: Stream ingress decoder, converting transport-friendly GDP back into normal GStreamer dataflow.
- **Risks**:
  - Requires caps packet before buffer; otherwise `NOT_NEGOTIATED`.
  - On `DISCONT`, parser resets and assumes next bytes begin valid header.
  - Event forwarding/filtering is selective (e.g., seek refused).
  - Allocation-query path must manage refs carefully.
- **Study notes**: The chain state machine is central; trace error labels to understand robustness behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/gstgdpdepay.h`
- **Purpose**: `GstGDPDepay` type/state definition.
- **Important symbols/configuration**:
  - `GstGDPDepayState` enum (`HEADER/PAYLOAD/BUFFER/CAPS/EVENT`).
  - Instance fields: adapter, cached header, payload metadata, `ts_offset`, allocator/allocation params.
- **Dependencies**: GStreamer core plus `gstadapter`.
- **Integration role**: Declares internal runtime state consumed by depay implementation.
- **Risks**: State correctness depends on transitions and lifecycle cleanup consistency.
- **Study notes**: Read with `gstgdpdepay.c` to map field mutation points.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/gstgdpelement.c`
- **Purpose**: One-time GDP subsystem initializer wrapper.
- **Important symbols/configuration**: `gdp_element_init()` uses `g_once_init_enter/leave` to call `gst_dp_init()` once.
- **Dependencies**: dataprotocol init and GLib one-time primitives.
- **Integration role**: Ensures debug category/protocol init is performed safely across element registration.
- **Risks**: Very low; mostly initialization-order concerns.
- **Study notes**: Explains why both element registrations can reference common init without duplication.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/gstgdpelements.h`
- **Purpose**: Shared GDP plugin declarations.
- **Important symbols/configuration**: `gdp_element_init()` declaration and `GST_ELEMENT_REGISTER_DECLARE` for `gdppay`/`gdpdepay`.
- **Dependencies**: GStreamer core headers/macros.
- **Integration role**: Common include glue between plugin entrypoint and element source files.
- **Risks**: Mostly compile-time linkage/declaration drift.
- **Study notes**: Small but important for registration plumbing readability.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/gstgdppay.c`
- **Purpose**: `gdppay` element implementation; serializes buffers/events/caps into GDP packets.
- **Important symbols/configuration**:
  - Pads: sink `ANY`, src `application/x-gdp`.
  - Properties: `crc-header` (default `TRUE`), `crc-payload` (default `FALSE`).
  - Maintains sticky-event/streamheader handling and pre-streamheader queue.
  - `gst_gdp_stamp_buffer()` tracks monotonic byte offsets.
- **Dependencies**: dataprotocol serializer APIs and core pad/event/caps machinery.
- **Integration role**: Stream egress encoder, making arbitrary media/control flow transportable over raw byte channels.
- **Risks**:
  - Strong reliance on sticky event ordering (`stream-start`, `segment`, `caps`) for streamheader correctness.
  - Seek explicitly refused on src event path.
  - Queue growth possible before streamheaders are finalized/sent.
  - CRC payload disabled by default trades integrity for CPU cost.
- **Study notes**: Focus on `gst_gdp_pay_sink_event()` + `gst_gdp_pay_reset_streamheader()` interplay; this governs negotiation and startup behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/gstgdppay.h`
- **Purpose**: `GstGDPPay` type/state declaration.
- **Important symbols/configuration**:
  - Flags tracking startup prerequisites: `have_streamstartid`, `have_caps`, `have_segment`.
  - Streamheader lifecycle fields: `reset_streamheader`, `sent_streamheader`, queued buffers.
  - CRC config cached as `GstDPHeaderFlag header_flag`.
- **Dependencies**: GStreamer core types.
- **Integration role**: Internal state container for payloader behavior and property effects.
- **Risks**: Incorrect state reset/ordering can cause negotiation or header-sync issues.
- **Study notes**: Read with `gst_gdp_pay_reset()` and state transitions in `gstgdppay.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gdp/meson.build`
- **Purpose**: Build-system definition for GDP plugin compilation and docs source listing.
- **Important symbols/configuration**:
  - Source/header lists for GDP module.
  - Feature gate: `if get_option('gdp').disabled() subdir_done()`.
  - Builds shared library plugin `gstgdp` with `gstbase_dep`, installs into `plugins_install_dir`.
- **Dependencies**: Meson options/config include dirs and GStreamer base dependency.
- **Integration role**: Controls whether GDP plugin is built and installed in gst-plugins-bad.
- **Risks**: Misconfigured option/dependency prevents plugin availability at runtime.
- **Study notes**: Confirms module boundary (`dataprotocol` + pay/depay + registration in one plugin artifact).

