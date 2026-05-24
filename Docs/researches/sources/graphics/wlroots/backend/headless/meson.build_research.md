# Research: sources/graphics/wlroots/backend/headless/meson.build

Source group: `group-022272-498ad1335aec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/backend/headless/backend.c`

- **Purpose**: Implements the headless `wlr_backend` lifecycle (create/start/destroy) and type checks/casts between generic `wlr_backend` and `wlr_headless_backend`.
- **Important symbols/config**
  - `headless_backend_from_backend()`: checked downcast via `wlr_backend_is_headless()`.
  - `backend_start()`: logs startup, emits `new_output` for already-added headless outputs, marks `started=true`.
  - `backend_destroy()`: calls `wlr_backend_finish()`, destroys all outputs, unregisters event-loop destroy listener, frees backend.
  - `wlr_headless_backend_create()`: initializes impl, sets buffer caps (`DATA_PTR`, `DMABUF`, `SHM`), registers event-loop destroy listener, enables `features.timeline`.
  - `wlr_backend_is_headless()`: impl-pointer identity check.
- **Dependencies**
  - wlroots backend/output interfaces and logging.
  - Wayland list/listener/event-loop APIs (`wl_list_*`, `wl_event_loop_add_destroy_listener`, `wl_signal_emit_mutable`).
- **Integration role**
  - Core adapter allowing wlroots to run without real display hardware, while still exposing outputs and presentation flow to compositor code.
- **Risks / notes**
  - `backend_destroy()` has a `if (!wlr_backend)` guard after immediate dereference path; effectively redundant in normal use.
  - Emitting existing outputs in `backend_start()` means output creation order vs backend start affects when listeners first see outputs.
- **Study notes**
  - Track interaction with `output.c`: backend owns output list; output destructor removes itself from list and timer source.

## `sources/graphics/wlroots/backend/headless/meson.build`

- **Purpose**: Registers headless backend sources in build graph.
- **Important symbols/config**
  - Adds `backend.c` and `output.c` to `wlr_files`.
- **Dependencies**
  - Meson variable `wlr_files` defined by parent build.
- **Integration role**
  - Ensures headless backend code is compiled into wlroots.
- **Risks / notes**
  - Minimal file; risk is mainly omission/addition drift if new headless source files are introduced but not listed.
- **Study notes**
  - Useful checkpoint when tracing whether headless code is part of a given build target.

## `sources/graphics/wlroots/backend/headless/output.c`

- **Purpose**: Implements headless `wlr_output` behavior: creation, state validation/commit, frame signaling, and destruction.
- **Important symbols/config**
  - `SUPPORTED_OUTPUT_STATE`: allows `BACKEND_OPTIONAL`, `BUFFER`, `ENABLED`, `MODE`.
  - `output_test()`: rejects unsupported committed fields, validates custom mode, marks layers accepted (see risk below).
  - `output_commit()`: applies refresh from custom mode, schedules synthetic present event + frame timer when output is enabled.
  - `output_update_refresh()`: sets `frame_delay = 1000000 / refresh` (default refresh fallback).
  - `signal_frame()`: timer callback sending `wlr_output_send_frame()`.
  - `wlr_headless_add_output()`: alloc/init output, assigns name/description (`HEADLESS-%zu`), inserts into backend list, emits `new_output` if backend already started.
  - `wlr_output_is_headless()`: impl-pointer identity check.
- **Dependencies**
  - wlroots output core (`wlr_output_init/finish/destroy`, state helpers, present/frame APIs).
  - Wayland event loop/timer and linked-list primitives.
- **Integration role**
  - Provides synthetic output timing/presentation path for testing, CI, remote rendering flows, or non-hardware compositor operation.
- **Risks / notes**
  - Potential inconsistency: `output_test()` handles `WLR_OUTPUT_STATE_LAYERS`, but `SUPPORTED_OUTPUT_STATE` does not include `LAYERS`; this can make layer-handling block unreachable.
  - `last_output_num` is static-global and monotonic across backend instances; no reset/thread-safety guarantees.
  - Cursor APIs are no-op success (`set_cursor`/`move_cursor`), which may hide unsupported cursor behavior in tests.
- **Study notes**
  - Frame production is timer-driven, not vblank-driven; timing semantics differ from hardware backends.
  - Present event uses `commit_seq + 1`, indicating deferred/synthetic presentation model.

