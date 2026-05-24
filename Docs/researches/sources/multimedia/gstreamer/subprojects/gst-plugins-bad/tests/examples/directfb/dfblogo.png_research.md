# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/dfblogo.png

Source group: `group-024655-e556b10eeba0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/decker.ttf](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/decker.ttf)
- **Purpose:** Bundled TrueType font used by the DirectFB demo to render on-screen instruction text (`CreateFont("decker.ttf", ...)` in `gstdfb.c`).
- **Important symbols/config:** Font metadata reports family/style `Decker / Bold`, scalable outline font, with broad Latin charset coverage; file size is `37048` bytes.
- **Dependencies:** Runtime-loaded by DirectFB font API; path is relative, so process working directory must contain this file.
- **Integration role:** Provides deterministic text rendering in the background instructional overlay, avoiding host-font dependency.
- **Risks:** Missing file or wrong CWD will make `DFBCHECK(dfb->CreateFont(...))` fatal-exit the app.
- **Study notes:** `fc-scan`/`file` are useful for validating family/style and format quickly during asset audits.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/dfblogo.png](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/dfblogo.png)
- **Purpose:** Static logo image rendered into one alpha window via DirectFB image provider.
- **Important symbols/config:** PNG, `512x145`, `8-bit gray+alpha`, non-interlaced; file size `7722` bytes.
- **Dependencies:** Loaded through `dfb->CreateImageProvider("dfblogo.png", ...)` and drawn by `provider->RenderTo(...)`.
- **Integration role:** Visual identity/demo content for `window1`; dimensions align with hardcoded window size `512x145`.
- **Risks:** Relative-path loading can fail if run from another directory; failure is fatal through `DFBCHECK`.
- **Study notes:** Gray+alpha format implies the demo relies on window alpha blending behavior rather than full-color RGB content.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/gstdfb.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/gstdfb.c)
- **Purpose:** End-to-end DirectFB + GStreamer interactive demo: creates 3 windows, draws static assets/text, plays video/audio, and handles mouse/keyboard window manipulation.
- **Important symbols/config:**
  - `DFBCHECK` macro (`:43`) wraps DirectFB calls and aborts on error.
  - Dynamic pad plumbing via `dyn_link`, `dynamic_link`, `setup_dynamic_link` (`:52-117`).
  - Video-size-to-window resize hook via `notify::caps` -> `size_changed` (`:80-102`, `:362-363`).
  - GStreamer graph (`:331-369`): `gnomevfssrc -> decodebin -> {video queue/videoscale/videoconvert/dfbvideosink, audio queue/audioconvert/alsasink}`.
  - Event loop (`:374-497`): focus tracking, drag-to-move, raise-on-middle-click, pulsating opacity with `sin(myclock()/300.0)`.
- **Dependencies:** DirectFB (`directfb.h`), GStreamer core (`gst/gst.h`), ALSA sink element, libm (`sin`), plus local assets `decker.ttf` and `dfblogo.png`.
- **Integration role:** This is the core example implementation consumed by `meson.build` as executable `gstdfb`; demonstrates plugin behavior (`dfbvideosink`) in a realistic UI/event environment.
- **Risks:**
  - Uses legacy element `gnomevfssrc`; commonly unavailable on modern GStreamer setups.
  - No null checks after `gst_element_factory_make`; missing plugins can cascade into NULL dereference.
  - `argv[1]` is used for source `location` unconditionally (`:334`) even though earlier logic allows `argc < 2`.
  - Dynamic pad linking has no caps/media-type filtering and ignores `gst_pad_link` return values.
  - `dyn_link` allocations (`g_new0`, `g_strdup`) are never freed.
- **Study notes:** Good specimen for legacy GStreamer-0.10-era patterns and DirectFB window/event APIs; also good target for modernization exercises (URI source replacement, robust pad filtering, teardown hygiene).

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/directfb/meson.build)
- **Purpose:** Build rule for the DirectFB demo executable.
- **Important symbols/config:** Builds `executable('gstdfb', 'gstdfb.c', ...)` only when `directfb_dep.found()`; links `gst_dep`, `directfb_dep`, `libm`; adds `-Wno-redundant-decls`; `install: false`.
- **Dependencies:** Requires DirectFB dev dependency plus GStreamer and math library at build/link time.
- **Integration role:** Keeps this example optional and non-installed, fitting test/example-only packaging semantics.
- **Risks:** Silent omission when DirectFB is missing can hide regressions in CI unless a DirectFB-enabled job exists.
- **Study notes:** Minimal, intentionally scoped Meson target; useful reference for conditional example binaries in this subproject.

