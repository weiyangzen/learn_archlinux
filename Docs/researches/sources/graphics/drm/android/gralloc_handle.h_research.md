# Research: sources/graphics/drm/android/gralloc_handle.h

Source group: `group-020514-7d0fa16c6012`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/graphics/drm/android/gralloc_handle.h`

### Purpose
Defines the Android gralloc native handle payload (`gralloc_handle_t`) used by DRM/GBM gralloc paths, plus helper macros/functions to create and cast handles.

### Important symbols and configuration
- `gralloc_gbm_handle_t` / `gralloc_drm_handle_t` aliases: compatibility typedef-style macros to `gralloc_handle_t`.
- `struct gralloc_handle_t`:
  - `native_handle_t base` header.
  - `int prime_fd` dma-buf fd, intentionally first payload field after `native_handle_t`.
  - Metadata: `magic`, `version`, `width`, `height`, `format`, `usage`, `stride`, `data_owner`, `modifier`.
  - `union { void *data; uint64_t reserved; }` aligned to 8 bytes for pointer/reserved storage.
- Constants:
  - `GRALLOC_HANDLE_VERSION 4`
  - `GRALLOC_HANDLE_MAGIC 0x60585350`
  - `GRALLOC_HANDLE_NUM_FDS 1`
  - `GRALLOC_HANDLE_NUM_INTS` computed from struct size minus `native_handle_t`, minus FD slots.
- Helpers:
  - `gralloc_handle(buffer_handle_t)` unchecked cast.
  - `gralloc_handle_create(...)` allocates via `native_handle_create`, initializes key fields, sets `prime_fd = -1`.

### Dependencies
- `<cutils/native_handle.h>` for `native_handle_t`, `buffer_handle_t`, `native_handle_create`.
- `<stdint.h>` for fixed-width integer types.

### Integration role
Acts as ABI contract between allocator/consumer components exchanging Android native handles with one dma-buf fd plus integer payload fields. The explicit fd-first layout and `NUM_FDS/NUM_INTS` sizing tie directly to Android native handle packing rules.

### Risks
- ABI/layout fragility: field order, padding, or alignment changes can break `native_handle_create` sizing assumptions.
- `gralloc_handle()` does no validation; misuse with non-matching handle types is possible.
- Some fields (`stride`, `data_owner`, `modifier`, `data/reserved`) are not set in `gralloc_handle_create`; correctness depends on later initialization.
- Mixed signed/unsigned API (`int32_t` args stored in `uint32_t` fields) can mask invalid negative inputs.

### Study notes
- Verify where `magic`/`version` are validated before use.
- Trace where `stride`, `modifier`, and `data_owner` are populated and consumed.
- Confirm lifecycle ownership for `prime_fd` and handle destruction/duplication paths.

