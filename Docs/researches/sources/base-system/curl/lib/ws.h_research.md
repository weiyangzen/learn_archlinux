# Research: sources/base-system/curl/lib/ws.h

Source group: `group-001347-c9bb8fe82930`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/lib/ws.c`

**Purpose**
- Implements libcurl’s WebSocket protocol handling on top of HTTP/1.1 upgrade:
  - Handshake request setup (`Curl_ws_request`)
  - Post-101 transition/setup (`Curl_ws_accept`)
  - Frame decode for inbound data (`ws_decoder`, `ws_dec_*`, `curl_ws_recv`)
  - Frame encode/masking for outbound data (`ws_encoder`, `ws_enc_*`, `curl_ws_send`)
  - Optional raw mode passthrough vs framed mode behavior

**Important symbols / configuration**
- RFC6455 bit/opcode constants: `WSBIT_*`, control max `WS_MAX_CNTRL_LEN=125`.
- Core state structs:
  - `ws_decoder`: header/payload state machine with fragmentation continuity tracking.
  - `ws_encoder`: frame header/mask/payload remaining; tracks continuation fragments.
  - `websocket`: per-connection buffers + encoder/decoder + last recv metadata + pending control frame.
- Buffer sizing knobs:
  - Defaults: `WS_CHUNK_SIZE=65535`, `WS_CHUNK_COUNT=2`.
  - Debug env overrides: `CURL_WS_CHUNK_SIZE`, `CURL_WS_FORCE_ZERO_MASK`, `CURL_WS_CHUNK_EAGAIN`.
- Public API entry points here:
  - `curl_ws_recv`, `curl_ws_send`, `curl_ws_meta`, `curl_ws_start_frame`.
- Compile-time guard: full implementation excluded when `CURL_DISABLE_WEBSOCKETS` is defined; stubs return `CURLE_NOT_BUILT_IN`.

**Dependencies**
- Internal curl subsystems: connection metadata, bufq ring buffers, cwriter/creader chains, transfer/send stack, tracing/logging, random generation, base64 utilities, HTTP protocol setup.
- Protocol coupling:
  - Uses HTTP upgrade path (`Curl_http_*`) and forces HTTP/1.x for WS (`ws_setup_conn`).
  - Stores WS connection state in connection metadata key `CURL_META_PROTO_WS_CONN`.

**Integration role**
- Acts as protocol adapter between network byte stream and app-level WS frames:
  - Decode path: network -> `ws_cw_decode` writer -> frame payload + metadata callbacks.
  - Encode path: app/upload payload -> `ws_cr_encode` reader or API send -> masked WS frames -> network.
- Supports both:
  - callback-style transfers (writer/reader chain integration),
  - `CONNECT_ONLY` mode (`curl_ws_recv`/`curl_ws_send` direct API).

**Risks / edge cases**
- Fragmentation correctness is strict; invalid continuation sequencing becomes hard receive errors.
- Auto-PONG currently handles only complete payload boundary conditions noted in comments (“single-frame payloads atm”).
- Control-frame queue is single-slot (`pending` overwrite behavior): newer control frame replaces prior unsent pending one.
- Partial-send behavior is complex (`CURLE_AGAIN`, payload bookkeeping, callback blocking mode); misuse by caller can cause argument errors.
- `curl_ws_recv` treats zero network read as connection closure (`CURLE_GOT_NOTHING`), which callers must handle explicitly.

**Study notes**
- Decoder flow to trace first: `ws_dec_pass` -> `ws_dec_read_head` -> `ws_dec_pass_payload`.
- Encoder flow to trace first: `ws_enc_send` -> `ws_enc_write_head`/`ws_enc_add_frame` -> `ws_flush`.
- Handshake/lifecycle anchor points:
  - request headers set in `Curl_ws_request`,
  - protocol switch and writer/reader installation in `Curl_ws_accept`.
- Metadata path: `update_meta` populates `curl_ws_frame` used by `curl_ws_meta` and `curl_ws_recv` outputs.

---

## FILE: `sources/base-system/curl/lib/ws.h`

**Purpose**
- Internal header exposing WebSocket protocol entry points and protocol object declaration to the rest of libcurl.

**Important symbols / configuration**
- Guarded by `!CURL_DISABLE_WEBSOCKETS && !CURL_DISABLE_HTTP`.
- Exposes:
  - `extern const struct Curl_protocol Curl_protocol_ws;`
  - Connection metadata key: `#define CURL_META_PROTO_WS_CONN "meta:proto:ws:conn"`
  - Handshake hooks: `Curl_ws_request`, `Curl_ws_accept`.
- Fallback macros in disabled build path:
  - `Curl_ws_request(x, y) CURLE_OK`
  - `Curl_ws_free(x) Curl_nop_stmt` (note: `Curl_ws_free` is not declared in this header section).

**Dependencies**
- `curl_setup.h` and internal curl protocol framework types (`Curl_easy`, `dynbuf`, `Curl_protocol` via transitive includes).

**Integration role**
- Provides compile-time feature boundary and shared connection-meta key used by `ws.c` and other protocol/transfer code.

**Risks / edge cases**
- Disabled-path macro set is asymmetric (`Curl_ws_accept` not macro-defined here), so callers rely on compile guards elsewhere.
- `Curl_ws_free` macro presence without corresponding declaration in this header may indicate legacy/compat residue; worth verifying call sites.

**Study notes**
- This header is intentionally minimal; most behavior and invariants live in `ws.c`.
- The metadata key is central for locating per-connection WS state across read/write paths.

