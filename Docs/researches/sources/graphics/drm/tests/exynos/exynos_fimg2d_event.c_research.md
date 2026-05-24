# Research: sources/graphics/drm/tests/exynos/exynos_fimg2d_event.c

Source group: `group-020536-58bfdc92ebc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/tests/exynos/exynos_fimg2d_event.c`

- **Purpose**
  - Stress/event-handling test for Exynos FIMG2D async job completion.
  - Queues many random `g2d_solid_fill` operations and validates completion via DRM event callbacks.

- **Important symbols / configuration**
  - `struct g2d_job { id, busy }`: lightweight in-flight job tracking.
  - `struct exynos_evhandler`: wraps `pollfd` + `exynos_event_context`.
  - `g2d_event_handler(...)`: callback clears `job->busy` when kernel signals completion.
  - `threadfunc(...)`: polling loop (`poll(..., timeout=0)` + `usleep(500)`) dispatching `exynos_handle_event`.
  - `g2d_work(...)`: random rectangle generation, `g2d_config_event(ctx, job)`, then `g2d_solid_fill` + `g2d_exec`.
  - CLI: `-i` iterations (required), `-j` jobs (default 4), `-w/-h` buffer dimensions (default 4096, max 4096).

- **Dependencies**
  - libdrm entry points: `drmOpen`, `drmClose`.
  - Exynos userspace interfaces: `exynos_device_*`, `exynos_bo_*`, `exynos_handle_event`.
  - FIMG2D API: `g2d_init/fini`, `g2d_solid_fill`, `g2d_exec`, `g2d_config_event`.
  - POSIX threads + polling.

- **Integration role**
  - Acts as a concurrency/event-path regression test in Exynos DRM test suite.
  - Specifically validates that userspace drains completion events before destroying BOs.

- **Risks / caveats**
  - Busy-wait style loops (`usleep(500)`) can hide timing bugs and waste CPU.
  - No synchronization primitives for `busy/stop` fields (data races in strict memory-model terms).
  - `g2d_work` always returns `0` even on internal error path after printing failure.
  - Event thread ignores `poll` errors/hangups beyond `continue`, so persistent failure can stall progress.

- **Study notes**
  - Key behavioral contract: **must wait for all jobs before BO teardown** (comment documents kernel GEM lookup/allocation failures otherwise).
  - Good file to study Exynos event callback plumbing (`exynos_event_context` versioning + handler registration).

---

## `sources/graphics/drm/tests/exynos/exynos_fimg2d_perf.c`

- **Purpose**
  - Micro-benchmark utility for FIMG2D fill throughput/latency.
  - Measures execution time for simple single-op and multi-op batched command submission.

- **Important symbols / configuration**
  - `output_mathematica` toggled by `-M`: prints `{ {pixels,time}, ... }` tuples for plotting.
  - `fimg2d_perf_simple(...)`: one random fill per iteration, times around `g2d_exec`.
  - `fimg2d_perf_multi(...)`: builds batch of random fills then one `g2d_exec`; reports total pixels vs time.
  - Shared defaults: `iters` required, `batch=3`, `bufw/bufh=4096`.
  - Buffer size validation enforces `2..4096`.

- **Dependencies**
  - Same Exynos + FIMG2D stack as event test (`exynos_device`, `exynos_bo`, `g2d_*`).
  - `clock_gettime(CLOCK_MONOTONIC)` for timing.

- **Integration role**
  - Performance characterization tool for command submission path and batching effects.
  - Produces raw datapoints suitable for external analysis (especially with `-M`).

- **Risks / caveats**
  - Output label says `usecs` but computed unit is **nanoseconds** (`1e9` scale).
  - Timing window includes userspace submission + kernel completion semantics of `g2d_exec`; not isolated hardware-only time.
  - `srand(time(NULL))` per test run limits reproducibility unless seed is externally controlled.
  - Reuses one BO for all ops; does not measure multi-buffer contention scenarios.

- **Study notes**
  - Compare `simple` vs `multi` to understand batching overhead amortization.
  - Useful baseline when investigating regressions in Exynos 2D engine or libdrm-exynos command path.

---

## `sources/graphics/drm/tests/exynos/exynos_fimg2d_test.c`

- **Purpose**
  - Interactive functional test app that displays FIMG2D results on a real DRM/KMS output.
  - Exercises mode setup + framebuffer scanout plus multiple 2D operations.

- **Important symbols / configuration**
  - `struct connector` + `connector_find_mode(...)`: parses `-s` target (`connector[@crtc]:mode`) and resolves connector/mode/encoder/crtc.
  - `drm_set_crtc(...)`: binds created framebuffer to selected CRTC.
  - `exynos_create_buffer(...)`: alloc + map GEM BO.
  - `create_checkerboard_pattern(...)`: generates random-color tiled pattern.
  - Operation tests:
    - `g2d_solid_fill_test`
    - `g2d_copy_test` (GEM or USERPTR source)
    - `g2d_move_test` (animated block moves)
    - `g2d_copy_with_scale_test`
    - `g2d_checkerboard_test`
    - `g2d_blend_test` behind `#ifdef EXYNOS_G2D_USERPTR_TEST`.
  - Main flow pauses between tests via `wait_for_user_input`.

- **Dependencies**
  - DRM/KMS APIs: `drmModeGetResources`, `drmModeGetConnector`, `drmModeSetCrtc`, `drmModeAddFB2`, `drmModeRmFB`.
  - Exynos device/BO APIs + FIMG2D operations (`g2d_copy`, `g2d_move`, `g2d_copy_with_scale`, etc.).
  - Uses both `rand()` and `random()` for color/step randomness.

- **Integration role**
  - End-to-end sanity test across display pipeline and 2D accelerator in one executable.
  - Demonstrates expected usage patterns of libdrm-exynos + FIMG2D APIs for real scanout buffers.

- **Risks / caveats**
  - USERPTR path explicitly documented as unsafe on kernels without Exynos IOMMU; blend test disabled by default for corruption/crash risk.
  - `connector_find_mode` stores `c->mode` pointer into connector-owned memory and may leak/free inconsistently; lifetime handling is fragile.
  - Some command return values are weakly handled (`g2d_exec` return ignored in a few places).
  - Interactive design (`getchar`) makes it unsuitable for unattended CI.

- **Study notes**
  - Good reference for minimal KMS setup + Exynos BO-backed ARGB8888 framebuffer.
  - Safety comment around USERPTR is an important historical kernel/userspace contract note.

---

## `sources/graphics/drm/tests/exynos/meson.build`

- **Purpose**
  - Build definitions for Exynos FIMG2D test executables under Meson.

- **Important symbols / configuration**
  - `inc_exynos = include_directories('../../exynos')`.
  - Defines three executables:
    - `exynos_fimg2d_test`
    - `exynos_fimg2d_perf`
    - `exynos_fimg2d_event`
  - Shared build settings: `c_args : libdrm_c_args`, include dirs `[inc_root, inc_drm, inc_exynos]`, link libs `[libdrm, libdrm_exynos]`, `dependencies : dep_threads`, conditional install `with_install_tests`.

- **Dependencies**
  - Internal project vars/targets: `inc_root`, `inc_drm`, `libdrm`, `libdrm_exynos`, `dep_threads`, `with_install_tests`.

- **Integration role**
  - Registers Exynos test tools in overall libdrm test build/install pipeline.

- **Risks / caveats**
  - No per-target feature guards shown here; assumes Exynos/libdrm-exynos support is available when this subdir is built.
  - Thread dependency included for all three executables (needed for event test; others may inherit uniformly for simplicity).

- **Study notes**
  - Straightforward Meson pattern for small test binaries sharing common include/link settings.

