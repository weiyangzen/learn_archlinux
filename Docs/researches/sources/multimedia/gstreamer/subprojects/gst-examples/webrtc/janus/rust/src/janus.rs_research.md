# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/rust/src/janus.rs

Source group: `group-024075-5c16e84913a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/rust/src/janus.rs`

**Purpose**
- Implements Janus VideoRoom signaling and WebRTC negotiation for the Rust GStreamer example.
- Owns WebSocket session lifecycle (`create` session, `attach` plugin, `join` publisher room) and bridges Janus JSON messages with `webrtcbin` SDP/ICE APIs.

**Important symbols/configuration**
- `VideoParameter`, `VP8`, `H264`, and `FromStr` select encoder/payloader pipeline fragments via CLI (`--webrtc-video-codec`).
- `Args` (`server`, `room_id`, `feed_id`, codec) controls Janus endpoint and publisher identity.
- `transaction_id()` generates 30-char alphanumeric Janus transaction IDs.
- `Peer`/`PeerInner` encapsulates WebRTC state: `gst::Bin`, `webrtcbin`, Janus handle/session IDs, and async WS sender.
- `JanusGateway::new()` performs Janus handshake and dynamically wires encode bin + ghost pads into the provided pipeline.
- `JanusGateway::run()` multiplexes inbound WS frames, outbound internal signaling, and 10s keepalives.
- `upgrade_weak!` macro avoids use-after-free in async/closure callbacks.

**Dependencies**
- Async/signaling: `async_tungstenite`, `futures`, `http`, `serde/serde_json`, `rand`.
- Media: `gst`, `gst_webrtc`, `gst_sdp`, `glib`.
- Errors/logging/CLI: `anyhow`, `log`, `clap`.

**Integration role**
- Acts as the signaling adapter between Janus protocol messages (`message`, `trickle`, `keepalive`, `event`) and GStreamer `webrtcbin` signals (`on-negotiation-needed`, `on-ice-candidate`, SDP set/create methods).
- Expects upstream pipeline elements named `webrtcbin` and `vqueue`; injects codec-specific encode/payloader bin at runtime.

**Risks**
- Heavy use of `expect`/`assert_eq!` can panic on protocol variance, missing elements, or malformed replies.
- `handle_jsep()` asserts answer type when SDP exists; incompatible Janus event forms could hard-fail.
- Locking around `send_msg_tx` and `peer` is simple but may become contention/error surface under high signaling churn.
- Transceiver tweak `do-nack=false` is opinionated and may degrade resilience on lossy links.
- Hardcoded RTP payload type (`96`) and fixed encoder strings may conflict with peer expectations.

**Study notes**
- Read this file alongside Janus VideoRoom publisher signaling flow to map each JSON message to session states.
- Trace order: `new()` handshake → pipeline linking → signal handlers → `run()` event loop.
- Key control points for extension: codec presets, JSEP handling branch, keepalive cadence, and panic-to-error hardening.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/rust/src/main.rs`

**Purpose**
- Entry point and app lifecycle manager for the Janus WebRTC example.
- Builds a minimal GStreamer pipeline, validates required plugins, runs async Janus gateway, and manages shutdown/error propagation.

**Important symbols/configuration**
- `App`/`AppInner` wrap pipeline and bus watch guard in `Arc` + `Mutex`.
- `App::new()` creates pipeline:
  - `webrtcbin` with Google STUN server.
  - `videotestsrc pattern=ball ! videoconvert ! queue name=vqueue`.
- Bus watch (`handle_pipeline_message`) handles `Error`, `Warning`, and `Latency`.
- `check_plugins()` enforces required plugin presence before run.
- `async_main()` initializes GStreamer and starts app via GLib main context.
- Uses `upgrade_weak!` macro exported from `janus.rs` for safe weak-upgrade in bus callback.

**Dependencies**
- Core: `gst`, `glib`, `anyhow`, `env_logger`.
- Module integration: local `mod janus` (`JanusGateway`).

**Integration role**
- Provides the base media pipeline and hands it to `JanusGateway::new()` as a `gst::Bin`.
- Delegates all signaling/negotiation/network behavior to `janus.rs`; retains responsibility for process-level orchestration and plugin gating.

**Risks**
- Pipeline string and element names are contract-critical (`webrtcbin`, `vqueue`); renames break Janus module assumptions.
- Warning logging uses `unwrap()` on debug info and can panic if absent.
- Plugin list is static and environment-dependent; false negatives/positives possible across distro packaging variations.
- `call_async` for `Playing` state posts bus error on failure, but recovery path is immediate termination.

**Study notes**
- This file is best read first for app lifecycle, then `janus.rs` for signaling details.
- For customization, start with pipeline source replacement and plugin requirement adjustments.
- Error model is “fail fast”; hardening would replace several `unwrap/expect` points with propagated context-rich errors.

