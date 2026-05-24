# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/test-cleanup.c

Source group: `group-025155-c2beb184ee98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/meson.build)
- **Purpose:** Defines RTSP server test build/registration for this subproject.
- **Important symbols/configuration:** Early `subdir_done()` when `tests` option is disabled, `static_build` is true, or host is Windows (`FIXME` notes Windows check support gap). Conditionally includes `subdir('check')` only when `gstcheck_dep.found()`. Builds `test-cleanup` and `test-reuse` executables with `gst_rtsp_server_dep`, then registers both with Meson `test()`.
- **Dependencies:** Meson options/environment (`tests`, `static_build`, `host_machine`), `gstcheck_dep`, `gst_rtsp_server_dep`.
- **Integration role:** Gatekeeper that decides whether these runtime lifecycle tests are compiled and run in CI/local test flows.
- **Risks:** Platform/test-matrix blind spot on Windows; conditional `gstcheck_dep` branch means some checks may silently not run depending on dependency resolution.
- **Study notes:** This file encodes test eligibility policy more than test logic; useful first stop when tests appear “missing.”

### [sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/test-cleanup.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/test-cleanup.c)
- **Purpose:** Minimal lifecycle smoke test: create RTSP server, attach to main context, run briefly, detach and unref cleanly.
- **Important symbols/configuration:** `timeout()` quits loop after 2 seconds; `gst_rtsp_server_set_service(server, "0")` asks OS for any free port (parallel-test friendly); `gst_rtsp_server_attach(server, NULL)` returns source ID used later by `g_source_remove(id)`.
- **Dependencies:** GStreamer core init (`gst_init`), RTSP server API (`gst/rtsp-server/rtsp-server.h`), GLib main loop/timer/source APIs.
- **Integration role:** Verifies basic attach/run/detach path doesn’t fail and can be cleaned up in a short-lived process.
- **Risks:** No explicit assertion beyond attach success; timing-based behavior (2s) can hide latent issues; does not validate leak-free behavior directly.
- **Study notes:** Core contract shown here: attach returns GLib source ID; detach is via `g_source_remove`, not a dedicated RTSP detach API.

### [sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/test-reuse.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/test-reuse.c)
- **Purpose:** Exercises repeated detach/reattach cycles on the same `GstRTSPServer` instance to validate reuse.
- **Important symbols/configuration:** `TIMEOUT` (2s), global `rounds = 3`, global `id` and `server`; `timeout_1()` removes current source and schedules reattach; `timeout_2()` decrements rounds, reattaches while rounds remain, otherwise quits loop; service `"0"` again avoids fixed-port contention.
- **Dependencies:** Same stack as `test-cleanup.c` (GStreamer + GLib main loop/source/timer).
- **Integration role:** Regression-style lifecycle test for robustness of repeated attach/remove operations in one process.
- **Risks:** Reattach path does not check `gst_rtsp_server_attach()` failure inside `timeout_2`; global mutable state is simple but brittle pattern; timer-driven sequencing may be flaky under heavy load.
- **Study notes:** Demonstrates intended operational pattern for server reuse across multiple runtime windows without reconstructing the server object.

