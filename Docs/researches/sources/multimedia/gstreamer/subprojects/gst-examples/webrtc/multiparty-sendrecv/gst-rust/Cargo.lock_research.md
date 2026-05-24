# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst-rust/Cargo.lock

Source group: `group-024078-71101cf42f89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst-rust/.gitignore`

- **Purpose:** Ignores Rust build artifacts under `target/`.
- **Important config/symbols:** Single ignore rule: `target/`.
- **Dependencies:** None directly; aligns with Cargo’s default output directory.
- **Integration role:** Keeps generated binaries, incremental caches, and intermediates out of VCS for this Rust WebRTC example.
- **Risks:** If alternate target dirs are used (for example via `CARGO_TARGET_DIR`), those paths are not ignored here.
- **Study notes:** Minimal and standard; no project-specific ignore policy beyond build output.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst-rust/Cargo.lock`

- **Purpose:** Pinned dependency graph for reproducible builds of `webrtc-app` (`version = 4` lockfile format).
- **Important config/symbols:**
  - Root package entry: `webrtc-app 0.1.0`.
  - Core stack present: `gstreamer 0.25`, `gstreamer-webrtc 0.25`, `gstreamer-sdp 0.25`, `tokio 1.49`, `futures 0.3.32`, `async-tungstenite 0.33`.
  - Signaling/data dependencies: `serde`, `serde_json`, `tungstenite`.
  - TLS/network chain: `native-tls` + `openssl`/`openssl-sys`, plus platform backends (`schannel`, `security-framework`).
- **Dependencies (notable):**
  - Rust async runtime and websocket signaling dependencies are all concretely pinned.
  - Platform-specific dependency families included (Windows/macOS crates), even if not used on every host.
  - Multiple-version duplicates exist (for example `cpufeatures`, `getrandom`, `hashbrown`, `rand_core`, `windows-sys`), which is normal but increases graph size.
- **Integration role:** Freezes the exact transitive set used by this GStreamer WebRTC Rust example so CI/dev machines resolve the same crate versions and checksums.
- **Risks:**
  - Native TLS/OpenSSL toolchain requirements can cause build friction across environments.
  - Large transitive graph raises upgrade surface and security maintenance burden.
  - Mixed major/minor transitive versions can increase binary size and maintenance complexity.
- **Study notes:**
  - Use this file to audit exact crates and checksum integrity.
  - When troubleshooting build portability, inspect `native-tls`/`openssl-sys`/`system-deps` branches first.
  - Regeneration (`cargo update`) should be deliberate because it can shift many transitive pins.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/multiparty-sendrecv/gst-rust/Cargo.toml`

- **Purpose:** Manifest for the Rust example app `webrtc-app` in the multiparty send/recv WebRTC example.
- **Important config/symbols:**
  - `[package]`: `name = "webrtc-app"`, `version = "0.1.0"`, `edition = "2018"`.
  - `[workspace]` present, indicating this crate is workspace-scoped (even with no extra members shown here).
  - Dependency aliases:
    - `gst` → package `gstreamer`
    - `gst-webrtc` → package `gstreamer-webrtc`
    - `gst-sdp` → package `gstreamer-sdp`
  - Target-specific section:
    - `[target.'cfg(target_os = "macos")'.dependencies]`
    - `cocoa = "0.26"` only on macOS.
- **Dependencies (functional grouping):**
  - Async/concurrency: `tokio` (`features = ["full"]`), `futures`.
  - CLI: `clap` with `derive`.
  - Error handling: `anyhow`.
  - Signaling/networking: `async-tungstenite` with `tokio-runtime` + `tokio-native-tls`.
  - Media/WebRTC: GStreamer Rust bindings (`gst`, `gst-webrtc`, `gst-sdp`).
  - Serialization: `serde`, `serde_derive`, `serde_json`.
- **Integration role:** Defines how this Rust signaling/media client integrates async websocket signaling with GStreamer WebRTC pipeline control in the larger gst-examples tree.
- **Risks:**
  - `tokio` `"full"` feature set is broad and may pull unnecessary runtime components.
  - `tokio-native-tls` implies native TLS backend dependencies that can be environment-sensitive.
  - `edition = "2018"` is older; not wrong, but may miss newer edition ergonomics.
- **Study notes:**
  - Start architecture reading from this manifest: it cleanly shows the app is “GStreamer WebRTC + websocket signaling + CLI”.
  - If simplifying later, evaluate `serde_derive` consolidation and narrower tokio feature selection.

