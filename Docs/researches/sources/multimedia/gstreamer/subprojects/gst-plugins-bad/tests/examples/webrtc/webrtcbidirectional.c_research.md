# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/webrtc/webrtcbidirectional.c

Source group: `group-024673-75ccd37d1225`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/webrtc/meson.build`
- **Purpose:** Builds a small suite of WebRTC example test executables in this directory.
- **Important symbols/configuration:** `examples` list drives targets (`webrtc`, `webrtcbidirectional`, `webrtcswap`, `webrtctransceiver`, `webrtcrenego`); each target compiles `<name>.c`; `install: false`; `c_args` includes `-DGST_USE_UNSTABLE_API`.
- **Dependencies:** `gst_dep`, `gstwebrtc_dep`, `configinc`, `gst_plugins_bad_args`.
- **Integration role:** Central build glue that ensures all example programs are compiled consistently against GStreamer + WebRTC APIs.
- **Risks:** Reliance on unstable API macro means source can break across GStreamer versions; adding/removing examples requires keeping list and source files aligned.
- **Study notes:** This file is the index of example coverage; start here to map which `.c` scenarios exist.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/webrtc/webrtc.c`
- **Purpose:** Minimal one-way local WebRTC loopback: sender `webrtcbin` negotiates with receiver `webrtcbin` in the same pipeline.
- **Important symbols/configuration:** `_on_negotiation_needed` → create offer; `_on_offer_received`/`_on_answer_received` exchange SDP; `_on_ice_candidate` forwards ICE to peer; `_webrtc_pad_added` builds dynamic receive chain (`rtpvp8depay ! vp8dec ! xvimagesink sync=false`).
- **Dependencies:** GStreamer core, SDP API, WebRTC API; runtime elements like `vp8enc`, `rtpvp8pay`, `vp8dec`, `xvimagesink`.
- **Integration role:** Baseline reference for signaling flow and pad handling used by the more advanced examples.
- **Risks:** Uses `out->sinkpads->data` (internal list access); assumes VP8 only; no pad-link/error checks; X11 sink dependency (`xvimagesink`) may fail headless.
- **Study notes:** Good first read for promise-based offer/answer sequencing and bus-driven shutdown/error handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/webrtc/webrtcbidirectional.c`
- **Purpose:** Bidirectional video between two local peers (`smpte` and `ball`) using two `webrtcbin` endpoints.
- **Important symbols/configuration:** Two video sources feed separate `webrtcbin`s; both peers attach `pad-added`; answer path demonstrates two completion patterns for `set-local/remote-description` (NULL promise vs interrupted promise).
- **Dependencies:** Same GStreamer/WebRTC stack as `webrtc.c`, with dual encoder/payloader branches.
- **Integration role:** Demonstrates symmetric send/receive behavior and promise lifecycle handling details.
- **Risks:** Same dynamic-pad assumptions and limited error checking; sink is `xvimagesink`; pipeline string complexity raises mislink risk if modified.
- **Study notes:** Compare directly with `webrtc.c` to see what changes for full duplex and async promise handling nuances.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/webrtc/webrtcrenego.c`
- **Purpose:** Demonstrates renegotiation-like stream topology changes by periodically adding/removing an extra sending source.
- **Important symbols/configuration:** `SEND_SRC(pattern, pt)` macro builds RTP VP8 send branch; `stream_change()` toggles `extra_src`; sets transceiver direction to `INACTIVE` before removal; `message-forward=true` and `GST_MESSAGE_ELEMENT` handling process forwarded EOS (`GstBinForwarded`).
- **Dependencies:** GStreamer/WebRTC APIs plus transceiver object API (`GstWebRTCRTPTransceiver`).
- **Integration role:** Advanced lifecycle example for dynamic track management and element removal cleanup during running session.
- **Risks:** Dynamic unlink/request-pad release ordering is fragile; repeated add/remove can expose race/state bugs; assumes transceiver available on peer pad object; no robust failure-path checks.
- **Study notes:** Key file for understanding runtime graph mutation, forwarded element messages, and transceiver-direction control during stream removal.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/webrtc/webrtcswap.c`
- **Purpose:** Multi-track audio+video example where each peer sends both media types and receiver builds decode path based on incoming RTP encoding.
- **Important symbols/configuration:** `_webrtc_pad_added` inspects `encoding-name` from caps; branches to VP8 decode/display or OPUS decode/audio sink; pipeline maps tracks to explicit request sink pads (`smpte.sink_0/.sink_1`, `ball.sink_0/.sink_1`).
- **Dependencies:** Adds OPUS chain (`opusenc`, `rtpopuspay`, `rtpopusdepay`, `opusdec`) on top of VP8 stack.
- **Integration role:** Shows codec-aware dynamic receive path construction and multi-m-line style media setup.
- **Risks:** Hard fails on unknown encoding (`g_assert_not_reached`); uses current caps assumptions (`gst_caps_is_fixed` assert); manual sink pad numbering is easy to misconfigure.
- **Study notes:** Useful for learning how to route mixed media tracks and parse RTP caps during `pad-added`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/webrtc/webrtctransceiver.c`
- **Purpose:** Transceiver-focused example showing how to configure FEC on offer-side transceiver and on newly created receiver transceivers.
- **Important symbols/configuration:** `add_fec_to_offer()` calls `get-transceivers`, modifies first transceiver (`fec-type=ULP_RED`, `fec-percentage=100`); `_on_new_transceiver()` sets `fec-type` for incoming transceivers.
- **Dependencies:** WebRTC transceiver API (`GstWebRTCRTPTransceiver`) in addition to baseline signaling pipeline.
- **Integration role:** Demonstrates where transceiver-level tuning hooks into otherwise standard offer/answer flow.
- **Risks:** Assumes transceiver array has index 0; no checks for empty array/null transceiver; effect depends on peer support and negotiated SDP behavior.
- **Study notes:** Primary reference for per-transceiver property control timing: before offer generation vs on receiver transceiver creation.

