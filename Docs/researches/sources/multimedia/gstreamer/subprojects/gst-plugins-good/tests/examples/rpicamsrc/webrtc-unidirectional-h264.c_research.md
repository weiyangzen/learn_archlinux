# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rpicamsrc/webrtc-unidirectional-h264.c

Source group: `group-025092-506e0fbe6d2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `dynamicprops.py`
**Purpose**
- Python example that exercises `rpicamsrc` runtime property changes while recording H.264 to `test.mp4`.
- Demonstrates periodic mutation of camera controls (`saturation`, `annotation-text`) during playback.

**Important symbols/configuration**
- `pipeline = Gst.parse_launch("rpicamsrc ... ! h264parse ! mp4mux ! filesink name=s")`.
- Global `saturation` starts at `-100`, incremented by `10` every second via `GObject.timeout_add(1000, ...)`.
- `set_saturation()` sends EOS when value exceeds `100`.
- `bus_call()` handles `EOS` and `ERROR`, quits the GLib main loop.

**Dependencies**
- PyGObject (`gi`), GStreamer 1.0 introspection (`Gst`, `GObject`), `rpicamsrc` plugin.

**Integration role**
- Test/example script for validating dynamic property handling of Raspberry Pi camera source in a real pipeline.

**Risks**
- Callback relies on globals (`loop`, `videosrc`) instead of passed context.
- Uses `GObject.threads_init()` (legacy/deprecated in newer GLib/PyGObject stacks).
- No explicit handling for missing `rpicamsrc` element besides `parse_launch` failure.

**Study notes**
- Compare this direct property API approach with interface-based control in `test_color_balance.c`.
- Useful reference for EOS-triggered stop conditions from timer callbacks.

---

## `meson.build`
**Purpose**
- Builds two C example test executables under `rpicamsrc` examples.

**Important symbols/configuration**
- Targets:
  - `rpicamsrc-test-color-balance` from `test_color_balance.c`
  - `rpicamsrc-test-orientation` from `test_orientation.c`
- Shared build inputs: `dependencies: [gstvideo_dep, gst_dep]`, `c_args: gst_plugins_good_args`, `include_directories: [configinc]`.
- `install: false` for both (example/test binaries only).

**Dependencies**
- Meson build system + GStreamer core/video dev dependencies exposed as Meson deps.

**Integration role**
- Wires example sources into gst-plugins-good test/example build graph.

**Risks**
- `webrtc-unidirectional-h264.c` and `dynamicprops.py` are not declared here, so they are likely built/run via other paths or manually.

**Study notes**
- Check parent Meson files for whether WebRTC example is intentionally excluded from this target set.

---

## `test_color_balance.c`
**Purpose**
- C example to repeatedly adjust camera color-balance channels at runtime while rendering live video.

**Important symbols/configuration**
- Pipeline macro: `rpicamsrc ... ! h264parse ! omxh264dec ! glimagesink`.
- Compile-time feature toggles: `CONTROL_SATURATION`, `CONTROL_BRIGHTNESS`, `CONTROL_CONTRAST`.
- Macros:
  - `declare_value(...)` defines per-control state and direction.
  - `update(...)` clamps by channel min/max and oscillates values by step `10`.
- `process()` runs every second (`g_timeout_add_seconds(1, ...)`) and updates all reported channels via `GstColorBalance`.

**Dependencies**
- GLib main loop/timer.
- GStreamer core and `gst/video/colorbalance.h` interface support on `rpicamsrc`.

**Integration role**
- Functional example for validating `GstColorBalance` interface implementation on source element.

**Risks**
- Casts `src` directly to `GstColorBalance` without explicit runtime interface check.
- No bus watch/error handling; loop runs indefinitely unless externally terminated.
- Uses `omxh264dec`, which may be platform/stack dependent.

**Study notes**
- Good reference for channel discovery (`gst_color_balance_list_channels`) and interface-driven control rather than raw properties.

---

## `test_orientation.c`
**Purpose**
- C example for reading and setting flip orientation controls on `rpicamsrc`.

**Important symbols/configuration**
- Same base pipeline style as color-balance example.
- `configure_orientation()`:
  - Reads current `hflip`/`vflip`.
  - Sets them to `TRUE` when env vars `HFLIP` / `VFLIP` are present.
  - Prints before/after values.

**Dependencies**
- GLib + GStreamer core.
- `gst/video/videoorientation.h` interface support in source element.

**Integration role**
- Minimal verification/demo for `GstVideoOrientation` behavior and env-driven toggling.

**Risks**
- Same as above: direct cast to `GstVideoOrientation` with no explicit capability check.
- No bus/error callback; main loop blocks until external stop.
- Env vars are presence-based, not value-parsed (any non-null value enables flip).

**Study notes**
- Useful for quick manual tests (`HFLIP=1`, `VFLIP=1`) without code edits.

---

## `webrtc-unidirectional-h264.c`
**Purpose**
- End-to-end WebRTC sender example: serves an HTML/JS receiver page over HTTP, negotiates via WebSocket, and streams H.264 from `rpicamsrc` through `webrtcbin`.

**Important symbols/configuration**
- Constants:
  - `SOUP_HTTP_PORT 57778`
  - `STUN_SERVER "stun.l.google.com:19302"`
  - RTP payload type `"96"`.
- `ReceiverEntry` ties one websocket client to one GStreamer pipeline + `webrtcbin`.
- Pipeline (per connection):
  - `rpicamsrc bitrate=600000 annotation-mode=12 preview=false`
  - caps `video/x-h264,profile=constrained-baseline,width=640,height=360,level=3.0`
  - `h264parse ! rtph264pay config-interval=-1 ! application/x-rtp ... ! webrtcbin.`
- Signaling flow:
  - Server creates offer on `on-negotiation-needed`.
  - Offer/ICE serialized through JSON and sent via websocket.
  - Incoming answer/ICE parsed and applied to `webrtcbin`.
- Embedded `html_source` includes client JS for RTCPeerConnection + websocket signaling.

**Dependencies**
- GStreamer core, SDP, WebRTC unstable API (`gst/webrtc/webrtc.h`).
- libsoup websocket/http server.
- json-glib for signaling payloads.
- GLib Unix signal helpers.

**Integration role**
- Rich integration example spanning media pipeline, signaling server, and browser client for Raspberry Pi camera streaming.

**Risks**
- `g_error()` is used in several message-validation paths; this is fatal (process abort), so malformed client signaling can terminate server.
- Hardcoded plain `ws://` and external adapter script URL; no TLS/auth.
- One camera pipeline per websocket client may not scale on camera hardware.
- `soup_server_listen_all(...)` return/error is not checked.
- Declared `payloader_caps_event_probe_cb` has no visible implementation/use in this file fragment (possible leftover).

**Study notes**
- High-value file for learning GStreamer WebRTC primitives (`create-offer`, `set-local-description`, `set-remote-description`, `add-ice-candidate`).
- Also a practical template for mapping GLib/GStreamer async callbacks to JSON signaling contracts.

