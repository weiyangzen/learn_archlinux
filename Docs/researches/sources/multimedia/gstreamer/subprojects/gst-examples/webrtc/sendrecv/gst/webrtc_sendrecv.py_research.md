# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst/webrtc_sendrecv.py

Source group: `group-024082-90f93ddab388`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst/Dockerfile`
- Purpose: Builds and runs the C `webrtc-sendrecv` example in a containerized demo environment.
- Important symbols/configuration: Base image `maxmcd/gstreamer:1.14-buster`; installs `libjson-glib-dev`; copies repo content to `/opt`; runs `make`; runtime command launches with `--peer-id=1 --server=ws://signalling:8443 --disable-ssl`.
- Dependencies: System package manager (`apt-get`), GNU `make`, GStreamer toolchain inside base image, signalling service reachable as `signalling:8443`.
- Integration role: Provides reproducible runtime for the send/recv C demo, likely intended to run alongside a signalling container.
- Risks: CLI flag mismatch risk (`--disable-ssl` is not present in the current C option table, which uses `--strict-ssl`); pinned old base (`1.14-buster`) may diverge from current libsoup-3-oriented code.
- Study notes: Verify runtime args against current `webrtc-sendrecv.c` before using this container as canonical execution path.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst/Makefile`
- Purpose: Standalone build recipe for `webrtc-sendrecv` outside full Meson build.
- Important symbols/configuration: `CC=gcc`; debug-friendly flags (`-O0 -ggdb -Wall -fno-omit-frame-pointer`); target includes `webrtc-sendrecv.c custom_agent.c custom_agent.h`.
- Dependencies: `pkg-config` packages `glib-2.0`, `gstreamer-1.0`, `gstreamer-rtp-1.0`, `gstreamer-sdp-1.0`, `gstreamer-webrtc-1.0`, `json-glib-1.0`, `libsoup-3.0`, `gstreamer-webrtc-nice-1.0`.
- Integration role: Fast local compile path for developers, parallel to Meson definition.
- Risks: Dependency skew vs Meson possible; manual Makefile may break if upstream package names or required flags change.
- Study notes: Compare this with `meson.build` when diagnosing “build works in one path but not the other.”

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst/custom_agent.c`
- Purpose: Implements `CustomICEAgent`, a `GstWebRTCICE` subclass that delegates ICE operations to an internal `GstWebRTCNice` instance.
- Important symbols/configuration: Struct `_CustomICEAgent` with `GstWebRTCNice *nice_agent`; `G_DEFINE_TYPE`; vfunc overrides in `customice_agent_class_init`; constructor `customice_agent_new`.
- Dependencies: GObject type system, unstable WebRTC ICE API (`gst/webrtc/ice.h`), NICE-backed ICE backend (`gst/webrtc/nice/nice.h`).
- Integration role: Enables `webrtcbin` to use a user-provided ICE agent via `"ice-agent"` property (`webrtc-sendrecv.c` `--custom-ice` path).
- Risks: Minimal lifecycle management shown for `nice_agent` (no finalize/dispose override); forwards all behavior, so customization is currently structural more than functional.
- Study notes: This is a template for custom ICE injection; useful starting point for experimenting with ICE policy/hook behavior in a controlled wrapper.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst/custom_agent.h`
- Purpose: Public declaration for `CustomICEAgent`.
- Important symbols/configuration: `GST_USE_UNSTABLE_API`; `G_DECLARE_FINAL_TYPE(CustomICEAgent, ..., GstWebRTCICE)`; factory `customice_agent_new(const gchar *name)`.
- Dependencies: GStreamer WebRTC ICE headers and GLib type macros.
- Integration role: Shared interface used by `custom_agent.c` implementation and `webrtc-sendrecv.c` caller.
- Risks: Relies on unstable API surface, so upstream changes can cause ABI/API churn.
- Study notes: The type is `final`, so extension should happen by editing this class, not subclassing it.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst/meson.build`
- Purpose: Meson target declaration for the C example plus Python script file registration.
- Important symbols/configuration: `executable('webrtc-sendrecv', ...)` with `custom_agent.*`; deps include `gst`, `sdp`, `webrtc`, `rtp`, `libsoup`, `json_glib`, `libgstwebrtcnice`; `webrtc_py = files('webrtc_sendrecv.py')`.
- Dependencies: Parent Meson variables (`gst_dep`, etc.) must be defined by surrounding build scripts.
- Integration role: Canonical integration into GStreamer monorepo build graph.
- Risks: If dependency variable set changes upstream, this subproject target can fail without local code edits.
- Study notes: This is the source of truth for monorepo builds; Makefile is supplementary.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst/webrtc-sendrecv.c`
- Purpose: Full C demo client that negotiates WebRTC audio/video/data channels with a browser via websocket signalling.
- Important symbols/configuration: `AppState` enum state machine; CLI options (`--peer-id`, `--our-id`, `--server`, `--remote-offerer`, `--custom-ice`, `--camera`, `--audiosrc`); STUN default `stun://stun.l.google.com:19302`; RTP PT defaults and TWCC extension URI.
- Dependencies: GLib main loop/options, GStreamer core + RTP/SDP/WebRTC, libsoup websocket client, json-glib parser/generator, optional NICE ICE customization.
- Integration role: Main executable tying together signalling protocol (`HELLO`, `SESSION`, `SESSION_OK`, `OFFER_REQUEST`, JSON `sdp`/`ice`) and pipeline orchestration (`webrtcbin`, dynamic pad handling, offer/answer exchange).
- Risks: Heavy use of globals/state assumptions; assert-driven error handling can terminate process in edge cases; comments note known negotiation gap for remote offers + TWCC header extension; SSL handling depends on URL host checks and option semantics.
- Study notes: Read in three passes for comprehension: signalling/state transitions, pipeline construction (`start_pipeline`), and SDP/ICE message handlers (`on_server_message`, `on_offer_received`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst/webrtc_sendrecv.py`
- Purpose: Python implementation of the same send/recv WebRTC demo workflow as the C version.
- Important symbols/configuration: `WebRTCClient` class; pipeline templates for `VP8`, `H264`, `AV1`; source presets (`test` vs `camera`); async websocket loop handling same control messages (`HELLO`, `SESSION_OK`, `OFFER_REQUEST`, JSON `sdp`/`ice`).
- Dependencies: `websockets`, `asyncio`, `PyGObject` (`Gst`, `GstWebRTC`, `GstSdp`), gst-python overrides, runtime encoder/decoder/plugin availability checks.
- Integration role: Alternative reference client for faster iteration/testing and codec flexibility; mirrors C signaling semantics closely.
- Risks: Thread/event-loop crossing via `run_coroutine_threadsafe` and GStreamer callbacks can be subtle; simplistic payload-type matching may fail for complex SDP constraints; plugin requirements vary by selected codec.
- Study notes: Useful for behavior tracing because of explicit prints and compact class structure; compare with C file to understand protocol parity and implementation tradeoffs.

