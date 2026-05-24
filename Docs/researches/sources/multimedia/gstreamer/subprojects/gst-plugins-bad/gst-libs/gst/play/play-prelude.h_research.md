# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/play/play-prelude.h

Source group: `group-024406-be3c5aa7a20f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/play/gstplay.h`

- **Purpose**: Public C API for the `GstPlay` convenience player library (high-level playback control over GStreamer pipelines), including object lifecycle, playback controls, configuration, and custom play-message parsing helpers.
- **Important symbols/config**:
  - Core GObject type/macros: `GST_TYPE_PLAY`, `GstPlay`, `gst_play_new()`, type-check/cast macros.
  - State/message enums + names: `GstPlayState`, `GstPlayMessage`, `gst_play_*_get_name()`.
  - Looping and playback policy: `GstPlayLoop`, `gst_play_config_set_loop()`.
  - Error domain/type: `GST_PLAY_ERROR`, `GstPlayError` (`MISSING_PLUGIN` support with structured details).
  - Playback controls: `play/pause/stop/seek`, `rate`, `uri/subtitle_uri`, AV/subtitle offsets.
  - Track selection APIs: deprecated index-based setters and preferred ID-based setters (`*_track_id`, `set_track_ids`).
  - Config structure helpers: user-agent, position update interval, accurate seek, loop, pipeline dump-on-error.
  - Bus/message API: `gst_play_get_message_bus()`, `gst_play_is_play_message()`, parse helpers for each message type.
- **Dependencies**: Directly pulls `gst/gst.h`, `gst/video/video.h`, and play sub-headers (`gstplay-types`, renderer, media-info, prelude).
- **Integration role**: Main contract consumed by applications and bindings; underlying implementation is in `gstplay.c` and related sources, while this header stabilizes ABI/API and GI introspection surface.
- **Risks**:
  - API evolution markers (`Since`, deprecations) imply version-conditional behavior for downstream users.
  - Message parsing correctness depends on checking message type first; misuse can yield invalid reads.
  - Ownership semantics (returned strings/objects/samples) must be handled correctly by callers to avoid leaks/refcount bugs.
- **Study notes**:
  - Track ID APIs supersede stream-index APIs; migration path is explicit.
  - Missing-plugin details are structured for installer integration (`installer-details`).
  - `GstPlayMessage` acts like a secondary event protocol layered on top of `GstBus`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/play/meson.build`

- **Purpose**: Build/install definition for `libgstplay-<api_version>` and its pkg-config/dependency/introspection outputs.
- **Important symbols/config**:
  - Source/header sets: `gstplay_sources`, `gstplay_headers`.
  - Library target: `gstplay = library('gstplay-' + api_version, ...)`.
  - Compile defs: `-DBUILDING_GST_PLAY`, `-DG_LOG_DOMAIN="GStreamer-Play"`.
  - Dependencies: `gstbase_dep`, `gstvideo_dep`, `gstaudio_dep`, `gsttag_dep`, `gstpbutils_dep`.
  - Pkg-config package: `gstreamer-play-1.0`.
  - GIR generation gated by `build_gir`; runtime target skipped for `static_build`.
  - Overrides: `meson.override_dependency(pkg_name, gstplay_dep)`.
- **Dependencies**: Meson core + GStreamer dependency objects from parent build; `gnome.generate_gir` when introspection is enabled.
- **Integration role**: Connects this sublibrary into the larger `gst_libraries` aggregation, install headers path, and documentation source indexing (`libs_sources`).
- **Risks**:
  - GIR only generated in non-static mode; bindings availability may differ by build mode.
  - API macro export behavior depends on `BUILDING_GST_PLAY` define being consistent with headers.
  - Pkg-config links only `gst_dep`/`gstvideo_dep` explicitly in `pkgconfig.generate`; transitive assumptions should be verified for consumers.
- **Study notes**:
  - `--c-include=gst/play/play.h` indicates umbrella-header-first consumption pattern.
  - `GST_USE_UNSTABLE_API` in GIR args signals potential instability concerns for introspected users.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/play/play-prelude.h`

- **Purpose**: Export/import and deprecation macro prelude for the play library.
- **Important symbols/config**:
  - `GST_PLAY_API` switches between `GST_API_EXPORT` and `GST_API_IMPORT` via `BUILDING_GST_PLAY`.
  - Deprecation wrappers: `GST_PLAY_DEPRECATED`, `GST_PLAY_DEPRECATED_FOR(f)` with `GST_DISABLE_DEPRECATED` handling.
- **Dependencies**: `gst/gst.h` for base visibility/deprecation macros.
- **Integration role**: Included by public headers so every exported symbol shares consistent ABI visibility/deprecation annotations.
- **Risks**:
  - Misconfigured `BUILDING_GST_PLAY` can break symbol visibility.
  - `GST_DISABLE_DEPRECATED` path changes annotation behavior and can affect compile-time diagnostics.
- **Study notes**:
  - This file is purely macro policy; no runtime logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/play/play.h`

- **Purpose**: Umbrella include header for the GstPlay API family.
- **Important symbols/config**:
  - Re-exports `play-prelude.h`, `gstplay.h`, media-info, video-overlay renderer, visualization, and signal-adapter headers.
- **Dependencies**: Entire play public API set under `gst/play/*`.
- **Integration role**: Canonical single include for consumers and introspection (`meson.build` GIR uses `--c-include=gst/play/play.h`).
- **Risks**:
  - Umbrella growth can increase compile-time coupling.
  - Consumer code may implicitly rely on transitive includes, making future header refactors harder.
- **Study notes**:
  - This is the public entry point; direct use of sub-headers is optional but less stable from a convenience standpoint.

