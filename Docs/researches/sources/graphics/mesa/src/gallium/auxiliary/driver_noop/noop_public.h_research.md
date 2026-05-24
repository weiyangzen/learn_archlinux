# Research: sources/graphics/mesa/src/gallium/auxiliary/driver_noop/noop_public.h

Source group: `group-020975-c25c0215bd2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/driver_noop/noop_pipe.c`

**Purpose**
- Implements a Gallium `pipe_screen`/`pipe_context` wrapper that turns rendering/compute into no-ops while preserving API surface and basic object lifetimes.
- Activated by `GALLIUM_NOOP` (`DEBUG_GET_ONCE_BOOL_OPTION(noop, "GALLIUM_NOOP", false)`); otherwise returns original screen unchanged.

**Important symbols / configuration**
- `struct noop_pipe_screen`: wrapper screen with `oscreen` (real underlying screen) and transfer slab pool.
- `noop_screen_create(oscreen)`: main entry; installs noop callbacks, copies caps/shader/nir options from `oscreen`.
- `noop_create_context`: builds minimal `pipe_context`, uploads via `u_upload_create_default`, optionally wraps in threaded context if `PIPE_CONTEXT_PREFER_THREADED`.
- Resource path:
  - `noop_resource_create`: allocates host-side byte buffer based on format stride × dimensions.
  - `noop_resource_create_with_modifiers` / `noop_resource_from_handle`: create real resource first, then mirror into noop resource.
- Fence/query behavior:
  - Queries always succeed and return zero.
  - Fences are synthetic `pipe_reference` objects; `fence_finish` always true.
- Many operations intentionally empty (`clear`, `blit`, copy, subdata, barriers, etc.).

**Dependencies**
- Gallium core interfaces: `pipe_context`, `pipe_screen`, `pipe_resource`, query/fence APIs.
- Utility layers: threaded context/resource/query, upload manager, format helpers, slab allocator, reference counting.
- Delegates select capabilities to `oscreen` (format checks, memory info, dmabuf/modifier queries, UUID/LUID, NIR finalize, shader cache).

**Integration role**
- Test/debug shim to keep frontends/state trackers running without GPU side effects.
- Preserves compatibility contracts by exposing near-complete callback table and copying advertised caps from real driver.
- Useful for plumbing validation, command-stream overhead studies, or isolating frontend logic.

**Risks / edge cases**
- `noop_resource_create_with_modifiers` / `noop_resource_from_handle` do not null-check underlying `result` before passing to `noop_resource_create` (potential null deref on failure).
- `noop_get_sparse_texture_virtual_page_size` forwards with `screen` instead of `oscreen` in call arguments; likely accidental mismatch risk.
- `noop_screen_create` checks `screen->create_fence_win32` instead of `oscreen->create_fence_win32`; wrapper may never be installed.
- `noop_transfer_map` returns base `nresource->data` without box offset math; correctness depends on callers not relying on precise mapped pointer layout.
- No real synchronization or execution; consumers expecting timing/progress semantics can get misleading success.

**Study notes**
- Read together with `noop_state.c`: this file handles object/context/screen/resource lifecycle; state file handles draw/state entrypoints.
- Compare with other Gallium “null/soft” drivers to understand minimum callback contract vs optional delegated callbacks.
- Good reference for threaded-context integration (`threaded_context_create` options: custom fence creation/resource-busy checks).

---

### `sources/graphics/mesa/src/gallium/auxiliary/driver_noop/noop_public.h`

**Purpose**
- Public C header exposing noop driver entrypoint.

**Important symbols / configuration**
- `PUBLIC struct pipe_screen *noop_screen_create(struct pipe_screen *screen);`
- C++ guard via `extern "C"`.

**Dependencies**
- Forward declaration of `struct pipe_screen`; relies on Gallium headers in implementation units.

**Integration role**
- Lightweight boundary for other Mesa/Gallium components to wrap an existing screen with noop behavior.

**Risks**
- Minimal; only declaration surface. ABI/signature drift risk if implementation changes without header sync.

**Study notes**
- Treat as stable API hook for enabling noop wrapping in driver bring-up paths.

---

### `sources/graphics/mesa/src/gallium/auxiliary/driver_noop/noop_state.c`

**Purpose**
- Installs no-op implementations for almost all state-setting and draw/dispatch callbacks on `pipe_context`.

**Important symbols / configuration**
- `noop_init_state_functions(ctx)`: central function table initializer.
- State object creation functions (`noop_create_*`) generally return tiny allocated tokens (`MALLOC(1)`), sufficient for bind/delete lifecycle.
- Object wrappers with real ref semantics:
  - `noop_create_sampler_view` / `noop_sampler_view_destroy`
  - `noop_create_stream_output_target` / destroy
- Execution entrypoints (`draw_vbo`, `draw_vertex_state`, `launch_grid`, mesh tasks) do nothing.
- Bindless handles return fixed dummy values (`create_texture_handle -> 1`, `create_image_handle -> 2`).
- Reset/resource APIs return benign values (`PIPE_NO_RESET`, `resource_commit -> true`).

**Dependencies**
- Gallium state/draw interfaces and `u_default_sampler_view_release`.
- Pipe reference/resource helpers for correct refcount behavior despite no execution.

**Integration role**
- Completes the noop `pipe_context` contract so higher layers can create/bind/delete state and issue draws without null function pointers or crashes.
- Keeps resource/view lifetime handling mostly valid while dropping all GPU work.

**Risks / edge cases**
- Dummy handles are constant and non-unique; code assuming uniqueness may behave oddly in diagnostics/tests.
- All execution, barriers, and conditionals are ignored; race/order bugs can be masked during testing.
- `MALLOC(1)` token states carry no validation data; invalid state combinations won’t be detected.

**Study notes**
- This file is primarily contract-satisfaction code; focus on which callbacks are intentionally semantic no-ops versus those maintaining ownership/refcount invariants.
- Useful for identifying the minimum viable `pipe_context` implementation expected by Gallium frontends.

