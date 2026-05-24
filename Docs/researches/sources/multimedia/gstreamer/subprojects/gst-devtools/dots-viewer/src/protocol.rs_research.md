# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/src/protocol.rs

Source group: `group-023744-de6f21e9ba64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/src/main.rs`

**Purpose**
- Implements a local Actix Web server + WebSocket hub for browsing GStreamer `.dot` graph files.
- Watches a directory recursively for `.dot` create/remove-like events and pushes updates to connected browser clients.
- Supports one-shot UX modes (`--open` or positional `dot_file`) that copy/open a specific graph and optionally exit when viewer disconnects.

**Important symbols and configuration**
- `Args` (`clap::Parser`): `address`, `port`, `dotdir`, optional `dot_file`, `open`, `verbose`.
- `GstDots`: central app state (dot path, client registries, watcher handle, single-instance lock, HTTP address, exit behavior).
- `RUNTIME` (`once_cell::Lazy<tokio::Runtime>`): separate single-thread Tokio runtime used for delayed browser-open retry loop.
- `watch_dot_files()`: installs `notify::recommended_watcher`, filters `.dot`, broadcasts `NewDot` / `DotRemoved` JSON events.
- `list_dots()`: recursive filesystem scan (`collect_dot_files`), sorted by modification time, sends initial backlog to viewer clients.
- WebSocket actors:
  - `ClientType::{Viewer, Snapshot}`
  - `Client` (`actix` actor) with `StreamHandler` for incoming JSON messages.
  - `TextMessage` actix message wrapper.
- HTTP routes:
  - `/ws/` -> viewer socket
  - `/snapshot/` -> snapshot socket
  - `/` static UI via generated resources (`include!(...generated.rs)` + `ResourceFiles`).

**Dependencies**
- Async/web stack: `actix`, `actix-web`, `actix-web-actors`, `tokio`.
- Filesystem/events: `notify`, `std::fs`.
- CLI/logging/errors: `clap`, `tracing`, `anyhow`.
- Serialization: `serde_json`.
- Process/session behavior: `single_instance`, `opener`, `once_cell`.
- Platform-specific cache dir resolution on Windows via `windows` crate APIs.

**Integration role**
- Acts as the runtime backend for the dots-viewer frontend assets (embedded at build time).
- Uses JSON protocol messages to synchronize graph state and snapshot triggers between viewer and snapshot clients.
- Serves as the bridge between GStreamer-produced `.dot` files on disk and live browser visualization.

**Risks / sharp edges**
- Heavy `unwrap()`/`expect()` usage can terminate process on malformed paths, metadata errors, watcher setup issues, or bind/open failures.
- `relative_dot_path()` assumes watched file is always under root (`strip_prefix(...).unwrap()`), vulnerable to panic if violated.
- Event handling maps rename modify events to “created” semantics; other modify kinds are ignored, so updates may be missed.
- `open_on_running_instance()` relies on `SingleInstance` but does not include IPC; “open in existing server” behavior is best-effort via browser open, not server command transfer.
- Mutex-protected client vectors are cloned for broadcast; simple but can scale poorly with many clients/files.
- `std::process::exit(0)` on last viewer disconnect in open modes is abrupt (no graceful shutdown path).

**Study notes**
- Trace startup path: `main -> GstDots::new -> watch_dot_files -> run`.
- Follow message flow: filesystem event / initial scan -> JSON (`NewDot`, `DotRemoved`) -> `Client` actor -> websocket text.
- Check protocol coupling with frontend JS for exact expected JSON field names and event timing assumptions.
- Validate watcher behavior on target OS/filesystem; notify semantics vary (rename/write/remove patterns).

---

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/src/protocol.rs`

**Purpose**
- Defines minimal incoming WebSocket protocol types received from browser clients.

**Important symbols**
- `IncomingMessageType`: `Hello`, `Snapshot`.
- `IncomingMessage`: wrapper object with `type_` field mapped from JSON key `"type"` (`#[serde(rename = "type")]`).

**Dependencies**
- `serde::{Serialize, Deserialize}` for JSON translation.

**Integration role**
- Parsed in `main.rs` `Client` stream handler.
- `Hello` currently acts as a no-op handshake/log signal.
- `Snapshot` triggers broadcast of `{"type":"Snapshot"}` to snapshot clients.

**Risks / study notes**
- Enum deserialization is strict; unknown message types currently produce parse errors and are dropped.
- Protocol is intentionally small but tightly coupled to frontend message format (`type` string values).

