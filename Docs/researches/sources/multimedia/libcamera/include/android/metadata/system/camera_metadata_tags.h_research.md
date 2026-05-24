# Research: sources/multimedia/libcamera/include/android/metadata/system/camera_metadata_tags.h

Source group: `group-025355-e649d3b1b6cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/include/android/metadata/system/camera_metadata.h`

- **Purpose**: Public C API for Android camera metadata packet lifecycle, mutation, lookup, validation, and debug printing. Defines the core binary container contract used across camera HAL/framework boundaries.
- **Important symbols/configuration**:
  - Type system: `TYPE_BYTE/INT32/FLOAT/INT64/DOUBLE/RATIONAL`, `camera_metadata_rational_t`, `camera_metadata_type_size[]`, `camera_metadata_type_names[]`.
  - Entry views: mutable `camera_metadata_entry_t` and read-only `camera_metadata_ro_entry_t` (same layout, different pointer constness).
  - Opaque container: `camera_metadata_t`.
  - Capacity/size APIs: `calculate_camera_metadata_size`, `get_camera_metadata_size`, `get_camera_metadata_compact_size`, entry/data count/capacity getters.
  - Mutation APIs: `add_camera_metadata_entry`, `update_camera_metadata_entry`, `delete_camera_metadata_entry`, `append_camera_metadata`, `sort_camera_metadata`.
  - Lookup APIs: by index/tag (`get_*_entry`, `find_*_entry`), tag info/name/type getters (global + local variants).
  - Validation path: `validate_camera_metadata_structure` with `CAMERA_METADATA_VALIDATION_ERROR` and `..._SHIFTED`.
  - Vendor extension hooks: deprecated `vendor_tag_query_ops` + `set_camera_metadata_vendor_tag_ops`.
- **Dependencies**:
  - Includes `camera_metadata_tags.h` for tag/section enums.
  - Uses `ANDROID_API` export macro from `cutils/compiler.h`.
  - Relies on implementation-side knowledge of internal structs/layout (opaque here).
- **Integration role**:
  - Defines ABI surface for constructing and transporting metadata blobs between producers/consumers.
  - Supports in-place buffer placement/copy/clone patterns needed for IPC/shared-memory style flows.
  - Serves as the bridge between standard tags and vendor tags (legacy hook + local lookup helpers).
- **Risks**:
  - Pointer invalidation after `delete`/`update` operations; stale `entry.data` use can cause corruption.
  - Capacity is fixed; add/append/update can fail at runtime if reserved space is insufficient.
  - Sorted vs unsorted state affects search behavior/perf; callers may assume determinism incorrectly.
  - Vendor-tag path split (deprecated vs newer API) can cause compatibility drift if mixed.
  - Structural validity is caller responsibility when deserializing untrusted blobs.
- **Study notes**:
  - Trace implementations for complexity/packing rules (`camera_metadata.c` or equivalent).
  - Verify how `*_local_*` lookup resolves vendor IDs and cache behavior.
  - Confirm exact error codes for mutation/search APIs (header says non-zero generally, but specifics matter for callers).

## `sources/multimedia/libcamera/include/android/metadata/system/camera_metadata_tags.h`

- **Purpose**: Generated canonical registry of Android camera metadata taxonomy: sections, tag numeric layout, and enum value sets for enum-typed tags.
- **Important symbols/configuration**:
  - Section model: `camera_metadata_section_t`, `ANDROID_SECTION_COUNT`, `VENDOR_SECTION = 0x8000`.
  - Numeric partitioning: `*_START = section << 16`, `VENDOR_SECTION_START`.
  - Master tag enum: `camera_metadata_tag_t` with per-tag comments for data type, visibility (`public/system/hidden/ndk_public/java_public`), and HIDL version.
  - Large set of enum typedefs (`camera_metadata_enum_android_*`) defining legal values for enum tags.
  - Stability rule in comments: new tags must be inserted before each section `_END` to preserve existing numeric values.
- **Dependencies**:
  - Intended to be included via `camera_metadata.h` only.
  - Generation source noted as `camera_metadata_tags.mako`; type/name mapping must also be updated in `camera_metadata_tag_info.c` (per comment).
- **Integration role**:
  - Single source of truth for tag IDs used by HAL/framework/app layers.
  - Enables generic metadata API to validate tag types and render enum names/values consistently.
  - Encodes API/ABI evolution markers (HIDL v3.2/v3.3 annotations) for compatibility tracking.
- **Risks**:
  - Reordering/inserting in wrong place breaks ABI and existing serialized tag IDs.
  - Tag comment type must stay aligned with runtime type tables; mismatch yields invalid parse/serialization behavior.
  - Generated-file edits by hand are fragile and likely overwritten.
  - Visibility-level confusion (`hidden` vs `public` vs `ndk_public`) can cause accidental API exposure assumptions.
- **Study notes**:
  - Cross-check generated tags against `camera_metadata_tag_info.c` and enum string printers.
  - For migration work, map HIDL-versioned tags to current transport/interface expectations.
  - Track vendor boundary assumptions: framework expects vendor tags at/above `0x80000000`.

## `sources/multimedia/libcamera/include/android/metadata/system/camera_vendor_tags.h`

- **Purpose**: Defines the modern vendor-tag query interfaces used to enumerate vendor metadata tags and resolve section/name/type metadata safely.
- **Important symbols/configuration**:
  - Constants: `CAMERA_METADATA_VENDOR_TAG_BOUNDARY = 0x80000000u`, `CAMERA_METADATA_INVALID_VENDOR_ID = UINT64_MAX`.
  - Vendor ID type: `metadata_vendor_id_t` (`uint64_t`).
  - Interfaces:
    - `vendor_tag_ops_t`: instance-based callbacks (`get_tag_count`, `get_all_tags`, `get_section_name`, `get_tag_name`, `get_tag_type`).
    - `vendor_tag_cache_ops`: vendor-id keyed callback set for cached multi-vendor lookup.
  - Forward-compat padding: `reserved[8]` must be `NULL`.
- **Dependencies**:
  - Depends on metadata type definitions from `camera_metadata.h` semantics (`get_tag_type` must return camera metadata type constants).
  - Intended to replace deprecated vendor hook in `camera_metadata.h`.
- **Integration role**:
  - Lets framework validate and expose vendor-defined tags without hardcoding vendor schema.
  - Supports multi-vendor contexts through vendor ID–aware cache ops.
  - Critical for making vendor metadata visible and type-safe in upper layers.
- **Risks**:
  - Callback contract violations (wrong count, unstable strings, invalid type codes) can break validation or crash consumers.
  - Lifetime requirements for returned strings are strict; transient buffers are unsafe.
  - Incorrect `reserved[]` initialization can break forward compatibility.
  - Boundary misuse (tags below vendor boundary treated as vendor or vice versa) causes lookup/type errors.
- **Study notes**:
  - Compare consumers to confirm whether they use `vendor_tag_ops_t`, `vendor_tag_cache_ops`, or legacy `vendor_tag_query_ops`.
  - Inspect registration/bootstrap path for vendor ops and vendor ID mapping rules.
  - Validate error-handling behavior when callbacks return `-1`/`NULL` for unknown tags.

