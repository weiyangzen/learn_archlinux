# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendonly/webrtc-unidirectional-h264.c

Source group: `group-024080-f550105b43fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendonly/Makefile`
- **Purpose**: Minimal manual build path for two demo binaries: `webrtc-unidirectional-h264` and `webrtc-recvonly-h264`.
- **Important config/symbols**: `CC=gcc`, `CFLAGS=-O0 -ggdb -Wall -fno-omit-frame-pointer` (debug-friendly, no optimization), `LIBS` from `pkg-config`.
- **Dependencies**: `gstreamer-webrtc-1.0`, `gstreamer-sdp-1.0`, `libsoup-2.4`, `json-glib-1.0` (plus transitive GStreamer/GLib deps).
- **Integration role**: Alternative to Meson for quick standalone compile/run in example directory.
- **Risks**: Hard-pins to `libsoup-2.4`; environments with only libsoup3 will fail. Manual build flags can diverge from Meson CI/defaults.
- **Study notes**: Useful for reproducing/debugging with symbols; not ideal as canonical build config for packaging/distribution.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendonly/meson.build`
- **Purpose**: Official Meson build declarations for the same two demo executables.
- **Important config/symbols**: `executable()` targets with dependency objects `gst_dep`, `gstsdp_dep`, `gstwebrtc_dep`, `libsoup_dep`, `json_glib_dep`.
- **Dependencies**: Resolved via project-level Meson dependency graph instead of local `pkg-config` shelling.
- **Integration role**: Hooks demos into the broader gst-examples/subproject build system.
- **Risks**: Assumes those dep variables are defined in parent Meson scope; if parent dependency wiring changes, this file breaks indirectly.
- **Study notes**: This is the authoritative build path for repository-wide builds; Makefile is convenience-only.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendonly/webrtc-recvonly-h264.c`
- **Purpose**: WebRTC demo server that receives remote H.264 video and exchanges Opus audio (sends local test audio, receives remote media).
- **Important symbols/configuration**:  
  - `SOUP_HTTP_PORT=57778`, `STUN_SERVER=stun.l.google.com:19302`.  
  - `ReceiverEntry` owns `SoupWebsocketConnection`, `pipeline`, `webrtcbin`.  
  - Embedded HTML/JS serves page, opens WebSocket `/ws`, performs SDP/ICE signaling in browser.  
  - Pipeline uses `webrtcbin` + `audiotestsrc ! opusenc ! rtpopuspay` and adds **RECVONLY** video transceiver (`payload=96`, H264 caps).
- **Dependencies**: GLib/GObject main loop + signals, GStreamer core/SDP/WebRTC, libsoup WebSocket/HTTP server, json-glib for signaling messages.
- **Integration role**: Self-contained signaling + media endpoint example; demonstrates server-side offer creation and dynamic pad handling (`decodebin`, `autovideosink`, `autoaudiosink`).
- **Risks**:  
  - `g_error()` on malformed/unexpected messages can terminate process (fragile for real networks).  
  - Insecure signaling (`ws://`, no auth/TLS), hardcoded public STUN, no TURN.  
  - Dynamic element creation per stream with assertions (`g_assert*`) favors demo simplicity over robustness.  
  - Declared `payloader_caps_event_probe_cb` is not implemented/used (stale declaration).
- **Study notes**: Good reference for `on-negotiation-needed -> create-offer -> set-local-description -> send SDP` flow and remote answer/ICE application.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendonly/webrtc-unidirectional-h264.c`
- **Purpose**: WebRTC demo server that sends local camera H.264 + microphone Opus to browser peer (sendonly media behavior).
- **Important symbols/configuration**:  
  - `VIDEO_SRC` is platform-conditional (`v4l2src` on Unix, `mfvideosrc` on Windows).  
  - Hardcoded media tuning: 640x360 @ 15fps, `x264enc bitrate=600 speed-preset=ultrafast tune=zerolatency key-int-max=15`, `rtph264pay aggregate-mode=zero-latency`.  
  - Retrieves transceivers (`get-transceivers`), forces first two to `SENDONLY`, optional CLI priorities via `--video-priority` / `--audio-priority` mapped by `_priority_from_string()`.
  - Same embedded HTML/JS signaling model as recvonly sample.
- **Dependencies**: Same stack as recvonly, plus device capture elements and x264 plugin availability.
- **Integration role**: Demonstrates sender-oriented WebRTC pipeline construction, RTP payloading, transceiver direction control, and sender priority APIs.
- **Risks**:  
  - Assumes transceiver ordering/length (`len > 1`, index 0 video, 1 audio); fragile if pipeline negotiation shape changes.  
  - Demo-level error strategy (`g_error`, assertions) can abort process on recoverable issues.  
  - No TLS/auth/TURN; LAN/demo use only.  
  - Hardware/device/plugin assumptions (`v4l2src`, `x264enc`, `autoaudiosrc`) can fail on minimal systems.
- **Study notes**: Useful example of combining `gst_parse_launch` convenience with post-creation transceiver/sender property control via WebRTC GObject APIs.

