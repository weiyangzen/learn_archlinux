# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-rust/Dockerfile

Source group: `group-024086-394941970b7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-rust/.dockerignore`
- **Purpose:** Keeps Docker build context small by excluding Rust build artifacts.
- **Important config:** `/target/` exclusion.
- **Dependencies:** Indirectly depends on Cargo output location conventions.
- **Integration role:** Prevents large local artifacts from being sent during `docker build`, improving build speed and cache behavior.
- **Risks:** If nonstandard build outputs are used later, they are not excluded.
- **Study notes:** Confirm no other large/generated dirs (e.g., `.git`, test outputs) should be ignored for container builds.

## `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-rust/.gitignore`
- **Purpose:** Prevents committing generated Rust artifacts and rustfmt backups.
- **Important config:** `/target/`, `**/*.rs.bk`.
- **Dependencies:** Cargo (`target`) and rustfmt backup naming.
- **Integration role:** Keeps VCS clean for this Rust example app.
- **Risks:** Minimal; does not ignore editor/IDE files (could add noise if contributors use different tools).
- **Study notes:** Check repo-level ignore rules before adding local-only ignores here.

## `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-rust/Cargo.lock`
- **Purpose:** Locks exact crate versions for reproducible builds.
- **Important symbols/configuration:** `version = 4` lock format; root package `webrtc-app 0.1.0`.
- **Dependency profile (notable):**
  - Runtime/concurrency: `tokio`, `futures`.
  - Signaling transport: `async-tungstenite`, `tungstenite`, `native-tls`.
  - Media stack: `gstreamer`, `gstreamer-rtp`, `gstreamer-sdp`, `gstreamer-webrtc` (all `0.25.0`).
  - CLI/config: `clap`, `serde`, `serde_json`, `anyhow`.
  - Platform-specific: macOS `cocoa`; Windows/macOS TLS backends transitively.
- **Integration role:** Captures the exact Rust ecosystem surface this WebRTC send/recv example expects.
- **Risks:**
  - Lockfile includes many transitive crates; security/compat drift can accumulate if not periodically refreshed.
  - `native-tls`/OpenSSL chain may cause platform setup friction.
  - Presence of mixed major/random versions (`rand 0.9` and `0.10`) is normal transitively but increases audit complexity.
- **Study notes:** For troubleshooting, map runtime failures first to `gstreamer-*`, `tokio`, and `async-tungstenite` versions pinned here.

## `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-rust/Cargo.toml`
- **Purpose:** Defines the Rust WebRTC example package and its direct dependencies.
- **Important symbols/configuration:**
  - Package: `name = "webrtc-app"`, `edition = "2021"`.
  - Async/networking: `tokio` with `full`, `async-tungstenite` with `tokio-runtime` + `tokio-native-tls`.
  - GStreamer bindings: `gstreamer 0.25`, `gstreamer-rtp 0.25` with feature `v1_20`, `gstreamer-webrtc 0.25`, `gstreamer-sdp 0.25`.
  - Parsing/CLI/errors: `clap` derive, `serde`, `serde_json`, `anyhow`, `rand`.
  - Target-specific dependency: macOS-only `cocoa`.
  - `[workspace]` present (empty), making this crate a workspace root.
- **Dependencies:** Rust async stack + GStreamer Rust bindings + JSON signaling tooling.
- **Integration role:** Connects media pipeline (GStreamer WebRTC/RTP/SDP) with signaling over secure WebSocket.
- **Risks:**
  - `gst-rtp` feature `v1_20` implies newer GStreamer API availability requirements.
  - `tokio` `full` enables many subsystems, increasing compile time/binary surface.
- **Study notes:** Verify expected system GStreamer version and plugin availability against these crate/feature constraints.

## `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-rust/Dockerfile`
- **Purpose:** Builds and runs the Rust WebRTC example in a GStreamer-based container.
- **Important symbols/configuration:**
  - Base image: `maxmcd/gstreamer:1.14-buster`.
  - Installs Rust via rustup script.
  - Builds in `/opt` with `cargo build`.
  - Runtime command: `/opt/target/debug/gst-rust --peer-id=1 --server=ws://signalling:8443`.
- **Dependencies:** Debian package manager, rustup, Cargo, base image’s GStreamer runtime/libs.
- **Integration role:** Provides a reproducible dev/demo container linked to an external signaling service (`ws://signalling:8443`).
- **Risks:**
  - **Potential version mismatch:** base GStreamer `1.14` vs Rust dependency feature `gst-rtp` `v1_20` in `Cargo.toml`.
  - **Potential binary-name mismatch:** package name is `webrtc-app`, but CMD executes `gst-rust` (needs verification from source/bin config).
  - Uses `wget` without explicit install (may rely on base image contents).
  - Rust toolchain is unpinned, reducing build reproducibility.
- **Study notes:** Next checks should confirm actual binary name, required minimum GStreamer runtime, and whether Docker image must be upgraded to `>=1.20`.

