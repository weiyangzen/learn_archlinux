# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/waylandsink/wayland-threads.c

Source group: `group-024672-4168f786b300`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/waylandsink/main.c`

**Purpose**
- GTK3 + GStreamer demo showing how to embed `waylandsink` video output into a GTK Wayland widget.
- Supports two modes: `playbin3` URI playback (with loop-like playlist cycling) and `videotestsrc` test pattern (`--live` optional).

**Important symbols / configuration**
- `live` + `GOptionEntry entries[]`: CLI flag `-l/--live` toggles live source behavior.
- `DemoApp`: holds GTK widgets, pipeline pointer, overlay pointer, argv playlist state.
- `bus_sync_handler()`: key integration point handling:
  - `gst_is_wl_display_handle_need_context_message()` to inject Wayland display context.
  - `gst_is_video_overlay_prepare_window_handle_message()` to set `wl_surface` handle + render rectangle.
- `video_widget_draw_cb()`: updates overlay render rectangle on draw.
- `on_about_to_finish()`: advances URI index and sets next URI on `playbin`.
- Uses unstable Wayland GStreamer API (`gst/wayland/wayland.h`).

**Dependencies**
- GTK3 (`gtk/gtk.h`, `gdk/gdk.h`, `gdkwayland.h`).
- GStreamer core + video overlay + Wayland integration.
- Requires GTK compiled with Wayland backend (`#ifdef GDK_WINDOWING_WAYLAND`).

**Integration role**
- Example/test app validating correct Wayland context propagation and `GstVideoOverlay` window-handle usage with GTK widgets.
- Demonstrates handling when message source may be `playbin` rather than raw sink (important for restart behavior).

**Risks / edge cases**
- Hard dependency on `window.ui` at runtime; missing file aborts with `g_error`.
- `gtk_widget_get_window()`/Wayland surface assumptions require realized widget; timing issues could break handle retrieval in modified flows.
- Frequent state changes via buttons can expose race/state-transition quirks in real pipelines.
- Uses unstable API compile flag; compatibility may shift across GStreamer versions.

**Study notes**
- Good reference for bus sync message interception and explicit Wayland context injection.
- Note design rationale in comments about using `playbin` as overlay owner to preserve render rectangle after playback restarts.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/waylandsink/meson.build`

**Purpose**
- Build definitions for Wayland example binaries in this directory.

**Important symbols / configuration**
- Guard: `if not use_wayland subdir_done()` disables whole example dir when Wayland support is off.
- Dependencies:
  - `gtk_dep = dependency('gtk+-3.0', required: get_option('examples'))`
  - `gtk_wayland_dep = dependency('gtk+-wayland-3.0', required: get_option('examples'))`
- Builds `waylandsink` only if both GTK deps are found.
- Always declares `wayland_threads` executable (subject to earlier `use_wayland` gate).
- `c_args` includes `-DGST_USE_UNSTABLE_API` for both examples.

**Dependencies**
- Project-level vars: `use_wayland`, `configinc`, `gst_dep`, `gstwayland_dep`, `wl_client_dep`, `gst_plugins_bad_args`.
- External libs: GTK3, GTK Wayland backend, Wayland client, GStreamer.

**Integration role**
- Connects examples into gst-plugins-bad build/test ecosystem without installation (`install: false`), so these are dev/test artifacts.

**Risks / edge cases**
- If `examples` option marks deps required, missing GTK Wayland may fail configuration rather than just skipping.
- Unstable API define can require source adjustments when API changes.

**Study notes**
- Demonstrates Meson pattern: conditional executable creation by dependency availability + global feature gate (`use_wayland`).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/waylandsink/wayland-threads.c`

**Purpose**
- Threading-focused Wayland/GStreamer example validating multi-threaded Wayland event queue handling while running multiple `waylandsink` pipelines.

**Important symbols / configuration**
- `App` struct tracks Wayland objects (`wl_display`, wrapper, queue, registry, compositor), pipelines, main loop, thread.
- `retry` (global, default `100`): controls restart attempts after EOS/error.
- `build_pipeline()`: creates `videotestsrc num-buffers=N ! waylandsink`, attaches bus watch + sync handler.
- `bus_sync_handler()`: injects Wayland display context on `need-context` message.
- `registry_handle()`: binds `wl_compositor` from registry.
- `wl_main_thread_run()`: dispatches Wayland queue in a separate thread.
- `message_cb()`: on `ERROR`/`EOS`, toggles source element `NULL -> PLAYING`, decrements retry, exits loop when exhausted.

**Dependencies**
- GStreamer core + video overlay + Wayland GStreamer API.
- Native Wayland client API (`wl_display_*`, registry/compositor/queue primitives).
- GLib threading and main loop.

**Integration role**
- Stress/behavior example for Wayland sink context and event dispatch in threaded scenarios with concurrent pipelines.

**Risks / edge cases**
- `wl_main_thread_run()` loop appears logically suspect: returns after first successful dispatch due to immediate `return NULL` inside loop body.
- Restart logic uses `GST_MESSAGE_SRC(message)` state transitions; source may not always be the full pipeline, which can produce unexpected behavior.
- `retry` is global and shared for both pipelines; one stream can consume retries impacting the other.
- Some fields (`overlay`) are unused, suggesting partial/legacy code.

**Study notes**
- Useful for understanding Wayland proxy wrapper + custom event queue setup.
- Cleanup ordering is carefully explicit for Wayland objects and thread join; good teardown template despite thread-loop caveat.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/waylandsink/window.ui`

**Purpose**
- GTK Builder UI definition consumed by `main.c` (`gtk_builder_add_from_file("window.ui", ...)`) for the Wayland demo window.

**Important symbols / configuration**
- Top-level `GtkWindow` id: `window`.
- Video host widget: `GtkEventBox` id `videoarea`, `width_request=400`, `height_request=300`, `app_paintable=true`, `double_buffered=false`, `vexpand=true`.
- Control buttons in `GtkButtonBox`:
  - `button_playing`, `button_paused`, `button_ready`, `button_null`.

**Dependencies**
- GTK+ 3.0 XML schema (`<requires lib="gtk+" version="3.0"/>`).
- Runtime coupling to `main.c` object IDs for signal hookup.

**Integration role**
- Declarative UI layer separating widget layout from C logic; enables `main.c` to focus on pipeline and overlay control paths.

**Risks / edge cases**
- ID/name drift between UI file and C lookup (`gtk_builder_get_object`) would break controls or embedding.
- `double_buffered=false` is intentional for drawing behavior, but may interact differently across GTK backends.

**Study notes**
- Minimal but complete control panel for forcing pipeline state transitions while observing sink behavior in embedded Wayland rendering.

