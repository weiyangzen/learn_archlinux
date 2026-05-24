# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst-rust/src/macos_workaround.rs

Source group: `group-024079-1302b4c42fbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst-rust/src/macos_workaround.rs`

**Purpose**  
Provides a platform wrapper `run(...)` so the app works on macOS GUI/OpenGL constraints (main-thread `NSApplication` run loop), while remaining a no-op passthrough on non-macOS.

**Important symbols/configuration**  
- `#[cfg(not(target_os = "macos"))] run`: executes closure immediately.  
- `#[cfg(target_os = "macos")] run`: starts Cocoa app loop via `NSApp().run()`, executes user closure on spawned thread, then stops app loop by posting an `NSApplicationDefined` event.

**Dependencies**  
- macOS path depends on `cocoa` (`NSApplication`, `NSEvent`) and `std::thread`.
- Uses `unsafe` Cocoa calls.

**Integration role**  
- Called by `main.rs` to wrap Tokio runtime execution.  
- Isolates OS-specific window/event-loop behavior from core WebRTC logic.

**Risks**  
- `t.join().unwrap()` will panic if worker thread panics.  
- Heavy reliance on `unsafe` Cocoa FFI correctness.  
- Assumes event-posting stop sequence is always sufficient to exit loop cleanly.

**Study notes**  
- Key behavior: macOS runs closure off main thread, then forces event loop shutdown; other OSes stay synchronous.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst-rust/src/main.rs`

**Purpose**  
Implements a multiparty WebRTC send/receive demo using GStreamer media pipeline plus WebSocket signaling (`HELLO`/`ROOM` protocol).

**Important symbols/configuration**  
- Constants: `STUN_SERVER`, `TURN_SERVER`, `VIDEO_WIDTH`, `VIDEO_HEIGHT`.  
- CLI: `Args { server, room_id }` via `clap`.  
- Signaling payload model: `JsonMsg::{Sdp, Ice}` via `serde`.  
- Ownership model: `App/AppWeak` and `Peer/PeerWeak` around `Arc/Weak`; `upgrade_weak!` macro avoids use-after-drop in callbacks.  
- `AppInner`: shared pipeline + mixers/tees + peer map + outbound WS channel.  
- `PeerInner`: peer-specific `gst::Bin`, `webrtcbin`, peer id, outbound WS handle.

**Dependencies**  
- Async/runtime: `tokio`, `futures`, `async_tungstenite`.  
- Media: `gst`, `gst_webrtc`, `gst_sdp`, `glib`.  
- Utility: `anyhow`, `serde`, `rand`, `clap`.

**Integration role**  
- `async_main()` handles signaling-server handshake, room join, initial peer discovery.  
- `App::new()` builds base pipeline (test A/V sources, tees, mixers, sinks), starts bus stream + outbound WS queue.  
- `add_peer/remove_peer()` dynamically manage per-peer bins and tee/mixer pad wiring.  
- `Peer` methods handle SDP offer/answer flow and ICE exchange with `webrtcbin`.  
- `run()` multiplexes 3 event sources: inbound WS, GStreamer bus, internal outbound WS queue.

**Risks**  
- Many `unwrap()/expect()` paths can panic on runtime/media edge cases.  
- Hardcoded TURN credentials (`foo:bar`) are demo-only and insecure for real deployment.  
- Unbounded WS channel can grow without backpressure.  
- Protocol parsing is string-prefix based and brittle to server format drift.  
- Layout logic caps effectively at 16 remote streams (`FIXME`), with simplistic grid packing.  
- Concurrency uses multiple `Mutex` locks and async callbacks; race/ordering bugs are possible despite pad-blocking safeguards.

**Study notes**  
- Dynamic pad/block strategy is central: block tee pads before linking/unlinking peers to avoid early-data errors.  
- Media ingress path: `webrtcbin` pad-added -> decode/convert bin -> ghost pads (`audio_src`/`video_src`) -> global mixers.  
- Error propagation split: fatal paths use `anyhow::Result`, callback paths frequently emit `gst::element_error!` onto bus.  
- `Drop` on `AppInner`/`PeerInner` forces `State::Null` for resource cleanup.

