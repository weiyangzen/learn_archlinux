# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-g-main-context-signal-dispatcher.h

Source group: `group-024407-d269eb5d1996`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-g-main-context-signal-dispatcher.c`
- **Purpose:** Concrete `GstPlayerSignalDispatcher` that marshals signal emission onto a chosen `GMainContext`.
- **Key symbols/config:** `GstPlayerGMainContextSignalDispatcher`, construct-only property `"application-context"` (`G_TYPE_MAIN_CONTEXT`), `dispatch` vfunc implementation via `g_main_context_invoke_full()`.
- **Dependencies:** GLib main loop (`GMainContext`, `GSource` helpers), `gstplayer-signal-dispatcher` interface.
- **Integration role:** Used by `gst_player_new()` consumers to force player signal callbacks onto app/UI main context.
- **Risks:** If context thread isn’t iterated, dispatched callbacks won’t run; async dispatch ordering depends on GLib scheduling.
- **Study notes:** Follow data lifecycle in `GMainContextSignalDispatcherData` (`emitter` + optional `destroy`) for callback ownership semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-g-main-context-signal-dispatcher.h`
- **Purpose:** Public API/type macros for the GLib-main-context dispatcher.
- **Key symbols/config:** `GST_TYPE_PLAYER_G_MAIN_CONTEXT_SIGNAL_DISPATCHER`, constructor `gst_player_g_main_context_signal_dispatcher_new(GMainContext*)`.
- **Dependencies:** `gstplayer-types.h`, `gstplayer-signal-dispatcher.h`.
- **Integration role:** Header applications include when they want context-bound signal delivery.
- **Risks:** Mostly macro-heavy legacy GObject style; misuse of cast/check macros can hide type issues.
- **Study notes:** API is minimal: one type and one constructor.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-media-info-private.h`
- **Purpose:** Internal struct layout and internal constructors/wrappers/copy helpers for media/stream info wrappers.
- **Key symbols/config:** Internal structs for `GstPlayerStreamInfo`, `Audio/Video/SubtitleInfo`, `GstPlayerMediaInfo`; `G_GNUC_INTERNAL` helper declarations.
- **Dependencies:** Public `gstplayer-media-info.h`, new backend types from `<gst/play/gstplay-media-info.h>`.
- **Integration role:** Bridge layer between legacy `GstPlayer*Info` objects and `GstPlay*Info`.
- **Risks:** Dual `info` pointers (base + subclass) require careful ref/unref symmetry.
- **Study notes:** Important to understand inheritance layout before debugging refcount issues.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-media-info.c`
- **Purpose:** Implements wrapper objects exposing stream/media metadata through legacy `GstPlayer*Info` API.
- **Key symbols/config:** GObject types for stream/video/audio/subtitle/media; wrapper constructors (`*_wrapped`), copy helpers, getters forwarding to `gst_play_*`.
- **Dependencies:** GLib/GObject lists and refs; gst-play media-info API.
- **Integration role:** `gstplayer.c` uses this layer when emitting media-info signals and getters (`gst_player_get_media_info`, track getters).
- **Risks:** Copy/wrap path complexity is high; base-stream getters depend on base `info` pointer being correctly populated across all object construction paths.
- **Study notes:** Track ownership separately for stream master list (`g_list_free_full(..., g_object_unref)`) vs typed sublists (non-owning list nodes).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-media-info.h`
- **Purpose:** Public media metadata API for stream/media descriptors and getters.
- **Key symbols/config:** Types `GstPlayerStreamInfo`, `GstPlayerAudioInfo`, `GstPlayerVideoInfo`, `GstPlayerSubtitleInfo`, `GstPlayerMediaInfo`; many accessor APIs; deprecated aliases.
- **Dependencies:** Core GStreamer types (`GstTagList`, `GstCaps`, `GstSample`), player prelude export macros.
- **Integration role:** External-facing metadata interface for applications using `GstPlayer`.
- **Risks:** Notable macro typo risk: video class-check macros use `obj` token where `klass` is expected, which can break users if those macros are used.
- **Study notes:** API returns mostly borrowed data except documented `transfer full` objects from higher-level player getters.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-signal-dispatcher-private.h`
- **Purpose:** Internal declaration of dispatcher entrypoint.
- **Key symbols/config:** `gst_player_signal_dispatcher_dispatch(...)` (`G_GNUC_INTERNAL`).
- **Dependencies:** Public dispatcher interface header.
- **Integration role:** Internal wrapper around interface dispatch vfunc (or direct emit fallback).
- **Risks:** Private API only; must stay in sync with public interface callback signature.
- **Study notes:** Useful for tracing how null dispatcher results in synchronous emit.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-signal-dispatcher.c`
- **Purpose:** Defines `GstPlayerSignalDispatcher` interface and dispatch trampoline.
- **Key symbols/config:** `G_DEFINE_INTERFACE`, `gst_player_signal_dispatcher_dispatch()`.
- **Dependencies:** GObject interface machinery.
- **Integration role:** Contract point for alternative signal delivery strategies.
- **Risks:** If implementation leaves `iface->dispatch` unset, runtime `g_return_if_fail` aborts dispatch path.
- **Study notes:** Contains synchronous fallback (`self == NULL`) with explicit `destroy(data)` call.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-signal-dispatcher.h`
- **Purpose:** Public interface declaration for signal dispatcher customization.
- **Key symbols/config:** `GstPlayerSignalDispatcherInterface::dispatch`, `GstPlayerSignalDispatcherFunc`.
- **Dependencies:** `gstplayer-types.h`, GStreamer core.
- **Integration role:** API extension point for event-loop integration.
- **Risks:** Interface is low-level; ownership of `data`/`destroy` must be honored by implementers.
- **Study notes:** Signature includes `GstPlayer *player`, enabling context-aware dispatchers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-types.h`
- **Purpose:** Forward declarations for core player types.
- **Key symbols/config:** `typedef struct _GstPlayer GstPlayer;` and class typedef.
- **Dependencies:** GStreamer + export prelude.
- **Integration role:** Breaks header dependency cycles for interfaces needing `GstPlayer*`.
- **Risks:** Minimal.
- **Study notes:** Pure type-forwarding header, no behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-video-overlay-video-renderer.c`
- **Purpose:** Concrete `GstPlayerVideoRenderer` based on `GstVideoOverlay` window embedding.
- **Key symbols/config:** Properties `"window-handle"` and `"video-sink"`; rectangle API; `create_video_sink` binds overlay handle/region.
- **Dependencies:** `gstplayer.h` (for pipeline access), `gst/video/video.h`.
- **Integration role:** Legacy renderer for UI toolkits that provide a native window handle.
- **Risks:** Property set for `"video-sink"` replaces pointer without unref of old sink; potential leak on repeated sets.
- **Study notes:** Renderer returns configured sink while controlling overlay on pipeline object from `gst_player_get_pipeline()`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-video-overlay-video-renderer.h`
- **Purpose:** Public API for overlay renderer creation and runtime window/rectangle operations.
- **Key symbols/config:** `*_new`, `*_new_with_sink`, set/get window handle, expose, set/get render rectangle.
- **Dependencies:** `gstplayer-video-renderer.h`, `gstplayer-types.h`.
- **Integration role:** Main “embed video in app window” public convenience API.
- **Risks:** `gpointer` window handles are platform-specific and unsafe if wrong-sized/invalid.
- **Study notes:** Rectangle APIs support toolkits without subwindow support.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-video-renderer-private.h`
- **Purpose:** Internal declaration for renderer sink creation trampoline.
- **Key symbols/config:** `gst_player_video_renderer_create_video_sink(...)`.
- **Dependencies:** Public video renderer interface.
- **Integration role:** Used internally by wrapper bridge code.
- **Risks:** Private signature couples legacy player and wrapper internals.
- **Study notes:** Thin internal helper header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-video-renderer.c`
- **Purpose:** Defines `GstPlayerVideoRenderer` interface and call-through helper.
- **Key symbols/config:** `G_DEFINE_INTERFACE`, `gst_player_video_renderer_create_video_sink()`.
- **Dependencies:** GObject interface support.
- **Integration role:** Extension point for custom sink construction.
- **Risks:** Hard fail if implementation omits `create_video_sink`.
- **Study notes:** No default sink behavior at interface layer; concrete classes must provide it.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-video-renderer.h`
- **Purpose:** Public interface declaration for video renderer plugins.
- **Key symbols/config:** `GstPlayerVideoRendererInterface::create_video_sink`.
- **Dependencies:** `gstplayer-types.h`, `gst/gst.h`.
- **Integration role:** API surface for app/custom renderer injection into `GstPlayer`.
- **Risks:** Return type ownership conventions of `GstElement*` must be respected by implementers/callers.
- **Study notes:** Kept intentionally minimal: one interface method.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-visualization.c`
- **Purpose:** Maintains discoverable audio visualization plugin descriptors.
- **Key symbols/config:** Boxed type `GstPlayerVisualization`; global cache (`vis_list`, `vis_cookie`) with mutex; registry scan for element factory klass containing `"Visualization"`.
- **Dependencies:** GStreamer registry/feature APIs, GLib queue/mutex.
- **Integration role:** Supports visualization selection APIs in `gstplayer.c`.
- **Risks:** Substring match on metadata klass is heuristic; plugin metadata inconsistencies can hide/show wrong features.
- **Study notes:** Cache invalidates via registry feature-list cookie, avoiding repeated full scans.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-visualization.h`
- **Purpose:** Public descriptor struct and list retrieval/freeing APIs for visualizations.
- **Key symbols/config:** `struct GstPlayerVisualization { name, description; }`, copy/free helpers, `gst_player_visualizations_get()`.
- **Dependencies:** player prelude and GStreamer base types.
- **Integration role:** App-level discovery UI (list and choose visualization).
- **Risks:** Caller must use matching free API for returned null-terminated arrays.
- **Study notes:** Boxed type enables language bindings/introspection friendliness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-wrapped-video-renderer-private.h`
- **Purpose:** Internal bridge type declaration used to wrap legacy renderer for new `GstPlay` API.
- **Key symbols/config:** `GstPlayerWrappedVideoRenderer`, `gst_player_wrapped_video_renderer_new(renderer, player)`.
- **Dependencies:** legacy renderer header + `gstplayer-types.h`.
- **Integration role:** Adapter object owned internally by `gstplayer.c`.
- **Risks:** Private casting macros expose implementation details but are internal-only.
- **Study notes:** Not installed as public header; migration scaffolding.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer-wrapped-video-renderer.c`
- **Purpose:** Implements adapter from legacy `GstPlayerVideoRenderer` to new `GstPlayVideoRenderer`.
- **Key symbols/config:** Implements `GST_TYPE_PLAY_VIDEO_RENDERER`; forwards `create_video_sink` to legacy `gst_player_video_renderer_create_video_sink(self->renderer, self->player)`.
- **Dependencies:** `<gst/play/gstplay-video-renderer.h>`, `gstplayer-video-renderer-private.h`, `gstplayer.h`.
- **Integration role:** Enables `GstPlayer` (legacy API) to run on top of `GstPlay`.
- **Risks:** Stores raw `GstPlayer *player` without ref; assumes player lifetime exceeds wrapper lifetime.
- **Study notes:** Core compatibility shim for post-1.20 migration path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer.c`
- **Purpose:** Main legacy `GstPlayer` implementation, now mostly a facade over `GstPlay` + `GstPlaySignalAdapter`.
- **Key symbols/config:** Properties (URI, tracks, volume, rate, offsets, multiview, config, renderer/dispatcher); signals (`uri-loaded`, `state-changed`, `media-info-updated`, etc.); enum registration helpers.
- **Dependencies:** `gst/play/play.h`, gst video/tag/pbutils APIs, internal wrappers (`media-info`, signal dispatcher, wrapped renderer).
- **Integration role:** Backward-compatibility layer preserving `GstPlayer` API while delegating behavior to `GstPlay`.
- **Risks:** Custom non-`GMainContext` signal dispatchers are effectively ignored in constructed path (adapter chosen without using dispatcher interface); behavior differs from older dispatch design.
- **Study notes:** Good file to trace migration architecture: legacy API wrappers + signal translation + type conversion.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/gstplayer.h`
- **Purpose:** Public top-level API for `GstPlayer`: lifecycle, playback control, tracks, media info, visualization, color balance, config, snapshot.
- **Key symbols/config:** `GstPlayerState`, `GstPlayerError`, `GstPlayerColorBalanceType`, full method surface.
- **Dependencies:** Core GStreamer/video, player sub-APIs (renderer/dispatcher/media-info).
- **Integration role:** Primary header consumed by C applications using legacy player API.
- **Risks:** Large API surface increases compatibility burden while underlying implementation is already migration-layer code.
- **Study notes:** Comment explicitly warns to migrate to `GstPlay` (deprecation trajectory).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/meson.build`
- **Purpose:** Build/install/package definition for `gstplayer-<api_version>` library and GIR metadata.
- **Key symbols/config:** `gstplayer_sources`, `gstplayer_headers`, shared library args (`-DBUILDING_GST_PLAYER`, `G_LOG_DOMAIN`), deps (`gstplay_dep`, `gstvideo_dep`, etc.), pkg-config name `gstreamer-player-1.0`.
- **Dependencies:** Meson/gnome GIR tooling, multiple GStreamer sub-libs.
- **Integration role:** Produces installable library, headers, pkg-config, optional introspection artifacts.
- **Risks:** GIR generation conditional on `build_gir` and non-static build can change binding availability across build configurations.
- **Study notes:** `libs_sources`/`doc_sources` wiring indicates this subtree is part of larger docs/aggregate build system.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/player-prelude.h`
- **Purpose:** Export/deprecation macro prelude for gst-player library ABI.
- **Key symbols/config:** `GST_PLAYER_API`, `GST_PLAYER_DEPRECATED`, `GST_PLAYER_DEPRECATED_FOR`.
- **Dependencies:** `gst/gst.h` for `GST_API_EXPORT/IMPORT`.
- **Integration role:** Included by public headers to keep symbol visibility/deprecation annotations consistent.
- **Risks:** Build flag mismatch (`BUILDING_GST_PLAYER`) can break symbol import/export on shared-library platforms.
- **Study notes:** Standard GStreamer prelude pattern.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/player/player.h`
- **Purpose:** Umbrella include for player convenience API.
- **Key symbols/config:** Includes prelude + key public player headers (`gstplayer.h`, media-info, dispatcher, overlay renderer, visualization).
- **Dependencies:** All listed public subheaders.
- **Integration role:** Single include entry point for consumers.
- **Risks:** Convenience header can pull broad API surface and increase compile dependencies.
- **Study notes:** No behavior; pure aggregation.

