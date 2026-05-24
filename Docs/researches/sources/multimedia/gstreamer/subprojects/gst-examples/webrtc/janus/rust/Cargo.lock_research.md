# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/rust/Cargo.lock

Source group: `group-024074-7737d9cba8fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/rust/.gitignore`

- **Purpose:** Excludes Rust build artifacts (`target/`) from version control.
- **Important configuration:** Single ignore rule at repo-local Rust example scope.
- **Dependencies/integration role:** Keeps generated binaries, incremental caches, and intermediate outputs out of the GStreamer source tree.
- **Risks:** Minimal; if debug artifacts are needed for reproducibility, they are intentionally not tracked.
- **Study notes:** No behavioral logic here; relevant only for workspace hygiene and CI cleanliness.

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/rust/Cargo.lock`

- **Purpose:** Fully pins the Rust dependency graph for reproducible builds of `janus-video-room`.
- **Important symbols/configuration:**
  - `version = 4` lockfile format.
  - Root package entry: `janus-video-room 0.1.0`.
  - All crates include source + checksum, giving integrity pinning to crates.io index artifacts.
- **Key dependency shape (from pinned graph):**
  - **Media/WebRTC stack:** `gstreamer`, `gstreamer-webrtc`, `gstreamer-sdp`, `glib`, `gio`.
  - **Signaling transport:** `async-tungstenite` + `tungstenite` + `http` + `url`.
  - **CLI/logging/config:** `clap`, `env_logger`, `log`.
  - **Serialization:** `serde`, `serde_derive`, `serde_json`.
  - **Async orchestration:** `futures` family.
- **Integration role:** Serves as the exact contract between this Janus example and the Rust/GStreamer ecosystem at the checked-in revision.
- **Risks/observations:**
  - Multiple major lines of some crates (`rand 0.10` and `rand 0.9`, `getrandom` variants) increase graph complexity and binary size.
  - Heavy native FFI surface (`*-sys`, `system-deps`, `pkg-config`) means runtime/build success depends on matching system GStreamer/GLib dev packages.
  - Lockfile can drift from `Cargo.toml` intent if not regenerated under controlled toolchain conditions.
- **Study notes:** Next useful step is mapping which direct dependency paths are actually used in source (especially WebSocket signaling flow and GStreamer element setup).

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/janus/rust/Cargo.toml`

- **Purpose:** Defines the Rust Janus VideoRoom example crate and its direct dependencies.
- **Important symbols/configuration:**
  - Package metadata: `name = "janus-video-room"`, `version = "0.1.0"`, `edition = "2018"`, `license = "LGPL"`.
  - CLI derive enabled via `clap = { features = ["derive"] }`.
  - WebSocket runtime binding via `async-tungstenite` feature `gio-runtime`.
  - Renamed crates for readability:
    - `gst` → `gstreamer`
    - `gst-webrtc` → `gstreamer-webrtc`
    - `gst-sdp` → `gstreamer-sdp`
- **Dependencies:** Align with a Janus signaling + GStreamer WebRTC client architecture (async, JSON signaling, URI handling, logging, random IDs/tokens).
- **Integration role:** This manifest bridges gst-examples WebRTC Janus logic to Rust crates and native GLib/GStreamer libraries in the monorepo.
- **Risks:**
  - `edition = 2018` may constrain adoption of newer idioms/tooling compared with 2021+.
  - Tight coupling to `0.25` GStreamer Rust bindings requires compatible underlying system libraries.
  - Feature/runtime mismatch risk if code assumes non-GIO async runtime behavior.
- **Study notes:** Verify source usage of `gio` main context, websocket event loop, and SDP/ICE handling paths to confirm runtime assumptions and threading model.

