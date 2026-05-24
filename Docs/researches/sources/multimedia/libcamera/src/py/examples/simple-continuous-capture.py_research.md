# Research: sources/multimedia/libcamera/src/py/examples/simple-continuous-capture.py

Source group: `group-025461-b7bb0a6567d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/py/examples/simple-cam.py`

**Purpose**
- End-to-end minimal libcamera Python walkthrough: enumerate cameras, configure one viewfinder stream, allocate buffers, queue requests, process metadata, and stop after `TIMEOUT_SEC`.

**Important symbols / config**
- `TIMEOUT_SEC = 3`: capture loop duration.
- `camera_name(camera)`: user-friendly naming from `Location`/`Model` properties plus camera ID.
- `main()`: full lifecycle (`CameraManager` → acquire → configure → allocate → request setup → start/event loop → stop/release).
- `process_request(request)`: prints request and per-buffer metadata, then `request.reuse()` + requeue.
- Uses `libcam.controls.Brightness = 0.5` as per-request control example.
- Uses module-global `camera` for requeue inside callback path.

**Dependencies**
- `libcamera` Python bindings (`CameraManager`, `StreamRole`, `FrameBufferAllocator`, controls/properties APIs).
- `selectors` for waiting on `cm.event_fd`.
- `time`, `sys`.

**Integration role**
- Canonical educational sample in `py/examples` showing libcamera’s request-driven model and eventfd integration from Python.

**Risks / caveats**
- Global `camera` coupling in callbacks (less robust for multi-camera or refactoring).
- `sel.select()` has no timeout; loop may block past intended 3s if no events arrive.
- No `try/finally`; failures between acquire/start and cleanup can leak camera state.
- Minimal validation/error handling (configure/queue/control support assumptions).

**Study notes**
- Key pattern: `event_fd` signals completion; `get_ready_requests()` drains ready list.
- Request reuse is central for throughput and avoiding per-frame allocations.
- Metadata surfaces both request-level controls state and per-buffer frame stats.

---

## FILE: `sources/multimedia/libcamera/src/py/examples/simple-capture.py`

**Purpose**
- Single-camera, finite-frame capture (`TOTAL_FRAMES = 30`) with CLI overrides for camera selection, pixel format, and size.

**Important symbols / config**
- CLI:
  - `-c/--camera`: index (1-based) or ID substring.
  - `-f/--format`: pixel format string for `libcam.PixelFormat`.
  - `-s/--size`: `WxH` parsed into `libcam.Size`.
- `frames_queued` / `frames_done`: tracks pipeline fill and completion.
- Request cookies set to buffer index (`cam.create_request(i)`).

**Dependencies**
- `argparse`, `selectors`, `sys`, `libcamera`.

**Integration role**
- Simpler “blocking-ish” capture loop than continuous sample; good baseline for controlled frame count and basic stream customization.

**Risks / caveats**
- Camera lookup and argument parsing errors are minimally handled; broad `except`.
- No explicit `cam_config.validate()` before `configure()`.
- Assertions (`ret > 0`, single-buffer assumption) can terminate abruptly.
- No protective cleanup on mid-run exceptions.

**Study notes**
- Demonstrates standard queue/reuse cycle: queue initial requests, process ready requests, `req.reuse()` and requeue until target frame count.
- Shows practical camera selection UX (index vs ID substring).

---

## FILE: `sources/multimedia/libcamera/src/py/examples/simple-continuous-capture.py`

**Purpose**
- Multi-camera continuous capture example with shared event loop:
  - handles camera events from `CameraManager.event_fd`,
  - handles stdin to terminate,
  - mmaps frame buffers and computes per-plane CRCs.

**Important symbols / config**
- `CameraCaptureContext`: per-camera setup state (`cam`, `reqs`, mapped buffers `mfbs`).
- `CaptureContext`:
  - `handle_camera_event()` drains ready requests.
  - `handle_request(req)`: routes by `req.cookie`, computes CRC (`binascii.crc32`), reuses/requeues request.
  - `handle_key_event()`: reads stdin and returns `False` to stop loop.
- Request cookie is camera index (`cam.create_request(idx)`) for demux across cameras.

**Dependencies**
- `libcamera`, `libcamera.utils.MappedFrameBuffer`, `selectors`, `binascii`, `sys`.

**Integration role**
- Bridges the simple single-camera examples to realistic event-driven multi-source capture and CPU-side frame inspection.

**Risks / caveats**
- Assumes each request has exactly one buffer (`assert len(buffers) == 1`).
- No zero-camera guard; silent no-op behavior depends on environment.
- stdin-driven shutdown requires interactive stdin; unsuitable for some non-interactive runs.
- Cleanup relies on normal control flow; exceptions can skip stop/release.

**Study notes**
- Good reference for multi-camera demultiplexing via request cookies.
- Shows where to insert CPU image analysis pipelines (mapped buffers) without altering capture scheduling.


