# Research: sources/multimedia/libcamera/src/android/metadata/camera_metadata_tag_info.c

Source group: `group-025378-c3c39707d4ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/android/metadata/camera_metadata.c`

- **Purpose**: Core implementation of Android-style `camera_metadata_t` container management: allocation/placement, structural validation, CRUD for entries, sorting/search, cloning/appending, vendor-tag lookup plumbing, and human-readable dump formatting.
- **Important symbols/configuration**:
  - Memory/layout contracts: `camera_metadata`, `camera_metadata_buffer_entry_t`, `camera_metadata_data_t`.
  - Alignment macros: `ALIGN_TO`, `ENTRY_ALIGNMENT` (4), `DATA_ALIGNMENT` (8), `METADATA_PACKET_ALIGNMENT`.
  - Version/flags: `CURRENT_METADATA_VERSION`, `FLAG_SORTED`.
  - Type tables: `camera_metadata_type_size[]`, `camera_metadata_type_names[]`.
  - Validation path: `validate_camera_metadata_structure`, `validate_and_calculate_camera_metadata_entry_data_size`.
  - Vendor integration state: global `vendor_tag_ops`, `vendor_cache_ops`, plus `set_camera_metadata_vendor_*`.
- **Dependencies**:
  - Public/private camera metadata headers (`<system/camera_metadata.h>`, `<camera_metadata_hidden.h>`).
  - Generated tag data via direct include of `camera_metadata_tag_info.c`.
  - C runtime (`malloc/free/memcpy/memmove/qsort/bsearch/dprintf`).
- **Integration role**:
  - This is the low-level ABI-sensitive metadata engine used by higher Android camera compatibility layers in libcamera’s Android path.
  - Exposes the procedural API surface expected by camera HAL-style consumers (find/update/add/delete/dump/tag-name resolution).
- **Risks / sharp edges**:
  - **Validation arithmetic mismatch risk**: `entries_end = entries_start + entry_capacity` appears to treat capacity as bytes, while layout code treats it as number of entries; this weakens overlap checks.
  - **Thread safety**: global vendor-op pointers are mutable with no locking.
  - **Integer-overflow hardening is uneven**: robust checks exist in validation helper, but some write paths rely on unchecked `data_count * type_size`.
  - **Trusted-vs-untrusted split**: many functions assume pre-validated metadata; malformed buffers should go through `allocate_copy_camera_metadata_checked`.
- **Study notes**:
  - Start with `place_camera_metadata` + `calculate_camera_metadata_size` to understand packing.
  - Then trace `add/update/delete` to see how offsets and `data_count` shift.
  - Use `validate_camera_metadata_structure` as the invariant reference.
  - Vendor tag name/type resolution precedence is: cache ops + valid vendor id → vendor ops → built-in tag tables.

## FILE: `sources/multimedia/libcamera/src/android/metadata/camera_metadata_tag_info.c`

- **Purpose**: Generated tag registry and enum-string conversion logic logically embedded into `camera_metadata.c` (not standalone API source).
- **Important symbols/configuration**:
  - Section metadata: `camera_metadata_section_names[]`, `camera_metadata_section_bounds[][]`.
  - Per-section tag descriptors: many `static tag_info_t android_*[]`.
  - Master section map: `tag_info[]`.
  - Enum pretty-printer: `camera_metadata_enum_snprint(tag, value, ...)`.
  - Compile-time string buffer contract for enum names: `CAMERA_METADATA_ENUM_STRING_MAX_SIZE`.
- **Dependencies**:
  - Relies on tag/type constants from camera metadata tag headers (e.g., `ANDROID_*`, `TYPE_*`).
  - Uses `tag_info_t` type declared in `camera_metadata.c` before inclusion.
- **Integration role**:
  - Supplies canonical built-in tag names and types for lookups in `get_local_camera_metadata_tag_*`.
  - Powers debug/dump readability by converting enum values to symbolic names.
- **Risks / sharp edges**:
  - Auto-generated file: manual edits are brittle and likely to be overwritten.
  - Large switch-based enum mapping can drift if tag definitions evolve without regeneration.
  - `CAMERA_METADATA_ENUM_STRING_MAX_SIZE` is a hidden coupling with stack buffer allocation in `camera_metadata.c`.
- **Study notes**:
  - Treat this as generated data + lookup logic; the source of truth is the generator/template (`camera_metadata_tag_info.mako`).
  - When tags change, verify all three stay in sync: section bounds, `tag_info[]` type/name entries, and enum-to-string switch coverage.

