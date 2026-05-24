# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpethreadedview.cpp

Source group: `group-024359-7eba21350193`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpe.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpe.h)
- Purpose: tiny shared header for common plugin-wide constants.
- Important symbols/config: `DEFAULT_LOCATION` is `"about:blank"`; used as default URI for the source element.
- Dependencies: only `<gst/gst.h>`.
- Integration role: centralizes a default value consumed by `GstWpeVideoSrc2`.
- Risks: minimal; changing `DEFAULT_LOCATION` changes startup behavior globally.
- Study notes: treat as low-level config anchor, not logic.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpe2.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpe2.cpp)
- Purpose: plugin entrypoint and registration.
- Important symbols/config: debug categories `wpevideosrc2`, `wpeview2`, `wpesrc2`; registers element name `wpevideosrc2` with `GST_TYPE_WPE_VIDEO_SRC`.
- Dependencies: GStreamer plugin API/macros and `gstwpevideosrc.h`.
- Integration role: links this code into the GStreamer plugin loader via `GST_PLUGIN_DEFINE`.
- Risks: if registration fails, plugin loads but element is unavailable.
- Study notes: first file to inspect when element naming/rank/loading issues appear.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpedisplay.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpedisplay.cpp)
- Purpose: implements `WPEDisplayGStreamer`, bridging WPE display abstraction to GStreamer GL/EGL context/device state.
- Important symbols/config: `wpe_display_gstreamer_connect`, `wpe_display_gstreamer_create_view`, signal `"wpe-view-created"`, `wpe_display_gstreamer_set_gl`.
- Dependencies: WPE platform API, GObject type system, GStreamer GL (`GstGLDisplay`, `GstGLContext`, `GstGLDisplayEGL`), EGL extension queries (`EGL_EXT_device_query`, `EGL_EXT_device_drm`, render-node variant).
- Integration role: receives GL context/display from `GstWpeVideoSrc2`, creates WPE views/toplevels, exposes EGL display + DRM device back to WPE/WebKit.
- Risks: strict EGL requirement (non-EGL contexts hard-fail); extension variability handled with fallbacks (empty DRM device) that may hide platform misconfiguration.
- Study notes: key adaptation point for compositor/GPU interoperability failures.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpedisplay.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpedisplay.h)
- Purpose: public type/interface for `WPEDisplayGStreamer`.
- Important symbols/config: `WPE_TYPE_DISPLAY_GSTREAMER`, constructor `wpe_display_gstreamer_new`, setter `wpe_display_gstreamer_set_gl`.
- Dependencies: WPE platform headers plus GStreamer GL/EGL headers.
- Integration role: consumed by `gstwpevideosrc` and view/toplevel wrappers.
- Risks: API is intentionally narrow; misuse is mostly around lifetime/ordering (must set GL before `connect`).
- Study notes: defines object boundary; behavior is in `.cpp`.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpethreadedview.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpethreadedview.cpp)
- Purpose: core runtime logic for WebKit/WPE rendering on a dedicated GLib thread, frame transport (DMA-BUF EGLImage or SHM), and input event forwarding.
- Important symbols/config: `GstWPEContextThread::singleton/dispatch/createWPEView`; `GstWPEThreadedView` ctor/dtor; `setPendingBuffer`; `image`/`buffer`; `frameComplete`; `dispatch*Event`; load/error callbacks.
- Dependencies: WebKit/WPE APIs, GStreamer GL/EGL/video/nav APIs, `xkbcommon` for key symbol translation, GLib threading/sources/locks.
- Integration role: executes WebView operations on a private main context, translates WPE buffers into GStreamer-consumable objects, and maps `GstNavigation` events into `WPEEvent`s.
- Risks: concurrency-heavy path with lock/condition coordination; potential lifetime leaks around `m_pending_buffer` reassignment; possible deadlock if `dispatch` is ever called reentrantly from its own context thread; keyboard path allocates UCS-4 buffer without visible free in snippet.
- Study notes: this is the highest complexity and highest bug-density area; prioritize thread/lifetime tracing and stress tests (rapid resize, renegotiation, high input rate, process crash recovery).

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpethreadedview.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpethreadedview.h)
- Purpose: class contracts for threaded view and singleton context thread.
- Important symbols/config: render/data APIs (`loadUri`, `loadData`, `runJavascript`), buffer accessors, navigation dispatch APIs, synchronization primitives and pending/committed buffer slots.
- Dependencies: EGL, GLib, GStreamer GL, WPE/WebKit, C++ `optional/utility`.
- Integration role: shared interface used by `gstwpevideosrc` and `gstwpeview`.
- Risks: declares `disconnectLoadFailedSignal()` but no implementation shown in provided set; verify definition elsewhere to avoid ODR/link/API drift.
- Study notes: useful as ownership map (which component owns WebKit, GL objects, and buffer state).

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpetoplevel.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpetoplevel.cpp)
- Purpose: minimal `WPEToplevelGStreamer` implementation.
- Important symbols/config: `wpe_toplevel_gstreamer_resize` calls `wpe_toplevel_resized` then iterates views and calls `wpe_view_resized`.
- Dependencies: WPE toplevel/view APIs and GObject type system.
- Integration role: couples display resize changes to all attached WPE views.
- Risks: simple but central to correct size propagation; any mismatch causes rendering scale artifacts.
- Study notes: good checkpoint when debugging “view size not updating” issues.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpetoplevel.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpetoplevel.h)
- Purpose: type declaration for `WPEToplevelGStreamer`.
- Important symbols/config: `WPE_TYPE_TOPLEVEL_GSTREAMER`, factory `wpe_toplevel_gstreamer_new`.
- Dependencies: `gstwpedisplay.h` and GObject.
- Integration role: used by `WPEDisplayGStreamer::create_view`.
- Risks: none beyond standard GObject type wiring.
- Study notes: mostly boilerplate; behavior lives in `.cpp`.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpevideosrc.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpevideosrc.cpp)
- Purpose: main `wpevideosrc2` element implementation (`GstGLBaseSrc` subclass) producing either GL textures or BGRA raw frames from WPE/WebKit rendering.
- Important symbols/config: properties `location`, `draw-background`; signals `wpe-view-created`, `configure-web-view`, action signals `load-bytes`, `run-javascript`; caps (`WPE_GL_CAPS`, `WPE_RAW_CAPS`); start/stop/allocation/event/query paths.
- Dependencies: GStreamer base/gl/video/navigation APIs, EGL memory helpers, WebKit/WPE wrappers (`GstWPEThreadedView`, `WPEDisplayGStreamer`), `xkbcommon`.
- Integration role: orchestrator between pipeline negotiation, display/view lifecycle, buffer production timing, and UI input/control surface.
- Risks: dual-mode GL/SHM path increases state complexity; lock interactions (`WPE_LOCK` and `GST_OBJECT_LOCK`) require ordering discipline; restart/renegotiation paths are sensitive to stale buffers and thread timing.
- Study notes: this is the external API surface (element behavior), so regressions here are user-visible first.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpevideosrc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpevideosrc.h)
- Purpose: public element type declaration.
- Important symbols/config: `GST_TYPE_WPE_VIDEO_SRC`, `G_DECLARE_FINAL_TYPE`, helper `gst_wpe_video_src_configure_web_view`.
- Dependencies: WPE/WebKit and GStreamer GL base headers.
- Integration role: header boundary imported by plugin init, display/view/threaded-view code.
- Risks: minimal; keep signature compatibility with signal/callback uses.
- Study notes: entry header for embedding/custom signal handling around webview setup.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpeview.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpeview.cpp)
- Purpose: `WPEViewGStreamer` adapter that forwards WPE render callbacks to `GstWPEThreadedView`.
- Important symbols/config: `render_buffer` override invokes `client->setPendingBuffer`; `wpe_view_gstreamer_set_client`.
- Dependencies: WPE view API, GObject, threaded-view class.
- Integration role: glue layer where WPE frame production enters plugin-owned buffer lifecycle.
- Risks: assumes `client` is set before first render callback; no null-guard in callback path.
- Study notes: narrow but critical handoff point for frame availability/errors.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpeview.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/gstwpeview.h)
- Purpose: type declarations for `WPEViewGStreamer` and client attachment API.
- Important symbols/config: `WPE_TYPE_VIEW_GSTREAMER`, factory `wpe_view_gstreamer_new`, `wpe_view_gstreamer_set_client`.
- Dependencies: GObject and display wrapper header.
- Integration role: interface consumed by display creation and threaded view initialization.
- Risks: lifecycle ownership of `client` is implicit (raw pointer), so destruction ordering is important.
- Study notes: useful for mapping object graph: display -> view -> threaded client.

## [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wpe2/meson.build)
- Purpose: build/feature gating for `gstwpe2` plugin.
- Important symbols/config: option gate `wpe2`; dependency checks (`gstgl`, `wpe-webkit-2.0 >= 2.50.0`, header `wpe/wpe-platform.h`, `egl`, `xkbcommon >= 0.8`); C++17 override; installs library as plugin.
- Dependencies: Meson feature options and multiple GStreamer/WPE/system deps.
- Integration role: prevents partial builds by early `subdir_done()` when prerequisites are missing; exports docs source mapping to plugin metadata.
- Risks: strict dependency set can silently skip plugin build in feature-auto configurations; diagnosing missing plugin requires reading this gate chain.
- Study notes: first stop for “plugin not built/installed” issues.

