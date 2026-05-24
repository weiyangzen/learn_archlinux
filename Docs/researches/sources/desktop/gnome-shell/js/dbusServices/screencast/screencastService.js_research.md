# Research: sources/desktop/gnome-shell/js/dbusServices/screencast/screencastService.js

Source group: `group-010231-723633207b64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/js/dbusServices/screencast/main.js`
**Purpose**
- Entry point for the screencast D-Bus service process.
- Starts service only when runtime capability checks pass.

**Important symbols/config**
- `main()`:
  - Calls `ScreencastService.canScreencast()`.
  - Creates `DBusService('org.gnome.Shell.Screencast', new ScreencastService())`.
  - Awaits `runAsync()` to serve requests.

**Dependencies**
- Local service framework: `./dbusService.js` (`DBusService`).
- Feature implementation: `./screencastService.js` (`ScreencastService`).

**Integration role**
- Thin bootstrap layer binding GNOME Shell screencast implementation to the well-known bus name `org.gnome.Shell.Screencast`.

**Risks**
- If capability check is false, service exits silently (no fallback/logging here).
- Any startup failures are delegated to imported classes; this file has no local error handling.

**Study notes**
- Control flow is intentionally minimal: capability gate -> construct -> run.
- Real behavior and failure semantics live almost entirely in `screencastService.js`.

---

### `sources/desktop/gnome-shell/js/dbusServices/screencast/screencastService.js`
**Purpose**
- Implements `org.gnome.Shell.Screencast` D-Bus API for full-screen and area recording.
- Manages Mutter screencast sessions + GStreamer pipelines, including pipeline fallback and crash blocklisting.

**Important symbols/config**
- Interface/proxy setup:
  - `ScreencastIface`, `IntrospectIface`, and Mutter sub-interfaces loaded from XML.
  - Proxy wrappers: `IntrospectProxy`, `ScreenCastProxy`, `ScreenCastSessionProxy`, `ScreenCastStreamProxy`.
- Recording defaults:
  - `DEFAULT_FRAMERATE = 30`, `DEFAULT_DRAW_CURSOR = true`.
- Pipeline strategy:
  - `PIPELINES` list with HW/SW variants, output extensions (`mp4`/`webm`), `%F` and `%T` substitution.
  - `PIPELINE_BLOCKLIST_FILENAME` persisted under user runtime dir to skip crash-prone pipelines on next run.
- State machines:
  - `PipelineState` (`INIT`, `STARTING`, `PLAYING`, `FLUSHING`, `STOPPED`, `ERROR`).
  - `SessionState` (`INIT`, `ACTIVE`, `STOPPED`).
- Core classes/methods:
  - `Recorder`: per-sender/per-recording lifecycle, bus message handling, fallback progression.
  - `ScreencastService.canScreencast()`: hard gate for required Gst elements.
  - D-Bus handlers: `ScreencastAsync`, `ScreencastAreaAsync`, `StopScreencastAsync`.

**Dependencies**
- GI modules: `Gio`, `GLib`, `Gst 1.0`, `Gtk 4.0`.
- Local framework/helpers:
  - `ServiceImplementation` base class.
  - D-Bus errors/types: `ScreencastErrors`, `ScreencastError`.
  - XML loaders and signal emitter utility.
- External services:
  - Mutter `org.gnome.Mutter.ScreenCast` for session/stream creation.
  - Shell introspection `org.gnome.Shell.Introspect` for screen dimensions.

**Integration role**
- Acts as adapter between GNOME Shell D-Bus clients and Mutter+GStreamer backend.
- Enforces one active recorder per D-Bus sender and emits an `Error` D-Bus signal on fatal runtime failures.
- Applies lockdown policy (`org.gnome.desktop.lockdown:disable-save-to-disk`) before recording.

**Risks**
- `_tryNextPipeline()` uses recursive retries (safe with small pipeline set, but still recursive control flow).
- Custom pipeline option (`options['pipeline']`) is accepted and parsed; malformed/unsafe strings can cause startup failure.
- `_senders` map is initialized but unused in shown code (possible dead/legacy state).
- Stop path returns success even if `stopRecording()` throws (error logged, but API resolves `(true)` once recorder existed).
- Silent capability gating in constructor/main can make “feature unavailable” diagnosis harder without logs.

**Study notes**
- Reliability design is notable: preemptively blocklist active pipeline before start, then clear on clean EOS/non-pipeline error.
- Startup success is tied to Gst bus transition to `PLAYING`; async state transitions are first-class.
- File naming supports `%d`/`%t` escapes and preserves backward compatibility by stripping deprecated `.webm` suffix from template.

