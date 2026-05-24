# Research: sources/multimedia/gstreamer/girs/GstTranscoder-1.0.gir

Source group: `group-023721-bbc21da935ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/girs/GstTag-1.0.gir`

**Purpose**
- GIR for `gstreamer-tag-1.0` (`libgsttag-1.0.so.0`): introspection surface for GStreamer metadata/tagging APIs.
- Defines standardized tag keys, format conversion helpers (ID3/Vorbis/EXIF/XMP), and base classes/interfaces for tag demux/mux behavior.

**Important symbols / configuration**
- Core abstract types:
  - `GstTag.TagDemux` + `TagDemuxClass` with required vfuncs: `identify_tag`, `parse_tag`; optional `merge_tags`.
  - `GstTag.TagMux` + `TagMuxClass` with `render_start_tag` / `render_end_tag`.
  - `GstTag.TagXmpWriter` interface for schema selection and XMP serialization.
- Result and typing enums:
  - `TagDemuxResult` (`BROKEN_TAG`, `AGAIN`, `OK`)
  - `TagImageType` (cover/artist/etc image semantics)
  - `TagLicenseFlags` (capability/obligation/prohibition bitmask for license URIs)
- Conversion/parsing API clusters:
  - ID3: `tag_from_id3_tag`, `tag_to_id3_tag`, `tag_list_from_id3v2_tag`, `tag_get_id3v2_tag_size`, genre helpers.
  - Vorbis: `tag_from_vorbis_tag`, `tag_to_vorbis_tag`, `tag_list_from_vorbiscomment(_buffer)`, `tag_list_to_vorbiscomment_buffer`.
  - EXIF/XMP: `tag_list_from_exif_buffer`, `tag_list_to_exif_buffer`, `tag_list_from_xmp_buffer`, `tag_list_to_xmp_buffer`.
  - Language/license helpers: ISO-639 conversion/validation and Creative Commons-style license metadata lookup.
- Large constant surface of tag keys (`TAG_*`), including camera/capture metadata, MusicBrainz IDs, image PPI, AcoustID, etc.

**Dependencies**
- Includes `Gst-1.0`, `GstBase-1.0`; relies on `Gst.Buffer`, `Gst.TagList`, `Gst.Sample`, `Gst.Element`, GLib string/list types.

**Integration role**
- Acts as the canonical metadata normalization layer between container-specific tags and GStreamer-native tag lists.
- Enables plugin authors to implement tag stripping/injection without rewriting parsing/mapping logic.
- Exposes stable introspection APIs to non-C bindings via GIR.

**Risks / gotchas**
- Many methods transfer ownership (`full`) and require explicit free/unref discipline.
- Some APIs are intentionally non-introspectable macros; language bindings may not expose macro helpers.
- XMP parser is documented as lightweight/non-strict; malformed metadata tolerance can reduce strict validation guarantees.
- Tag precedence (start vs end) can vary if subclasses override `merge_tags`; can affect user-visible metadata.

**Study notes**
- Treat this GIR as API contract; implementation details are in referenced `gst-libs/gst/tag/*.c`.
- For subclassing work, first trace `TagDemux` and `TagMux` vfunc lifecycle.
- For app-layer metadata interoperability, map around the conversion APIs instead of raw tag constants alone.

---

## `sources/multimedia/gstreamer/girs/GstTranscoder-1.0.gir`

**Purpose**
- GIR for `gstreamer-transcoder-1.0` (`libgsttranscoder-1.0.so.0`): high-level transcode controller API around an internal `uritranscodebin` pipeline.

**Important symbols / configuration**
- Main object: `GstTranscoder.Transcoder`
  - Constructors: `new(source_uri, dest_uri, encoding_profile_serialized)` and `new_full(..., GstEncodingProfile*)`.
  - Execution: `run()` (sync, throws), `run_async()`.
  - Runtime controls: `set_cpu_usage()`, `set_position_update_interval()`, `set_avoid_reencoding()`.
  - State/progress access: `get_position`, `get_duration`, `get_pipeline`, URI getters.
- Messaging model (v1.20+):
  - API bus via `get_message_bus()` posting `GST_MESSAGE_APPLICATION` with `transcoder-message` discriminator.
  - Enum `TranscoderMessage`: `POSITION_UPDATED`, `DURATION_CHANGED`, `STATE_CHANGED`, `DONE`, `ERROR`, `WARNING`.
  - Parsing helpers: `parse_position/duration/state/error/warning`; validator `is_transcoder_message`.
- Signal adapter:
  - `TranscoderSignalAdapter` converts bus messages into typed signals (`done`, `position-updated`, `error`, etc.) on chosen `GMainContext`.
  - Async or sync adapter acquisition (`get_signal_adapter`, `get_sync_signal_adapter`).
- Error/state enums:
  - `TranscoderError` (domain quark + name lookup)
  - `TranscoderState` (`STOPPED`, `PAUSED`, `PLAYING`).

**Dependencies**
- Includes `GObject-2.0`, `Gst-1.0`, `GstPbutils-1.0`; key dependency on `GstEncodingProfile` serialization/deserialization.

**Integration role**
- Provides application-facing transcoding orchestration without direct manual pipeline graph management.
- Bridges event-driven UI loops and pipeline thread events via bus + adapter abstractions.
- Serves as a stable binding surface for language runtimes using GI.

**Risks / gotchas**
- Bus consumption is mandatory in async/event-driven mode; docs warn unconsumed messages accumulate memory unless bus is flushed.
- Mixed sync/async usage can cause lifecycle confusion (thread/context ownership, duplicated callbacks).
- `avoid-reencoding` may alter expected quality/speed/output behavior if assumptions require full re-encode.
- Property defaults for `position`/`duration` use sentinel max `guint64`; callers must treat as “unknown” before pipeline readiness.

**Study notes**
- Start with end-to-end flow: `new_full` → adapter attachment → `run_async` → message parse/signal handling.
- Prefer typed parse helpers over manually inspecting message structures.
- Validate ownership semantics for returned strings, adapters, and pipeline objects in bindings.

---

## `sources/multimedia/gstreamer/girs/GstVa-1.0.gir`

**Purpose**
- GIR for `gstreamer-va-1.0` (`libgstva-1.0.so.0`): VA-API infrastructure for hardware video surfaces, memory allocators, buffer pools, and display/context propagation.

**Important symbols / configuration**
- Display abstraction:
  - `VaDisplay` base (`get_va_dpy`, `get_implementation`, `check_version`, `initialize`) + subclass hook `create_va_display`.
  - Concrete displays: `VaDisplayDrm.new_from_path()` and `VaDisplayWrapped.new(handle)`.
  - Context type constants: `GST_CAPS_FEATURE_MEMORY_VA`, `GST_VA_DISPLAY_HANDLE_CONTEXT_TYPE_STR`.
- Memory allocators (v1.22+):
  - `VaAllocator` for VASurface-backed memory.
  - `VaDmabufAllocator` for DMABUF-export/import + VASurface linkage.
  - Format/config APIs: `set_format`, `get_format`, `prepare_buffer`, `setup_buffer`, `flush`.
  - Constants: `ALLOCATOR_VASURFACE`, `MAP_VA`.
- Pooling:
  - `VaPool` (`new`, `new_with_config`, `requires_video_meta`, `get_buffer_size`).
  - Pool config helpers: `buffer_pool_config_set_va_alignment`, `buffer_pool_config_set_va_allocation_params`.
- Utility/context helpers:
  - `context_get_va_display`, `context_set_va_display`, `va_handle_set_context`, `va_handle_context_query`,
    `va_ensure_element_data`, `va_element_propagate_display_context`, `va_context_query`.
- Enums:
  - `VaFeature` (`DISABLED/ENABLED/AUTO`)
  - `VaImplementation` (`MESA_GALLIUM`, `INTEL_I965`, `INTEL_IHD`, `OTHER`, `INVALID`).

**Dependencies**
- Includes `Gst-1.0`, `GstBase-1.0`, `GstVideo-1.0`.
- Interacts with VA-API handles (`VADisplay`, `VASurfaceID`) and DRM/DMABUF metadata (`GstVideoInfoDmaDrm`).

**Integration role**
- Core shared substrate for VA-accelerated GStreamer elements (decoders/encoders/postproc) to exchange zero-copy GPU-backed frames.
- Standardizes how pipelines share/display VA contexts across elements and across application boundaries via `GstContext`.
- Enables both pure VA surface paths and interop paths with DMA-BUF consumers/producers.

**Risks / gotchas**
- Lifetime constraints are strict for wrapped foreign `VADisplay` (provider must keep handle alive; no premature `vaTerminate`).
- Configuration mutability is constrained once allocator memory is already allocated (only compatible updates allowed).
- Non-introspectable functions/macros around raw `VASurfaceID` access reduce portability in higher-level bindings.
- Zero-copy paths depend on driver implementation/modifier compatibility; fallbacks and negotiation failures are likely integration pain points.

**Study notes**
- Trace one pipeline negotiation path: display acquisition (`va_ensure_element_data`) → allocator format setup → pool configuration → buffer flow.
- Pay attention to version gates (`1.20`, `1.22`, `1.24`) when targeting distro packages.
- For DMABUF interop debugging, focus on `set_format/get_format`, modifier query (`va_dmabuf_get_modifier_for_format`), and context propagation helpers.

