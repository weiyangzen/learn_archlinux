# Research: sources/multimedia/gstreamer/subprojects/gst-examples/network/http-launch/http-launch.c

Source group: `group-024013-9c2a7ed7ec44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/network/http-launch/http-launch.c`

**Purpose**
- Minimal HTTP server around a GStreamer launch pipeline, streaming media over raw sockets via `multisocketsink`.
- Accepts `HEAD`/`GET /` and starts streaming on first valid request.

**Important symbols / configuration**
- `Client` struct: per-connection state (`GSocketConnection`, streams, sources, request buffer, HTTP version, `waiting_200_ok`).
- Globals:
  - `pipeline`, `multisocketsink`, `started`, `content_type`
  - `clients` list protected by `G_LOCK(clients)`
  - `caps_resolved` protected by `G_LOCK(caps)`
- HTTP handlers:
  - `client_message()` parses request line, supports only `HEAD`/`GET` on `/`.
  - `send_response_200_ok()` includes dynamic `Content-Type` header.
  - `send_response_404_not_found()` / 400 path.
- GIO I/O:
  - `on_new_connection()` sets timeout (5s) and nonblocking read source.
  - `on_read_bytes()` accumulates until `\r\n\r\n`; caps request size at 1MB.
- GStreamer integration:
  - Pipeline built from CLI launch string (`gst_parse_launchv`).
  - Requires element named `stream` with a `src` pad.
  - `notify::caps` on `stream:src` drives `on_stream_caps_changed()` for MIME detection.
  - `multisocketsink` configured for keyframe recovery and buffering windows.

**Dependencies**
- GLib/GIO (`GMainLoop`, `GSocketService`, streams, sources, locks, byte arrays).
- GStreamer core (`gst_init`, pipeline/bin/pad APIs, bus message watch).
- Build-time via Meson links to `gst_dep`, `gio_dep`.

**Integration role**
- Example app in `gst-examples/network/http-launch`: bridges arbitrary launch-line media pipeline to HTTP clients without full HTTP stack/library.
- Demonstrates socket lifecycle + `multisocketsink` client management.

**Risks / caveats**
- `write_bytes()` explicitly assumes nonblocking writes “never block”; could stall or mis-handle backpressure.
- In `on_stream_caps_changed()`, loop over waiting clients has `break`; only first waiting client gets immediate `200 OK`.
- Error handling gaps:
  - `g_socket_listener_add_inet_port()` return/error ignored.
  - Port parsing via `g_ascii_strtoll` has no range/format validation.
- Very limited HTTP parsing (request line only, no headers/body semantics).
- Accepts only path `/`; all else 404.

**Study notes**
- Key flow: `incoming` -> parse HTTP -> add socket to `multisocketsink` -> bus/timeout/remove callbacks clean up.
- `Content-Type` is conditional: only set when caps MIME in `known_mimetypes` (`video/webm`, `multipart/x-mixed-replace`), with special boundary handling for multipart MJPEG-like streams.
- Startup strategy: pipeline set to `READY` first, switched to `PLAYING` lazily on first valid client request.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/network/http-launch/meson.build`

**Purpose**
- Defines a single example executable target.

**Important symbols / configuration**
- `executable('http-launch', 'http-launch.c', dependencies : [gst_dep, gio_dep])`

**Dependencies**
- Uses Meson dependency objects `gst_dep` and `gio_dep` from parent project config.

**Integration role**
- Wires this example into the gst-examples build graph as `http-launch`.

**Risks / caveats**
- No target-specific compile options or feature guards here; assumes parent build has correctly provisioned deps/options.

**Study notes**
- Straightforward build unit; all runtime behavior is in `http-launch.c`.

