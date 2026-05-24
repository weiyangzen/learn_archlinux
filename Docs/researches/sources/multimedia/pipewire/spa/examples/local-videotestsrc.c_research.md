# Research: sources/multimedia/pipewire/spa/examples/local-videotestsrc.c

Source group: `group-025545-71dbe6c9f573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/spa/examples/adapter-control.c`
- **Purpose:** End-to-end SPA audio graph demo: `audiotestsrc -> audioadapter -> audioadapter -> alsa-pcm-sink`, with periodic fade-in/fade-out volume ramps.
- **Important symbols/config:** `struct data` (graph, node pointers, IO, ramp state), `MIN_LATENCY`, `CONTROL_BUFFER_SIZE`, `DEFAULT_*` ramp/device/mode constants, `NATIVE` vs `NON_NATIVE`, `scale` (`linear`/`cubic`), CLI options in `main`.
- **Dependencies:** SPA support/system/loop/log interfaces, SPA graph+node APIs, plugins loaded via `dlopen` (`libspa-support`, `libspa-audiotestsrc`, `libspa-audioconvert`, `libspa-alsa`), `pthread`, `math`, `dl`.
- **Integration role:** Advanced example showing two control styles for volume ramping: control-port sequence injection (`NON_NATIVE`) versus adapter property ramp params (`NATIVE`).
- **Risks:** Time-unit ambiguity (`volume_ramp_step_time` comments/help mention nanoseconds, defaults/comments imply milliseconds); hardcoded 48k assumptions in sample/time conversion; handle/library lifetime not cleaned up; long `sleep(1000)` demo loop; fixed runway logic tied to `1024`; minimal validation around ramp math (`-1` sentinel, potential odd behavior).
- **Study notes:** Compare `fade_in/fade_out/do_fade` and `on_sink_node_ready` to understand event-driven control updates; this file is the best reference for SPA control sequences on a control port.

### FILE: `sources/multimedia/pipewire/spa/examples/example-control.c`
- **Purpose:** Minimal audio control example that modulates `audiotestsrc` frequency/volume continuously and plays through ALSA sink.
- **Important symbols/config:** `update_props()` builds `SPA_CONTROL_Properties` sequence using sinusoidal `freq_accum`/`volume_accum`; shared `source_sink_io`; `BUFFER_SIZE`, `MIN_LATENCY`.
- **Dependencies:** SPA support/system/loop, SPA graph/node/control POD APIs, `audiotestsrc` + `alsa` plugins, `pthread`, `math`.
- **Integration role:** Baseline/control-focused predecessor to `adapter-control`; demonstrates dynamic property control without adapter/native ramp feature complexity.
- **Risks:** Resource cleanup is minimal (dl handles, allocated buffers); callbacks ignore `status` argument; fixed format/buffer assumptions; long blocking run (`sleep(1000)`).
- **Study notes:** Good first read for understanding SPA control POD construction before tackling adapter control modes.

### FILE: `sources/multimedia/pipewire/spa/examples/local-libcamera.c`
- **Purpose:** Local SPA-only camera source demo using `libspa-libcamera`, rendering frames with SDL.
- **Important symbols/config:** `WIDTH/HEIGHT` (640x480), `MAX_BUFFERS`, `USE_BUFFER` toggle, `on_source_ready()` frame path, optional explicit buffer path (`sdl_alloc_buffers`) vs node-allocated buffers.
- **Dependencies:** SPA support/system/loop + libcamera source plugin, SDL2 rendering, `mmap` for fd-backed buffer mapping.
- **Integration role:** Shows video capture and presentation pipeline from SPA source node to UI loop without PipeWire daemon graph management.
- **Risks:** Error paths can leave SDL textures/locks/maps partially handled; assumes YUY2 and fixed dimensions; partial cleanup only (`SDL_DestroyRenderer`, not full texture/window teardown); runtime requires camera id argument and libcamera availability.
- **Study notes:** Key comparison point with `local-v4l2.c`; same rendering/control pattern, different source backend and buffer typing.

### FILE: `sources/multimedia/pipewire/spa/examples/local-v4l2.c`
- **Purpose:** SPA-only V4L2 capture example displayed via SDL.
- **Important symbols/config:** `MAX_BUFFERS`, `LOOP_TIMEOUT_MS`, format fixed to YUY2 `320x240@25`; device prop defaults to `/dev/video0`; `use_buffer=true` in `main`.
- **Dependencies:** SPA support/system/loop, v4l2 SPA plugin (`libspa-v4l2`), SDL2, `mmap`.
- **Integration role:** Linux camera-device counterpart to libcamera example; useful for raw V4L2 plugin behavior and buffer negotiation.
- **Risks:** Hardcoded frame copy height `240`; minimal cleanup and lock/unlock robustness; callbacks return `-EINVAL` on transient IO mismatch (can be noisy/fragile depending on caller behavior); assumes device and pixel format support.
- **Study notes:** Focus on `setup_buffers/negotiate_formats/on_source_ready` for SPA buffer lifecycle and CPU copy path.

### FILE: `sources/multimedia/pipewire/spa/examples/local-videotestsrc.c`
- **Purpose:** SPA-only synthetic video generator (`videotestsrc`) rendered with SDL; optional pattern selection from CLI.
- **Important symbols/config:** `WIDTH/HEIGHT` 640x480, RGB format, `USE_BUFFER=true`, `SPA_PROP_patternType`, `loop_utils` support included in `support[]`.
- **Dependencies:** SPA support/system/loop/loop-utils, videotestsrc plugin, SDL2.
- **Integration role:** Deterministic video-source testbed (no physical camera dependency), useful for validating buffer/render path and format negotiation.
- **Risks:** `argv[1]` accessed without checking `argc > 1`; resource cleanup incomplete; fixed format/dimensions; buffer-data type uses DmaBuf markers for SDL memory in explicit path (demo-oriented, backend expectations may vary).
- **Study notes:** Best file for reproducible video pipeline debugging because source content is synthetic and configurable.

### FILE: `sources/multimedia/pipewire/spa/examples/meson.build`
- **Purpose:** Builds SPA example executables conditionally based on feature options and dependency availability.
- **Important symbols/config:** `spa_examples` ordered list; build gates (`examples`, `spa-plugins` options); `spa_examples_extra_deps` map (`sdl_dep`, `libcamera_dep`).
- **Dependencies:** Core link deps for all examples: `spa_dep`, `dl_lib`, `pthread_lib`, `mathlib`; per-target extras.
- **Integration role:** Declares these files as installed test executables under `examples/spa`, and ensures only satisfiable targets are built.
- **Risks:** Silent skip behavior for missing optional deps can hide why binaries are absent unless build logs are inspected.
- **Study notes:** Manifest order matches pedagogical complexity progression (audio control -> camera/video backends).

