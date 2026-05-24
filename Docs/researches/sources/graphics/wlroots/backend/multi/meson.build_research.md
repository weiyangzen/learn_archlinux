# Research: sources/graphics/wlroots/backend/multi/meson.build

Source group: `group-022274-2d1caa3e090e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/backend/multi/backend.c`

- **Purpose**
  - Implements wlroots “multi backend”: a container `wlr_backend` that owns/coordinates multiple sub-backends and re-exposes them as one backend instance.
  - Handles lifecycle (`start`, `destroy`), event forwarding (`new_input`, `new_output`), output state batching (`test`, `commit`), and aggregated capability flags.

- **Important symbols / behavior**
  - `struct subbackend_state`: per-child bookkeeping (child pointer, parent pointer, listeners, list link).
  - `wlr_multi_backend_create()`: allocates, initializes base backend via `wlr_backend_init`, sets add/remove signals, hooks event-loop destroy listener.
  - `backend_impl`: binds multi backend ops (`start`, `destroy`, `get_drm_fd`, `test`, `commit`).
  - `wlr_multi_backend_add()` / `wlr_multi_backend_remove()`: attach/detach children, wire/unwire listeners, emit `backend_add`/`backend_remove`, refresh aggregated features.
  - `multi_backend_refresh_features()`: computes:
    - `buffer_caps` as intersection across children that can present buffers.
    - `features.timeline` as logical AND across DMABUF-capable children.
  - `commit()` helper:
    - Copies output states, sorts by `output->backend`, then performs one backend-level `test`/`commit` call per grouped child backend.
  - Event re-emitters: `new_input_reemit`, `new_output_reemit`.
  - Subbackend cleanup: `handle_subbackend_destroy` + `subbackend_state_destroy`.

- **Dependencies**
  - wlroots core/backend API: `wlr/backend/interface.h`, `wlr_backend_*` helpers.
  - wlroots output/buffer capability types: `wlr_output`, `wlr_buffer` flags.
  - Wayland primitives: `wl_list`, `wl_listener`, `wl_signal`, event loop destroy listener.
  - libc utilities: `qsort`, allocation, `assert`.

- **Integration role**
  - Acts as a composition layer so higher-level compositor code can treat heterogeneous backends as one backend.
  - Propagates child device/output events upward and provides aggregate capability/feature view.
  - Enables atomic-ish per-backend output commit grouping from one top-level call.

- **Risks / edge cases**
  - `multi_backend_start()` stops on first failed child start and does not roll back already-started children.
  - `commit()` uses `malloc(states_len * ...)`; with `states_len == 0`, behavior depends on allocator (`malloc(0)` may return `NULL`), potentially causing false failure.
  - `multi_backend_get_drm_fd()` returns the first child with `get_drm_fd`; result depends on insertion order when multiple candidates exist.
  - Destruction is re-entrant-sensitive: destroying one backend can destroy others; loop design accounts for this, but correctness relies on listener ordering and list integrity.
  - `wlr_multi_for_each_backend()` does not guard against callback mutating backend list during iteration.

- **Study notes**
  - Cross-read `backend/multi.h` for struct layout and public API contracts.
  - Check callers of `wlr_backend_commit/test` to confirm empty-state expectations.
  - Review wlroots tests or integration usage around multi-backend start failure and dynamic add/remove semantics.

---

### `sources/graphics/wlroots/backend/multi/meson.build`

- **Purpose**
  - Build-system registration for multi-backend implementation source.

- **Important symbols / configuration**
  - `wlr_files += files('backend.c')`: includes this unit in wlroots compilation set.

- **Dependencies / integration role**
  - No logic by itself; ensures `backend.c` is compiled and linked as part of backend subsystem.

- **Risks**
  - Minimal; if file name/path changes without updating this entry, build/link omission occurs.

- **Study notes**
  - Verify parent `meson.build` aggregates `wlr_files` into the correct library target.

