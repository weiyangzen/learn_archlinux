# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst/mp-webrtc-sendrecv.c

Source group: `group-024077-c3358f181f4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst/.gitignore`
- **Purpose**: Ignores the built demo binary `mp-webrtc-sendrecv`.
- **Integration role**: Keeps local build artifacts out of version control for this example subdirectory.
- **Risk**: None significant; single-target ignore is straightforward.
- **Study note**: Confirms expected executable name used by both Makefile and Meson.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst/Makefile`
- **Purpose**: Minimal direct build path for the C demo without Meson.
- **Important config/symbols**:
  - `CC := gcc`
  - `CFLAGS := -O0 -ggdb -Wall -fno-omit-frame-pointer` (debug-friendly, non-optimized)
  - `LIBS := pkg-config ... gstreamer-webrtc-1.0 gstreamer-sdp-1.0 libsoup-3.0 json-glib-1.0`
- **Dependencies**: GStreamer WebRTC/SDP, libsoup 3, json-glib.
- **Integration role**: Developer convenience path mirroring Meson target.
- **Risk**: Hardcodes libsoup 3; older libsoup 2 setups won’t build via this Makefile.
- **Study note**: Useful for quick local debugging due to symbols/frame-pointer flags.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst/meson.build`
- **Purpose**: Declares executable target for Meson/Ninja builds.
- **Important config/symbols**:
  - Target: `mp-webrtc-sendrecv`
  - Source: `mp-webrtc-sendrecv.c`
  - Dependency objects: `gst_dep`, `gstsdp_dep`, `gstwebrtc_dep`, `libsoup_dep`, `json_glib_dep`
- **Dependencies**: Provided by parent Meson context.
- **Integration role**: Canonical build-system integration for the example suite.
- **Risk**: Assumes parent project correctly defines dependency variables.
- **Study note**: This is the authoritative project build path; Makefile is supplemental.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst/mp-webrtc-sendrecv.c`
- **Purpose**: Multiparty WebRTC audio send/receive demo using GStreamer; connects to signaling server, joins room, negotiates SDP/ICE with each peer.
- **Important symbols/configuration**:
  - State machine: `enum AppState` (`SERVER_*`, `ROOM_*`, call phases).
  - Globals: `pipeline`, `ws_conn`, `peers`, `app_state`, `strict_ssl`, `server_url`, `local_id`, `room_id`.
  - CLI options: `--name`, `--room-id` (required), `--server`.
  - Default signaling URL: `wss://webrtc.gstreamer.net:8443`.
  - Pipeline bootstrap: `audiotestsrc -> opusenc -> rtpopuspay -> tee` with per-peer `webrtcbin`.
  - Protocol strings: `HELLO`, `ROOM`, `ROOM_OK`, `ROOM_PEER_MSG`, `ROOM_PEER_JOINED`, `ROOM_PEER_LEFT`, `ERROR`.
- **Dependencies**:
  - GStreamer core + SDP + WebRTC (`webrtcbin`, RTP/DTLS/SRTP stack).
  - libsoup WebSocket for signaling transport.
  - json-glib for SDP/ICE payload encoding/decoding.
  - Runtime plugin check: `opus`, `nice`, `webrtc`, `dtls`, `srtp`, `rtpmanager`, `audiotestsrc`.
- **Integration role**:
  - Acts as the native C-side example client in `gst-examples/webrtc/multiparty-sendrecv`.
  - Demonstrates per-peer `webrtcbin` architecture to work around dynamic stream limitations.
- **Key risks/limitations**:
  - `find_peer_from_list()` dereferences result of `g_list_find_custom` without null-check; unexpected peer IDs can crash.
  - Heavy use of `g_assert*` in runtime paths can abort process on malformed/late signaling events.
  - Single global `app_state` for multiparty interactions can become semantically coarse when negotiating with multiple peers concurrently.
  - Potential compatibility issue in libsoup<3 branch: references `disable_ssl` (not defined in shown file).
  - Some cleanup gaps: peer list entries not comprehensively freed on normal shutdown.
  - Minor resource hygiene: caps from `gst_pad_get_current_caps()` not explicitly unreffed in `on_incoming_decodebin_stream`.
- **Study notes**:
  - Useful sequence to trace: `main -> connect_to_websocket_server_async -> on_server_connected -> register_with_server -> do_registration -> do_join_room -> call_peer/incoming_call -> SDP/ICE handlers`.
  - Signaling parsing in `on_server_message()` is central and string-protocol dependent; this is the best place to understand room orchestration behavior.
  - Media path is intentionally synthetic (`audiotestsrc`), so adaptation to real capture should focus on `start_pipeline()` and per-peer branch wiring.

