# Research: sources/desktop/plasma-workspace/applets/cameraindicator/autotests/videosource.cpp

Source group: `group-012432-61b435198bf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/cameraindicator/autotests/CMakeLists.txt`

- **Purpose:** Builds two PipeWire helper executables used by camera indicator autotests: `pipewiremockcamera` (source node) and `pipewirecameraplay` (playback/client node).
- **Important symbols/configuration:**
  - `if(NOT TARGET PkgConfig::PipeWire) return()`: hard gate; test helpers are not built without discovered PipeWire pkg-config target.
  - `add_executable(pipewiremockcamera videosource.cpp)`
  - `add_executable(pipewirecameraplay videoplay.cpp)`
  - Both link only to `PkgConfig::PipeWire`.
- **Dependencies:** CMake + pkg-config integration for PipeWire target export.
- **Integration role:** Provides standalone binaries likely invoked by higher-level autotest logic to simulate camera source/consumer behavior.
- **Risks:** Silent early `return()` can skip this test surface on misconfigured environments, reducing coverage without failing configure.
- **Study notes:** Track where these binaries are launched in test scripts/C++ tests to understand expected lifecycle and assertions.

## FILE: `sources/desktop/plasma-workspace/applets/cameraindicator/autotests/videoplay.cpp`

- **Purpose:** Minimal PipeWire video input client that connects to a specific node id and runs a main loop, mainly for test orchestration/connection behavior.
- **Important symbols/configuration:**
  - `Data { pw_main_loop*, pw_stream* }` stores runtime handles.
  - `stream_events.state_changed = on_stream_state_changed`, `process = on_process` (no frame handling).
  - On `PW_STREAM_STATE_PAUSED`, it calls `pw_stream_set_active(..., true)` because stream is started with `PW_STREAM_FLAG_INACTIVE`.
  - `pw_stream_connect(... PW_DIRECTION_INPUT, std::strtol(argv[1], ...), flags, params, 0)`.
  - Stream properties: media type/category/role = `Video`/`Playback`/`Test`.
- **Dependencies:** PipeWire core API, SPA utility headers (`spa_strerror`, pod/latency/props includes), POSIX signals.
- **Integration role:** Acts as a consumer peer for mock camera source tests; validates connect/state transitions and activation flow.
- **Risks:**
  - `argv[1]` is used without `argc` validation; potential crash/UB if missing argument.
  - `on_process` is empty, so data-path correctness is not validated.
  - No explicit handling for `PW_STREAM_STATE_ERROR` besides eventual state logging.
- **Study notes:** Confirm caller guarantees node-id argument and whether tests only need control-plane behavior (not pixel validation).

## FILE: `sources/desktop/plasma-workspace/applets/cameraindicator/autotests/videosource.cpp`

- **Purpose:** Creates a mock PipeWire `Video/Source` node (“KDE Camera”) and drives periodic processing via timer-triggered stream processing.
- **Important symbols/configuration:**
  - `Data` holds loop/context/core/stream/timer plus `res`.
  - Stream properties advertise camera identity:
    - `PW_KEY_MEDIA_CLASS = "Video/Source"`
    - `PW_KEY_MEDIA_CATEGORY = "Capture"`
    - `PW_KEY_MEDIA_ROLE = "Camera"`
    - `PW_KEY_NODE_NICK = "KDE Camera"`
  - Format enum param advertises raw RGB video:
    - size range `1x1 .. 4096x4096`, default `320x240`
    - framerate `25/1`
  - Connect flags: `PW_STREAM_FLAG_DRIVER | PW_STREAM_FLAG_MAP_BUFFERS`, direction `PW_DIRECTION_OUTPUT`.
  - Timer callback calls `pw_stream_trigger_process`; streaming state enables ~40ms interval.
- **Dependencies:** PipeWire (`pw_context`, `pw_core`, `pw_stream`, loop/timer APIs), SPA video format/pod builder helpers, POSIX signals, errno.
- **Integration role:** Test-side synthetic camera source to expose a discoverable node id and lifecycle for camera indicator/autotest clients.
- **Risks:**
  - `on_process` does nothing; no buffers are filled, so only control-plane/timing behavior is tested.
  - Several struct fields/macros (`format`, `stride`, cursor constants, `MAX_BUFFERS`) are currently unused, indicating partial/trimmed implementation.
  - `pw_stream_connect` return value is not checked; failures could be harder to diagnose.
- **Study notes:** Find downstream tests that consume printed `node id` and verify whether absence of real frame content is intentional for current coverage.

