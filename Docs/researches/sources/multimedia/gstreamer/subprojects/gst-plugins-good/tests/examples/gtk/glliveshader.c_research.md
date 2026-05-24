# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/gtk/glliveshader.c

Source group: `group-025075-ee5f4150de7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/gtk/glliveshader.c`
- **Purpose:** Interactive GTK + GStreamer GL example that renders `videotestsrc` through `glshader` and lets users live-edit vertex/geometry/fragment GLSL code.
- **Important symbols/config:**
  - Shader templates: `vert`, `geom`, `frag` (`#version 330`).
  - State structs: `shader_state` (GL context, shader element, compile status label, stage text state), `text_view_state`.
  - Shader lifecycle helpers: `_find_source_for_shader_type`, `_add_stage_to_shader`, `_new_shader`, `_create_shader`.
  - UI/interaction: `_new_source_view`, `_on_text_changed`, `_set_compilation_state`.
  - Pipeline: `videotestsrc ! glupload ! glshader ! gtkglsink`.
  - Signal hook: `glshader` `"create-shader"` to supply rebuilt `GstGLShader`.
- **Dependencies:** `gst/gst.h`, `gst/gl/*`, `gtk/gtk.h`, optional X11 thread init (`XInitThreads` under `GST_GL_HAVE_WINDOW_X11`).
- **Integration role:** Developer test/demo for GL shader hot-reload path in `gst-plugins-good` GTK examples; validates runtime shader compilation and UI-thread status reporting.
- **Risks/limitations:**
  - Intentional/known leak of stored shader strings at shutdown (comment notes this).
  - `_new_source_view` uses static index `i`; not reusable/reentrant and capped by `MAX_SHADER_STAGES`.
  - Compile/link failures are logged and ignored (non-fatal), which can hide persistent bad states.
- **Study notes:** Good reference for cross-thread/UI-safe updates (`g_main_context_invoke`) and for implementing custom `create-shader` callbacks with `glshader`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/gtk/gtkglsink.c`
- **Purpose:** GTK control-panel demo for GL video sink pipeline state transitions (`NULL/READY/PAUSED/PLAYING`).
- **Important symbols/config:**
  - State button callbacks: `button_state_*_cb`.
  - Shutdown handlers: `end_stream_cb`, `destroy_cb`.
  - Pipeline: `videotestsrc ! glupload ! glfiltercube ! gtkglsink`.
  - Caps filter on source→upload: `video/x-raw, 640x480, RGBA, 30/1`.
  - Retrieves sink widget via `g_object_get(videosink, "widget", &area, NULL)`.
- **Dependencies:** GTK, GStreamer core, GStreamer GL, X11-specific GL display support when enabled.
- **Integration role:** Exercises `gtkglsink` embedding and GL path behavior with explicit pipeline state manipulation from GTK UI.
- **Risks/limitations:**
  - `message::warning` is handled like EOS/error and quits app; warnings become fatal in this sample.
  - Error text says “link videosrc to glfiltercube” in both link checks, including second link path; message is imprecise.
- **Study notes:** Useful minimal pattern for hosting GL sink widget in a GTK window and driving state transitions interactively.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/gtk/gtkhttpsrc.c`
- **Purpose:** Example web-stream player (`playbin`) demonstrating TLS certificate handling and HTTP redirection visibility in GTK.
- **Important symbols/config:**
  - Global state: `playbin`, `accept_bad_certificates`, `stream_uri`, `redirection_uri`, `cert_errors`.
  - TLS mapping helper: `tls_errors_to_string`.
  - Playback controls: `start_playback`, `stop_playback`.
  - UI: main URL entry window (`show_main_window`), non-blocking certificate dialog (`show_dialog`, `dialog_update`).
  - GStreamer hooks:
    - `source-setup` → `source_setup_cb` to connect per-source `accept-certificate` when supported.
    - Bus `message::element` → parse `"http-headers"` structure for `"redirection-uri"`.
    - Bus `message::error` → detailed diagnostics then stop playback.
- **Dependencies:** GTK 3, GStreamer, GLib TLS (`GTlsCertificateFlags`).
- **Integration role:** Demonstrates safe GUI interaction with streaming-thread callbacks (`g_idle_add`), and runtime policy decision flow for invalid certs.
- **Risks/limitations:**
  - Security risk by design: allows user to accept invalid certificates.
  - Global strings are replaced but not comprehensively freed at exit.
  - “One click only” UX (play button disabled) limits retry workflow.
- **Study notes:** Strong reference for thread-boundary handling: never mutate GTK UI directly from streaming callbacks; marshal to main loop.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/gtk/gtksink.c`
- **Purpose:** Non-GL GTK sink embedding example with state-control window and simple test source.
- **Important symbols/config:**
  - Same control/shutdown callback pattern as `gtkglsink.c`.
  - Pipeline: `videotestsrc ! gtksink`.
  - Caps: `video/x-raw, 640x480, BGRA`.
  - Sink widget extraction via `"widget"` property; explicit `gtk_widget_realize(area)`.
- **Dependencies:** GTK, GStreamer core (`gtksink` plugin path, no explicit GL elements in pipeline).
- **Integration role:** Baseline GTK sink demo; contrasts with GL variant by removing GL upload/effect chain.
- **Risks/limitations:**
  - As in GL sample, `message::warning` is treated as terminal.
  - Warning text still mentions `glfiltercube`, likely copy/paste artifact.
- **Study notes:** Good minimal template for integrating `gtksink` widget and caps-filtered source linkage.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/gtk/meson.build`
- **Purpose:** Build definitions for GTK example binaries in this directory.
- **Important symbols/config:**
  - Always builds: `gtkhttpsrc`, `gtksink`.
  - Conditionally builds when `have_gstgl`: `gtkglsink`, `glliveshader`.
  - Dependency sets:
    - Base examples: `[gst_dep, gtk_dep, optional_deps]`.
    - GL examples add `gstgl_dep`; `glliveshader` also adds `gstglproto_dep`; both include `x11_dep`.
  - Shared flags: `c_args: gst_plugins_good_args`, `include_directories: [configinc]`, `install: false`.
- **Dependencies:** Meson options/variables from parent project (`have_gstgl`, dep objects).
- **Integration role:** Keeps examples as non-installed test/demo executables, with GL examples gated by GL support.
- **Risks/limitations:**
  - `x11_dep` is listed for GL examples, so portability depends on how that dep is configured upstream.
- **Study notes:** Shows clean split between always-on GTK demos and optional GL demos via feature gating.

