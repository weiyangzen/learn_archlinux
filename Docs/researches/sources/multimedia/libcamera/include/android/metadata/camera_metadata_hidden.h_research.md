# Research: sources/multimedia/libcamera/include/android/metadata/camera_metadata_hidden.h

Source group: `group-025354-837585f51dff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/include/android/metadata/camera_metadata_hidden.h`

### Purpose
Private C API header for Android camera metadata internals, focused on **vendor tag plumbing**. It exposes framework-only hooks to register vendor tag providers/caches and to resolve tag metadata (type/name/section) with vendor-ID awareness.

### Important Symbols / Configuration
- Error sentinel macros for vendor-tag ops results:
  - `VENDOR_SECTION_NAME_ERR` = `NULL`
  - `VENDOR_TAG_NAME_ERR` = `NULL`
  - `VENDOR_TAG_COUNT_ERR` = `(-1)`
  - `VENDOR_TAG_TYPE_ERR` = `(-1)`
- Global vendor-tag configuration entry points:
  - `set_camera_metadata_vendor_ops(const vendor_tag_ops_t *query_ops)`
  - `set_camera_metadata_vendor_cache_ops(const struct vendor_tag_cache_ops *query_cache_ops)`
- Per-buffer vendor identity:
  - `set_camera_metadata_vendor_id(camera_metadata_t *meta, metadata_vendor_id_t id)`
  - `get_camera_metadata_vendor_id(const camera_metadata_t *meta)`
- Vendor-ID-aware lookup helpers:
  - `get_local_camera_metadata_tag_type_vendor_id(uint32_t tag, metadata_vendor_id_t id)`
  - `get_local_camera_metadata_tag_name_vendor_id(uint32_t tag, metadata_vendor_id_t id)`
  - `get_local_camera_metadata_section_name_vendor_id(uint32_t tag, metadata_vendor_id_t id)`
- ABI/export annotations:
  - `ANDROID_API`
  - `extern "C"` guards for C++ consumers.

### Dependencies
- Direct include: `<system/camera_vendor_tags.h>`
- Uses types likely defined elsewhere in camera metadata stack:
  - `camera_metadata_t`
  - `metadata_vendor_id_t`
  - `vendor_tag_ops_t`
  - `vendor_tag_cache_ops`

### Integration Role
Acts as a **bridge between generic camera metadata parsing and OEM/vendor tag extensions**. Framework code can install global vendor tag resolvers, then query tag schema details consistently (including vendor namespace disambiguation via vendor ID).

### Risks / Observations
- Duplicate declaration of `get_local_camera_metadata_tag_type_vendor_id(...)` appears twice; harmless in C headers but indicates maintenance drift and can confuse reviewers/tools.
- Global setter APIs imply process-wide mutable state; ordering/thread-safety concerns are likely important at call sites.
- Header explicitly marks APIs as private/framework-only; misuse by external components risks ABI fragility.

### Study Notes
- Track where `set_camera_metadata_vendor_ops` and cache ops are invoked during camera service/framework init to understand lifecycle.
- Compare behavior between direct ops vs cache ops paths (fallback precedence, cache invalidation assumptions).
- Verify how `metadata_vendor_id_t` is populated per buffer and propagated across pipeline boundaries.
- Confirm implementation-side synchronization around global ops registration and lookup paths.

