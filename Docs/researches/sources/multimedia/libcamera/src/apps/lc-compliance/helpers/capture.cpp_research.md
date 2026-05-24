# Research: sources/multimedia/libcamera/src/apps/lc-compliance/helpers/capture.cpp

Source group: `group-025386-d81130cdfe64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/apps/lc-compliance/helpers/capture.cpp`

**Purpose**
- Implements a small test-oriented capture harness around `libcamera::Camera` for lc-compliance.
- Covers configuration, buffer/request setup, request queue/requeue loop, and teardown with validation checks.

**Important symbols / behavior**
- `Capture::configure(Span<StreamRole>)`
  - Generates camera config for requested roles, skips test if unsupported.
  - Forces all streams’ `bufferCount` to the maximum seen among streams.
  - Validates config and expects colorspace to be set per stream.
  - Applies config to camera and stores it in `config_`.
- `Capture::run(captureLimit, queueLimit)`
  - Resets counters, creates local `EventLoop`, starts camera path, queues initial requests, runs loop, then stops.
  - Postconditions assert capture/queue count bounds.
- `Capture::start()`
  - Requires valid config and no prior allocations/requests.
  - Creates `bufferCount` requests, allocates buffers per stream, binds one buffer per request per stream.
  - Connects `camera_->requestCompleted` to `requestComplete`, then starts camera.
- `Capture::requestComplete(Request *)`
  - Increments capture count; exits loop when limit reached.
  - Verifies request completion status, reuses buffers, requeues request; exits loop with `-EINVAL` on queue failure.
- `Capture::stop()`
  - Stops camera, disconnects signal, clears requests, frees stream buffers.

**Dependencies**
- `libcamera` core types: `Camera`, `CameraConfiguration`, `StreamConfiguration`, `Request`, `FrameBufferAllocator`.
- lc-compliance `EventLoop` helper (`../common/event_loop.h`).
- GoogleTest macros (`ASSERT_*`, `EXPECT_*`, `GTEST_SKIP()`).
- C++ STL (`optional`, `vector`, `unique_ptr`, `shared_ptr`, `max_element`).

**Integration role**
- Acts as reusable plumbing for compliance tests that need deterministic capture runs without duplicating setup/queue/teardown code.
- Encodes expected libcamera behavior as test assertions (valid config, successful start/queue, completion status).

**Risks / edge cases**
- Uses `assert()` for some invariants; in release builds these checks may vanish.
- `queueLimit` must be `>= bufferCount` (else test skip), so low-depth stress scenarios are intentionally not covered.
- Assumes `loop_` is valid while callbacks arrive; design relies on synchronous lifecycle (`run()` local loop + `stop()`).
- On request requeue failure, loop exits with error but cleanup still depends on subsequent `stop()` path.

**Study notes**
- Key pattern: allocate once, `Request::reuse(Request::ReuseBuffers)` on completion, then requeue.
- Counter semantics: `captureCount_` counts completions, `queueCount_` counts successful enqueues; postchecks ensure logical ordering.
- Good reference for signal-driven capture loop construction in libcamera test code.

---

### FILE: `sources/multimedia/libcamera/src/apps/lc-compliance/helpers/capture.h`

**Purpose**
- Declares `Capture` helper class API and state for compliance capture runs.

**Important symbols / configuration**
- Public API:
  - `Capture(std::shared_ptr<libcamera::Camera>)`
  - `void configure(Span<const StreamRole>)`
  - `void run(unsigned int captureLimit, std::optional<unsigned int> queueLimit = {})`
- Private operations:
  - `start()`, `stop()`, `queueRequest(Request *)`, `requestComplete(Request *)`.
- State:
  - Camera handle, `FrameBufferAllocator`, owned `CameraConfiguration`, request pool.
  - Event loop pointer and run-time counters/limits.
- `LIBCAMERA_DISABLE_COPY_AND_MOVE(Capture)` prevents copying/moving capture sessions.

**Dependencies**
- `libcamera/libcamera.h` for all camera primitives.
- Local event loop helper (`../common/event_loop.h`).
- Standard C++ memory/optional containers.

**Integration role**
- Defines the stable interface used by lc-compliance tests to drive multi-stream capture scenarios with optional queue depth control.

**Risks / design constraints**
- `EventLoop *loop_` is non-owning and only valid during `run()`.
- Class state is mutable across `configure()/run()` cycles; correctness depends on strict lifecycle ordering.
- No explicit thread-safety contract in interface.

**Study notes**
- Header cleanly separates “test user” API (`configure`, `run`) from internal pipeline steps, making it a good map before reading implementation.
- Member layout reflects capture lifecycle phases: config -> allocation/requests -> loop/counters.

