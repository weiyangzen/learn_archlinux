# Research: sources/graphics/wlroots/include/render/allocator/drm_dumb.h

Source group: `group-022287-9a9ab46c9ea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/render/allocator/drm_dumb.h`

**Purpose**
- Declares a DRM dumb-buffer-backed `wlr_allocator` implementation for simple GPU memory allocation via a DRM FD.

**Important symbols/config**
- `struct wlr_drm_dumb_buffer`
- Embeds `struct wlr_buffer base` (polymorphic wlroots buffer interface).
- Tracks allocator membership via `wl_list link`.
- Lifetime-sensitive state:
  - `drm_fd` (`-1` signals allocator destroyed)
  - `wlr_dmabuf_attributes dmabuf` export metadata
- DRM object metadata: `format`, `handle`, `stride`, `width`, `height`, `size`, mapped `data`.
- `struct wlr_drm_dumb_allocator`
- Base allocator plus `buffers` list and `drm_fd`.
- `wlr_drm_dumb_allocator_create(int fd)`
- **Does not take FD ownership**.

**Dependencies**
- wlroots allocator/buffer abstractions (`wlr/render/allocator.h`, `wlr/types/wlr_buffer.h`)
- DMABUF metadata (`wlr/render/dmabuf.h`)
- Wayland list (`wl_list` via included headers).

**Integration role**
- Backend allocator option for render paths that can work with dumb buffers (often fallback/simple scanout/render interop path).
- Bridges wlroots buffer lifecycle to DRM dumb allocations and DMABUF exposure.

**Risks**
- FD ownership mismatch: caller must keep `fd` valid for allocator lifetime.
- Buffer lifetime after allocator teardown (`drm_fd = -1`) requires careful guard logic in implementation.
- Dumb buffers can be feature/perf-limited versus GBM paths.

**Study notes**
- Confirm how implementation handles map/unmap and handle destruction ordering.
- Check if all `format`/modifier expectations are linear-only for dumb buffers.

---

## `sources/graphics/wlroots/include/render/allocator/gbm.h`

**Purpose**
- Declares GBM-backed allocator and buffer types for DRM/DMABUF-capable GPU allocations.

**Important symbols/config**
- `struct wlr_gbm_buffer`
- `wlr_buffer base`, list `link`
- `gbm_bo *gbm_bo` (`NULL` if `gbm_device` destroyed)
- Exported `wlr_dmabuf_attributes dmabuf`.
- `struct wlr_gbm_allocator`
- `fd`, `gbm_device *`, tracked `buffers` list.
- `wlr_gbm_allocator_create(int drm_fd)`
- **Takes ownership of FD**.

**Dependencies**
- `gbm.h` (Mesa GBM API)
- wlroots allocator/buffer/DMABUF headers.

**Integration role**
- Primary allocator path on many DRM compositors for GPU-native buffers that are easier to import/export via DMABUF.
- Supports cross-component buffer sharing with renderer/KMS.

**Risks**
- Ownership semantics differ from dumb allocator; easy source of double-close/leak if misunderstood.
- `gbm_bo == NULL` sentinel implies use-after-destroy hazards if call sites don’t check.
- External dependency/version behavior (GBM driver quirks) affects allocation compatibility.

**Study notes**
- Compare create/destroy flow with `drm_dumb` to track FD/device shutdown differences.
- Inspect how DMABUF attributes (planes/modifiers) are populated.

---

## `sources/graphics/wlroots/include/render/allocator/shm.h`

**Purpose**
- Declares shared-memory allocator for CPU-accessible buffers.

**Important symbols/config**
- `struct wlr_shm_buffer`
- `wlr_buffer base`
- `wlr_shm_attributes shm` metadata
- `data` pointer and `size`.
- `struct wlr_shm_allocator`
- Minimal wrapper around `wlr_allocator base`.
- `wlr_shm_allocator_create(void)` constructor.

**Dependencies**
- wlroots allocator/buffer headers; shared-memory attribute type expected from included transitive headers.

**Integration role**
- Non-DRM fallback path; useful for software rendering, CPU staging, or environments without GBM/DRM allocation needs.

**Risks**
- CPU memory bandwidth/copy cost vs GPU-native buffers.
- Correct sizing/stride assumptions must match `wlr_shm_attributes` use in implementation.
- Potential security/stability issues if backing memory mapping/lifetime is mishandled.

**Study notes**
- Identify where SHM buffers are accepted/rejected in renderer backends.
- Verify whether allocator supports all compositor-required pixel formats.

---

## `sources/graphics/wlroots/include/render/allocator/udmabuf.h`

**Purpose**
- Declares allocator that likely bridges SHM memory to DMABUF using `udmabuf` kernel interface.

**Important symbols/config**
- `struct wlr_udmabuf_buffer`
- `wlr_buffer base`
- `size`
- Both `wlr_shm_attributes shm` and `wlr_dmabuf_attributes dmabuf` (dual representation).
- `struct wlr_udmabuf_allocator`
- Base allocator plus `fd` (likely udmabuf device FD).
- `wlr_udmabuf_allocator_create(void)`.

**Dependencies**
- wlroots buffer/allocator types; DMABUF and SHM attribute types via transitive includes.

**Integration role**
- Hybrid path: CPU-allocated/shared memory that can be exported as DMABUF for GPU/scanout interop.
- Can reduce copies compared with pure SHM-only workflows if importers accept DMABUF.

**Risks**
- Kernel/device availability and permissions for udmabuf path.
- Consistency risk between SHM and DMABUF metadata if not synchronized correctly.
- ABI/feature variability across kernels may affect portability.

**Study notes**
- Inspect implementation for fallback behavior when udmabuf creation fails.
- Verify ownership/lifetime rules for `fd` and exported DMABUF FDs.

