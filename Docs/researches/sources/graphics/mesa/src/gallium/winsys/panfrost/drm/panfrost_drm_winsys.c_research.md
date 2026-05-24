# Research: sources/graphics/mesa/src/gallium/winsys/panfrost/drm/panfrost_drm_winsys.c

Source group: `group-021362-e3a8c6192862`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/panfrost/drm/.clang-format`

**Purpose**
Defines local formatting policy for the Panfrost DRM winsys subtree, inheriting parent style but overriding key C formatting behaviors.

**Important symbols / configuration**
- `BasedOnStyle: InheritParentConfig`: reuse top-level Mesa style as baseline.
- `ColumnLimit: 80`: enforces narrow lines.
- `AlignConsecutiveBitFields: Consecutive`: aligns bitfield declarations for readability.
- `SpaceBeforeParens: ControlStatementsExceptControlMacros`: special spacing rule around control statements/macros.
- Large `ForEachMacros` allowlist: treats many Mesa/Panfrost iteration macros as loop constructs so clang-format doesn’t break their syntax/shape.

**Dependencies**
- Tooling dependency on `clang-format` supporting these options.
- Depends on macro names used across Mesa IR/compiler helpers (`bi_*`, `mir_*`, `nir_*`, `pan_*`, etc.).

**Integration role**
Prevents formatting churn and preserves readability/safety for macro-heavy iteration constructs in this driver area.

**Risks**
- If new foreach-like macros are added but not listed, formatting can degrade or become inconsistent.
- Option compatibility may vary with clang-format version.

**Study notes**
- This file is style infrastructure, not runtime behavior.
- The macro list gives a quick map of common iterator/build macros used in nearby code.

---

### `sources/graphics/mesa/src/gallium/winsys/panfrost/drm/meson.build`

**Purpose**
Builds the Panfrost DRM winsys component as a static library.

**Important symbols / configuration**
- Target: `libpanfrostwinsys = static_library('panfrostwinsys', ...)`
- Sources: `panfrost_drm_winsys.c`
- Includes: `inc_src`, `inc_include`, `inc_gallium`, `inc_gallium_aux`, `inc_gallium_drivers`
- Visibility: `gnu_symbol_visibility : 'hidden'`
- Dependencies: `dep_libdrm`, `idep_mesautil`

**Dependencies**
- External: `libdrm`
- Internal Mesa utility interface: `mesautil` and Gallium include trees.

**Integration role**
Packages DRM winsys glue used by Panfrost screen creation and scanout buffer handling; likely linked into higher Gallium/Panfrost driver targets.

**Risks**
- Single-source static lib means functional scope is concentrated in one C file; regressions there affect all consumers.
- Hidden symbols require explicit public API exposure via headers/call paths.

**Study notes**
- Good entry point for tracing ownership/linkage of Panfrost winsys code in Meson graph.

---

### `sources/graphics/mesa/src/gallium/winsys/panfrost/drm/panfrost_drm_public.h`

**Purpose**
Public interface header for creating Panfrost DRM-backed `pipe_screen` objects and renderonly scanout buffers.

**Important symbols / configuration**
- `panfrost_drm_screen_create(int drmFD, const struct pipe_screen_config *config)`
- `panfrost_drm_screen_create_renderonly(int fd, struct renderonly *ro, const struct pipe_screen_config *config)`
- `panfrost_create_kms_dumb_buffer_for_resource(struct pipe_resource *rsc, struct renderonly *ro, struct winsys_handle *out_handle)`
- Forward declarations for Gallium/renderonly types to keep header lightweight.

**Dependencies**
- C stdbool.
- Gallium core types (`pipe_screen`, `pipe_resource`, `winsys_handle`).
- Renderonly subsystem (`renderonly`, `renderonly_scanout`).

**Integration role**
Defines the callable ABI surface between Panfrost winsys and the rest of Gallium/loader/renderonly paths.

**Risks**
- Header copyright line shows `© 208 Alyssa Rosenzweig` (likely typo); legal metadata quality issue.
- API uses raw FDs/pointers; callers must follow ownership and lifetime rules correctly.

**Study notes**
- Minimal API: screen creation + dumb buffer export path.
- Compare with implementation file for exact FD duplication/error behavior.

---

### `sources/graphics/mesa/src/gallium/winsys/panfrost/drm/panfrost_drm_winsys.c`

**Purpose**
Implements Panfrost DRM winsys runtime glue:
1) create/export KMS dumb scanout buffers for Gallium resources,
2) create (or reuse) Panfrost `pipe_screen` instances from DRM FDs.

**Important symbols / behavior**
- `panfrost_create_kms_dumb_buffer_for_resource(...)`
  - Computes width alignment so resulting stride can be 64-byte aligned.
  - Issues `DRM_IOCTL_MODE_CREATE_DUMB`.
  - Rejects non-64-byte-aligned `pitch`.
  - Resolves `renderonly_scanout` via `ro->bo_map` under `ro->bo_map_lock`.
  - Initializes `scanout` fields and atomic `refcnt`.
  - Optionally exports handle to dma-buf FD via `drmPrimeHandleToFD` into `winsys_handle`.
  - On error: clears `scanout` (if allocated) and destroys dumb buffer via `DRM_IOCTL_MODE_DESTROY_DUMB`.
- `panfrost_drm_screen_create(...)` and `panfrost_drm_screen_create_renderonly(...)`
  - Duplicate FD with `os_dupfd_cloexec`.
  - Delegate creation/cache to `u_pipe_screen_lookup_or_create(..., panfrost_create_screen)`.

**Dependencies**
- Kernel DRM UAPI/ioctls (`drm-uapi/drm.h`, `xf86drm.h`).
- Mesa util helpers (`u_format`, `u_math`, `u_screen`, atomic/memory helpers).
- Panfrost public screen factory (`panfrost/pan_public.h`).
- Renderonly infrastructure (`renderonly/renderonly.h`).

**Integration role**
Acts as boundary layer between Gallium resource/screen abstractions and Linux DRM primitives (dumb buffers, PRIME FD export, KMS-side scanout bookkeeping).

**Risks**
- Error handling is careful but relies on correct `ro->bo_map` semantics; missing map entry leads to immediate cleanup/failure.
- Cast `(int *)&out_handle->handle` assumes compatible storage/layout in `winsys_handle`.
- Hard requirement `pitch % 64 == 0` may reject some valid kernel allocations depending on format/hardware behavior.
- Same copyright typo (`© 208 ...`) appears here.

**Study notes**
- The alignment loop is central to scanout compatibility.
- `u_pipe_screen_lookup_or_create` suggests global/per-FD screen caching; investigate caller expectations for FD lifecycle and reuse.

