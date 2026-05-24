# Research: sources/desktop/gtk/gtk/media/gtkgstpaintableprivate.h

Source group: `group-010601-7b444e23e53b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/media/gtkgstbin.c`
- **Purpose**: Implements `GtkGstBin`, a custom `GstBin` source element that bridges GTK media inputs (`GInputStream`) into GStreamer via `giostreamsrc`.
- **Important symbols/configuration**:
  - `GtkGstBin` fields: `src` (`giostreamsrc` element), `uri` string.
  - URI handler interface reports `GST_URI_SRC`, protocol `gtk-media-stream`, and stores URI via `gtk_gst_uri_handler_set_uri()`.
  - Static pad template `src_templ` and ghost-pad wiring from internal `giostreamsrc:src` to bin `src`.
  - `gtk_gst_bin_set_stream()` sets `"stream"` property on internal source element.
- **Dependencies**: GLib/GObject, GIO (`GInputStream`), GStreamer core (`GstBin`, `GstURIHandler`, pads/templates).
- **Integration role**: Registered/used by `GtkGstMediaFile` as the `playbin` source (`gtk-media-stream://` URI) so GTK-side file/stream objects feed the pipeline.
- **Risks**:
  - No explicit failure handling if `giostreamsrc` creation fails.
  - `set_uri()` accepts any URI string without validation.
  - Assumes ghost-pad creation path always succeeds.
- **Study notes**: Key bridge point for non-URI GTK inputs into `gst_play`; inspect this first when debugging “can’t open stream/file” issues.

## FILE: `sources/desktop/gtk/gtk/media/gtkgstbinprivate.h`
- **Purpose**: Private type declaration/API for `GtkGstBin`.
- **Important symbols/configuration**:
  - `G_DECLARE_FINAL_TYPE(GtkGstBin, ..., GstBin)`.
  - Exported helper: `gtk_gst_bin_set_stream(GtkGstBin*, GInputStream*)`.
- **Dependencies**: `<gio/gio.h>`, `<gst/gst.h>`.
- **Integration role**: Consumed by media backend internals (`gtkgstmediafile.c`) for source setup.
- **Risks**: Private header boundary; misuse outside intended module could couple callers to unstable internals.
- **Study notes**: Minimal surface; all behavior lives in `gtkgstbin.c`.

## FILE: `sources/desktop/gtk/gtk/media/gtkgstmediafile.c`
- **Purpose**: GStreamer-backed implementation of `GtkMediaFile`/`GtkMediaStream`, including playback control, stream lifecycle, and paintable forwarding.
- **Important symbols/configuration**:
  - `GtkGstMediaFile` owns `GstPlay`, `GstPlaySignalAdapter`, `GstElement *playbin`, `GtkGstBin *src`, and backing `GdkPaintable`.
  - Time conversion macros: `TO_GST_TIME`, `FROM_GST_TIME`.
  - Builtin module registration via `GTK_DEFINE_BUILTIN_MODULE_TYPE_WITH_CODE`, implementing `GDK_TYPE_PAINTABLE` and extension point `"gstreamer"` with priority `20`; calls `gst_init(NULL,NULL)`.
  - `gtk_gst_media_file_ensure_prepared()` maps `GstPlayMediaInfo` into GTK stream-prepared state (audio/video/seekable/duration).
  - Version-gated loop handling for `GST_CHECK_VERSION(1,27,90)` (`gst_play_config_set_loop`), fallback EOS seek in older versions.
  - `source-setup` callback binds `GtkMediaFile` file/input-stream to `GtkGstBin`.
  - Stream ops wired: `open/close/play/pause/seek/update_audio/realize/unrealize`.
- **Dependencies**: GTK media APIs, GDK paintable, GIO stream/file, GStreamer Play API, internal `GtkGstPaintable` and `GtkGstBin`.
- **Integration role**: Central backend adapter from GTK media abstraction to GStreamer playback pipeline and rendering sink.
- **Risks**:
  - `source_setup_cb` uses `g_return_if_fail(stream != NULL)`; failures become soft aborts, not rich error propagation.
  - Preparation logic includes optimistic fallback media capabilities when media-info absent.
  - Multiple version-conditional loop behaviors can diverge across GStreamer versions.
- **Study notes**: For playback-state bugs, trace signal callbacks (`position-updated`, `media-info-updated`, `seek-done`, `end-of-stream`, `error`) and preparation timing.

## FILE: `sources/desktop/gtk/gtk/media/gtkgstmediafileprivate.h`
- **Purpose**: Private type declaration for `GtkGstMediaFile`.
- **Important symbols/configuration**:
  - `G_DECLARE_FINAL_TYPE(GtkGstMediaFile, ..., GtkMediaFile)`.
- **Dependencies**: `<gtk/gtkmediafile.h>`.
- **Integration role**: Internal compile-time linkage for the GTK GStreamer media backend module.
- **Risks**: None beyond standard private-header stability concerns.
- **Study notes**: No behavior; only type exposure.

## FILE: `sources/desktop/gtk/gtk/media/gtkgstpaintable.c`
- **Purpose**: Implements `GtkGstPaintable`, both as a `GdkPaintable` (for rendering/display) and `GstPlayVideoRenderer` (for creating the playback sink).
- **Important symbols/configuration**:
  - State: current `image`, `pixel_aspect_ratio`, `viewport`, `orientation`, optional `surface`.
  - Paint path applies viewport translation/clipping and orientation transforms (rotate/flip variants from `GST_VIDEO_ORIENTATION_*`).
  - Video renderer hook: `create_video_sink()` builds `GtkGstSink`; may wrap in platform bins:
    - Win32 path with optional `d3d12upload`/`d3d12convert` sink bin.
    - GL path optional `glsinkbin`.
    - Fallback to non-GL sink when GL context unavailable.
  - Async frame update path: `gtk_gst_paintable_queue_set_texture()` uses `g_main_context_invoke_full` to set texture on main context.
- **Dependencies**: GDK/GTK snapshot APIs, Graphene, GStreamer Play API, internal `GtkGstSink`.
- **Integration role**: Rendering bridge between GStreamer sink output and GTK paintable consumed by `GtkGstMediaFile`.
- **Risks**:
  - Transform/orientation math complexity can cause subtle sizing/cropping bugs.
  - Surface tracking is intentionally simplistic (single surface, no ref counting).
  - GL/non-GL fallback paths vary by platform/runtime capabilities.
- **Study notes**: Critical for visual correctness (orientation, aspect, viewport). Examine `snapshot` and queued texture update when debugging frame presentation issues.

## FILE: `sources/desktop/gtk/gtk/media/gtkgstpaintableprivate.h`
- **Purpose**: Private API for `GtkGstPaintable`.
- **Important symbols/configuration**:
  - Type declaration.
  - API: constructor, `realize/unrealize`, and `queue_set_texture(...)`.
- **Dependencies**: GDK and Graphene.
- **Integration role**: Used by `GtkGstMediaFile` and `GtkGstSink` integration points.
- **Risks**: Internal API only; callers must respect GTK main-context expectations implied by queued texture update.
- **Study notes**: Focus on call sites to understand threading and lifecycle assumptions.

## FILE: `sources/desktop/gtk/gtk/media/gtkgstsink.c`
- **Purpose**: Custom `GstVideoSink` (`GtkGstSink`) that converts incoming video buffers into `GdkTexture` objects and forwards them to `GtkGstPaintable`.
- **Important symbols/configuration**:
  - Properties: `paintable`, `gl-context`, `display`, readonly `uses-gl`.
  - Pad caps advertise multiple memory paths: DMABuf, GL memory, system memory, and Win32 D3D12 when enabled.
  - `get_caps()/set_caps()` negotiate formats and derive `GdkColorState` from `GstVideoColorimetry`.
  - Allocation/query/event hooks:
    - `propose_allocation()` configures GL or D3D12 pools/meta.
    - `query()` handles GL context sharing.
    - `event()` reads orientation tags and updates render orientation.
  - Texture conversion pipeline (`gtk_gst_sink_texture_from_buffer()`):
    - D3D12 -> `GdkD3D12TextureBuilder`
    - DMABuf -> `GdkDmabufTextureBuilder`
    - GL memory -> `GdkGLTextureBuilder`
    - CPU memory -> `GdkMemoryTextureBuilder` (with contiguous-buffer replacement if needed)
  - `show_frame()` queues texture updates into paintable.
  - `gtk_gst_sink_initialize_gl()` wraps native GDK GL context for GStreamer across X11/Wayland/macOS/Win32.
- **Dependencies**: GStreamer video/gl/allocators APIs, GDK private memory/DMABuf APIs, platform-specific GDK/GStreamer backends (X11, Wayland, Win32, macOS), D3D12 on Windows.
- **Integration role**: Core rendering sink used by `GtkGstPaintable` video renderer, enabling efficient zero-copy paths where possible.
- **Risks**:
  - Heavy platform-conditional code; backend divergence likely.
  - Uses private GDK headers/APIs (`gdkmemoryformatprivate.h`, dmabuf private API), increasing compatibility risk.
  - GL context wrapping/sync handling is delicate; cross-context synchronization bugs can cause rendering artifacts.
  - Fallback/copy path may impact performance for non-contiguous CPU buffers.
- **Study notes**: Primary file for performance/rendering issues. Investigate caps negotiation, memory-type selection, and texture builder failures first.

## FILE: `sources/desktop/gtk/gtk/media/gtkgstsinkprivate.h`
- **Purpose**: Private type/struct definition for `GtkGstSink`.
- **Important symbols/configuration**:
  - `GtkGstSink` struct fields: negotiated video info, DRM info, pool, paintable/display/GL context objects, color state, `uses_gl`, `orientation`.
  - Uses unstable GStreamer GL API (`#define GST_USE_UNSTABLE_API`).
- **Dependencies**: Internal paintable header, GStreamer core/GL/video.
- **Integration role**: Shared internal contract between sink implementation and consumers constructing/configuring sink.
- **Risks**: Direct struct exposure in private header can make internal refactors harder if widely included.
- **Study notes**: Good map of sink runtime state.

## FILE: `sources/desktop/gtk/gtk/media/meson.build`
- **Purpose**: Build gating for media backend sources/dependencies.
- **Important symbols/configuration**:
  - Enables `gstreamer` backend only if `gstplay_dep`, `gstgl_dep`, and `gstallocators_dep` are found.
  - Adds deps: `libm`, `gstplay_dep`, `gstgl_dep`, `gstallocators_dep`, `gstd3d12_dep`.
  - Adds source set: `gtkgstmediafile.c`, `gtkgstpaintable.c`, `gtkgstsink.c`, `gtkgstbin.c`.
- **Dependencies**: Meson dependency discovery and optional platform-specific D3D12 dep.
- **Integration role**: Determines whether this GTK GStreamer media backend is compiled into the build.
- **Risks**:
  - Missing any required dep disables backend entirely.
  - D3D12 dep included in list; behavior depends on how `gstd3d12_dep` is defined upstream.
- **Study notes**: First stop when backend is absent at runtime/build time.

