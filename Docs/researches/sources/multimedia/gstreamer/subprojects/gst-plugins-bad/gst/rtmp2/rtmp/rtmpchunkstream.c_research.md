# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpchunkstream.c

Source group: `group-024491-ba98ee25931f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/amf.c`
- **Purpose:** Core AMF0 value model + parser + serializer used by RTMP command/data handling.
- **Important symbols/config:** `GstAmfNode` tagged union; `GstAmfType`; `MAX_RECURSION_DEPTH=16`; constructors/getters/setters; command helpers (`gst_amf_parse_command`, `gst_amf_serialize_command*`); debug dump helpers.
- **Dependencies/integration:** Uses GLib containers (`GBytes`, `GArray`, `GPtrArray`) and GStreamer debug/macros; consumed by `rtmpmessage.c` metadata checks and `rtmpconnection.c` command parsing/sending.
- **Risks:** Several AMF types are unimplemented (date, typed object, etc.); `parse_value()` recursion-depth early return does not decrement depth on overflow path; string parse paths overwrite default `empty_bytes` without unref (possible leak); ECMA array serializer writes fixed length `0` (already marked FIXME).
- **Study notes:** Trace end-to-end via `gst_amf_parse_command()` and `gst_amf_serialize_command_with_args()`; object parsing relies on AMF object-end marker (`0x00 0x00 0x09`) and treats empty field names as error.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/amf.h`
- **Purpose:** Public AMF API contract for node creation, mutation, traversal, parse/serialize, and command framing.
- **Important symbols/config:** `GstAmfType` enum values match AMF0 wire tags; opaque `GstAmfNode`; varargs command serializer marked `G_GNUC_NULL_TERMINATED`.
- **Dependencies/integration:** Included by connection/message/client layers; defines memory ownership expectations (e.g., `new_take_string`, `append_take_field`).
- **Risks:** API exposes many AMF type constants but implementation supports only subset; callers can assume broader support than runtime actually provides.
- **Study notes:** Keep ownership model straight: `*_take_*` transfers ownership, `get_string` allocates copy, `peek_string` borrows.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpchunkstream.c`
- **Purpose:** RTMP chunk stream state machine for chunk header parse/serialize, payload assembly, and message fragmentation/reassembly.
- **Important symbols/config:** Header type selection (`CHUNK_TYPE_0..3`), chunk stream ID encoding rules, `chunk_header_sizes`, extended timestamp handling, per-stream state (`buffer/meta/offset/bytes/map`).
- **Dependencies/integration:** Depends on `GstRtmpMeta` from `rtmpmessage`; called by `rtmpconnection.c` read/write paths for all network framing.
- **Risks:** Timestamp regression/overflow paths are complex and can mask peer bugs; extended timestamp type-3 mismatch is tolerated with heuristic; incoming `meta->size` drives allocation directly (large payload memory pressure).
- **Study notes:** For parsing flow: `parse_id` → `parse_header` → `parse_payload` → `wrote_payload` → `parse_finish`; for sending: `serialize_start` then repeated `serialize_next` with type-3 continuations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpchunkstream.h`
- **Purpose:** Public interface for chunk stream parsing/serialization and chunk-stream pool management.
- **Important symbols/config:** `GST_RTMP_CHUNK_STREAM_PROTOCOL=2` (control/user-control stream); opaque `GstRtmpChunkStream(s)`.
- **Dependencies/integration:** Used primarily by `rtmpconnection.c` and message helpers.
- **Risks:** API is stateful and call-order-sensitive; misuse (skipping `wrote_payload`/`parse_finish`) can desync stream state.
- **Study notes:** Treat each `GstRtmpChunkStream` as persistent per RTMP chunk stream ID, not per message.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpclient.c`
- **Purpose:** High-level async client workflow: socket connect, optional TLS, RTMP handshake, connect/auth, create stream, publish/play, stop commands.
- **Important symbols/config:** `GTask`-based orchestration; auth modes (`NONE/AUTO/ADOBE/LLNW`); connect arg parser for `conn=` tokens; codec capability constants matching libavformat/librtmp behavior.
- **Dependencies/integration:** Builds on `rtmphandshake`, `rtmpconnection`, `amf`; sends commands via connection transaction callbacks; exposes app-level API via `rtmpclient.h`.
- **Risks:** Auth and query parsing is string/regex-driven and brittle to server format variance; extra connect arg object tokens (`O`, named fields) intentionally unsupported; TEA/MD5 auth code is legacy-compat logic with weak validation.
- **Study notes:** Main success path: `gst_rtmp_client_connect_async` → `socket_connect` → `handshake_done` → `send_connect` → `send_connect_done` (possibly re-auth reconnect) → `send_secure_token_response`; stream start path: `send_create_stream` → `create_stream_done` → `send_publish_or_play` → `onStatus`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpclient.h`
- **Purpose:** Public client API/types for RTMP/RTMPS schemes, auth modes, stop-command flags, location struct, and async connect/start/stop calls.
- **Important symbols/config:** `GstRtmpLocation` carries endpoint/auth/tls/flash/version/publish knobs; default stop-command macro includes `FCUnpublish|deleteStream`.
- **Dependencies/integration:** Application-facing header; binds to `GstRtmpConnection` operations and async finish routines.
- **Risks:** API surface includes many optional fields that must be coherent (scheme/port/credentials/authmod), otherwise runtime errors are late.
- **Study notes:** `extra_connect_args` is explicitly for librtmp-style compatibility and may fail parsing with dedicated `GST_RTMP_CONN_PARSING_ERROR` domain.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpconnection.c`
- **Purpose:** Core RTMP connection engine (GObject) handling async socket I/O, chunk framing, protocol/user-control processing, command transactions, and stats.
- **Important symbols/config:** Input/read loop (`READ_SIZE=8192`, incremental needed-bytes); output queue with serialized writes; transaction and expected-command registries; protocol control apply-after-write (`out_chunk_size_pending`, `out_window_ack_size_pending`).
- **Dependencies/integration:** Central glue for `rtmpchunkstream`, `rtmpmessage`, `amf`, `rtmputils`; used by client layer and media pipeline handlers.
- **Risks:** Strong thread-affinity assumptions (`thread` checks in send/close paths); unimplemented protocol cases (abort handling, server commands expecting reply); command callback cancellation behavior can surface opaque `reason` strings.
- **Study notes:** Read path is deterministic: parse chunk ID/header/payload, assemble full message, then dispatch by message class; write path queues message, serializes to chunks, writes atomically per queued buffer, then applies pending protocol state.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpconnection.h`
- **Purpose:** Public connection API for queueing/sending RTMP messages and commands, callbacks, protocol controls, and stats.
- **Important symbols/config:** Chunk/window defaults and bounds; callback typedefs; send-command APIs (varargs and array form).
- **Dependencies/integration:** Consumed by `rtmpclient` and likely source/sink elements.
- **Risks:** Header declares `gst_rtmp_connection_queue_bytes()` but this implementation excerpt does not define it; potential API/impl drift to verify in full tree.
- **Study notes:** Prefer `send_command_with_args` in callsites already holding argument arrays to avoid varargs termination mistakes.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmphandshake.c`
- **Purpose:** Implements client-side simple RTMP handshake (C0/C1 write, S0/S1/S2 read/validate, C2 write) with async GIO flow.
- **Important symbols/config:** Fixed handshake sizes (`P1/P2=1536`), random payload generation, `strict` mode for S2 random validation.
- **Dependencies/integration:** Uses rtmputils async helpers; invoked by `rtmpclient.c` before creating `GstRtmpConnection`.
- **Risks:** Only simple handshake version path shown (no complex digest handshake fallback); strict mode may reject servers that deviate but still work in practice.
- **Study notes:** Validation checks only S2 echo of C1 random bytes; non-strict mode logs warning and proceeds.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmphandshake.h`
- **Purpose:** Public async handshake entry/finish API.
- **Important symbols/config:** `strict` parameter controls mismatch tolerance.
- **Dependencies/integration:** Thin interface used directly by client connect sequence.
- **Risks:** Caller must ensure stream lifetime/cancellable management across async callbacks.
- **Study notes:** Failure propagates as normal `GError` through `*_finish`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpmessage.c`
- **Purpose:** RTMP message/meta primitives: message type helpers, custom `GstMeta` for RTMP headers, protocol/user-control parse/build, metadata detection.
- **Important symbols/config:** `GstRtmpMeta` registration and transform copy; protocol control/user control parser size checks; convenience constructors for wrapped payloads.
- **Dependencies/integration:** Used across chunk/connection/client stack; AMF parser used for metadata name detection.
- **Risks:** Parsers accept overlength payloads with warnings (not hard fail); metadata check parses only first AMF node and assumes AMF0 `onMetaData`.
- **Study notes:** `gst_rtmp_message_is_protocol_control/user_control` also enforces expected chunk/message stream IDs semantically (warn-only).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmpmessage.h`
- **Purpose:** Public definitions for RTMP message types, user-control types, `GstRtmpMeta`, parse/build APIs.
- **Important symbols/config:** `GST_RTMP_MAXIMUM_MESSAGE_SIZE=0xFFFFFF`; enum values mirror RTMP spec message IDs; inline `gst_buffer_get_rtmp_meta`.
- **Dependencies/integration:** Fundamental type header included by most RTMP modules.
- **Risks:** Enum contains AMF3/shared-object types but handling elsewhere may be partial; callers must not assume all types are fully supported.
- **Study notes:** `GstRtmpMeta` fields are transport-level (chunk stream, message stream, delta timestamp, size, type), not codec-level metadata.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmputils.c`
- **Purpose:** Shared utility layer for byte-array ops, async read/write helpers, escaped-string printing for logs, and FLV tag header parsing.
- **Important symbols/config:** GTask wrappers for full read/write semantics; `WriteAllBufferData` maps/unmaps GstBuffer safely across async completion; ASCII escape tables for robust debug dumping.
- **Dependencies/integration:** Used by handshake/connection/AMF debug paths; FLV parser used by aggregate message unpacking in connection layer.
- **Risks:** Utilities are low-level; caller misuse of async lifetimes or cancellation can still leak logic state though helper cleanup is solid.
- **Study notes:** `gst_rtmp_flv_tag_parse_header` is intentionally minimal and trusts caller for full payload bounds beyond header checks.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/rtmp/rtmputils.h`
- **Purpose:** Public utility API declarations and `GstRtmpFlvTagHeader` struct contract.
- **Important symbols/config:** `GST_RTMP_FLV_TAG_HEADER_SIZE=11`; async helper signatures and escaped-string helper exposed broadly.
- **Dependencies/integration:** Common include for handshake/connection/message modules.
- **Risks:** Headers expose generic helpers; behavior details (ownership, cancellation semantics) must be learned from implementation.
- **Study notes:** For aggregate-message work, pair `gst_rtmp_flv_tag_parse_header()` with strict remaining-size checks as done in `rtmpconnection.c`.

