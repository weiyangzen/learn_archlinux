# Research: sources/base-system/curl/docs/examples/websocket-updown.c

Source group: `group-001320-d79ccdae41c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/examples/websocket-updown.c`

- Purpose: Demonstrates bidirectional WebSocket use through `curl_easy_perform()` callbacks (`CURLOPT_WRITEFUNCTION` for incoming frames, `CURLOPT_READFUNCTION` for outgoing frame payload), with upload enabled.
- Important symbols/configuration:
  - `write_cb(...)`: calls `curl_ws_meta(curl)` to inspect incoming frame flags and prints either text or binary bytes.
  - `struct read_ctx`: tracks outbound buffer, total length, and sent offset.
  - `read_cb(...)`: on first call, sets frame metadata via `curl_ws_start_frame(ctx->curl, CURLWS_TEXT, ctx->blen)`; then streams payload chunks until returning `0` (EOF).
  - `CURLOPT_UPLOAD = 1L`: activates sending through read callback.
  - Default URL: `wss://example.com` unless argv supplies one.
- Dependencies:
  - libcurl WebSocket APIs: `curl_ws_meta`, `curl_ws_start_frame`, easy interface options.
  - Standard C runtime (`stdio.h`, `string.h`).
- Integration role:
  - Example for callback-driven WebSocket transfer in a single `easy` perform loop, useful when integrating WebSocket send/receive into existing libcurl callback architecture.
- Risks/limitations:
  - Binary print loop iterates `i < nitems` while byte count uses `nitems * size`; if `size != 1`, output coverage is inconsistent.
  - Fixed outbound buffer `char buf[1024]`; larger payloads would require bounds handling.
  - No reconnect/backoff, timeout tuning, or frame fragmentation handling beyond simple callback flow.
- Study notes:
  - Shows how to override default outgoing frame type (default binary) to text.
  - Good contrast point versus `CONNECT_ONLY` WebSocket style in the next file.

## `sources/base-system/curl/docs/examples/websocket.c`

- Purpose: Demonstrates `CURLOPT_CONNECT_ONLY=2L` WebSocket mode, then explicit frame I/O with `curl_ws_send`/`curl_ws_recv` (PING/PONG workflow plus close).
- Important symbols/configuration:
  - `ping(...)`: sends a `CURLWS_PING` frame, handling partial sends and `CURLE_AGAIN`.
  - `recv_pong(...)`: loops on `curl_ws_recv`; validates returned PONG payload equals expected text (`"foobar"`), and logs other frame types.
  - `websocket_close(...)`: sends zero-length `CURLWS_CLOSE`.
  - `websocket(...)`: performs ping/pong cycle up to 11 iterations (`do...while(i++ < 10)`), sleeping between rounds.
  - Platform handling: Windows remaps `sleep` to `Sleep(...)`.
- Dependencies:
  - libcurl WebSocket APIs with connect-only mode.
  - OS sleep headers (`unistd.h` or Windows headers).
- Integration role:
  - Example of event-loop-like manual WebSocket control after handshake, suitable for apps that need explicit frame-level protocol behavior.
- Risks/limitations:
  - Uses `sleep(1)` polling instead of socket readiness (`select/poll/epoll`), so latency/efficiency are poor.
  - Assumes small PONG may arrive in one chunk; large/fragmented frames are not fully reassembled in logic.
  - Minimal protocol handling (no robust close handshake/state machine, no timeout policy).
- Study notes:
  - Key distinction: this file bypasses read/write callbacks and uses direct ws APIs after `curl_easy_perform` establishes connection.
  - Good template for custom control frames and explicit receive loops.

## `sources/base-system/curl/docs/examples/xmlstream.c`

- Purpose: Streams HTTP response data from libcurl into Expat for incremental XML parsing, printing per-element depth and character-count stats.
- Important symbols/configuration:
  - `ParserStruct`: parser state (`ok`, tag count, depth, accumulated character data).
  - Expat handlers:
    - `startElement(...)`: increments tag/depth and resets character buffer.
    - `characterDataHandler(...)`: `realloc`-grows buffer and appends text.
    - `endElement(...)`: decrements depth and prints row for closing tag.
  - `write_cb(...)`: invoked by libcurl, feeds chunks into `XML_Parse(..., isFinal=0)`.
  - Finalization: `XML_Parse(parser, NULL, 0, 1)` after transfer completes.
  - URL set to `https://www.w3schools.com/xml/simple.xml`.
- Dependencies:
  - libcurl easy API and callback wiring.
  - Expat (`expat.h`, `XML_ParserCreateNS`, handler registration, parse/finalize APIs).
  - Standard C memory/string/stdio functions.
- Integration role:
  - Canonical pattern for streaming parse without buffering full response in memory; demonstrates glue between network chunk callbacks and SAX-style parser callbacks.
- Risks/limitations:
  - `real_size` printed with `%lu` though `size_t` portability may differ by platform.
  - Casts `size_t`/`int` around parser lengths (`(int)real_size`, `(unsigned long)len`), which can truncate on extreme sizes.
  - Text accumulation is simplistic and reset per element start; mixed content/whitespace-heavy documents may need richer logic.
  - Typo in comment (`Expat requiresult`) indicates docs/example polish, not runtime bug.
- Study notes:
  - Important sequencing: parse chunks in `write_cb`, then always issue final `XML_Parse(..., isFinal=1)`.
  - Good base for replacing print logic with application-specific SAX handlers and validation state.

