# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstbayerorc-dist.h

Source group: `group-024437-3a2d10f2a7a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstbayer.c`

- **Purpose:** Plugin entrypoint for the Bayer module in `gst-plugins-bad`; registers Bayer-related elements with GStreamer.
- **Important symbols/configuration:**
  - `plugin_init(GstPlugin *plugin)` registers `bayer2rgb` and `rgb2bayer` via `GST_ELEMENT_REGISTER(...)`.
  - `GST_PLUGIN_DEFINE(...)` publishes plugin metadata (`name=bayer`, description, version/license/package fields from build macros).
- **Dependencies:** `gst/gst.h`, local `gstbayerelements.h`, build-time macros from `config.h`.
- **Integration role:** This is the glue file that makes the element implementations discoverable by the GStreamer plugin loader.
- **Risks/edge cases:** Uses `ret |= ...` accumulation; function returns true if any register call succeeds, which could mask partial registration failure.
- **Study notes:** Start here when tracing plugin load/registration behavior; element logic is elsewhere (`gstbayer2rgb.c`, rgb2bayer source not included here).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstbayer2rgb.c`

- **Purpose:** `bayer2rgb` `GstBaseTransform` element converting `video/x-bayer` (8/10/12/14/16-bit variants, multiple Bayer orders) to `video/x-raw` RGB(A)/BGR(A) formats.
- **Important symbols/configuration:**
  - Type/registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE(bayer2rgb, ...)`.
  - Caps:
    - Sink caps include Bayer pattern/order/bit-depth/endian combinations (`BAYER_CAPS_*` macros, `SINK_CAPS`).
    - Src caps support 32-bit and 64-bit RGBA-family layouts (`SRC_CAPS`).
  - State fields in `GstBayer2RGB`: `width`, `height`, `format`, `bpp`, `bigendian`, channel offsets (`r_off/g_off/b_off`), `GstVideoInfo info`.
  - Negotiation path:
    - `gst_bayer2rgb_set_caps()` parses Bayer format string and output layout offsets.
    - `gst_bayer2rgb_transform_caps()` maps between `video/x-bayer` and `video/x-raw`.
    - `gst_bayer2rgb_get_unit_size()` computes frame size for sink/src caps.
  - Processing path:
    - Horizontal split/upsample helpers (`gst_bayer2rgb8_split_and_upsample_horiz`, `gst_bayer2rgb16_split_and_upsample_horiz`).
    - Main loop in `gst_bayer2rgb_process()` uses rolling temp lines and ORC kernels (`bayer_orc_*`, `bayer16_orc_*`) for interpolation/merge/reorder.
    - `gst_bayer2rgb_transform()` maps buffers/frames and invokes process.
- **Dependencies:** GStreamer core/base/video APIs, GLib alloc/utilities, ORC-generated kernels via `gstbayerorc.h`.
- **Integration role:** Core compute element in this plugin; owns caps negotiation plus pixel conversion execution.
- **Risks/edge cases:**
  - `transform()` returns `GST_FLOW_OK` even on map failure (logs warning and skips), potentially hiding repeated data-path failures.
  - `plugin_init`/caps parsing assume exact Bayer format naming conventions; unexpected strings fail negotiation.
  - `get_unit_size()` relies on element state (`bpp`) that may not yet reflect final negotiated caps in all negotiation orders.
  - Manual temp-buffer and pointer arithmetic are performance-focused but fragile if assumptions on width/stride/layout drift.
- **Study notes:** Read in this order: caps parsing (`set_caps`) -> format/offset selection -> `gst_bayer2rgb_process()` merge-function dispatch -> ORC function contracts.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstbayerelements.h`

- **Purpose:** Shared declaration header for Bayer element registration symbols.
- **Important symbols/configuration:**
  - `GST_ELEMENT_REGISTER_DECLARE (bayer2rgb);`
  - `GST_ELEMENT_REGISTER_DECLARE (rgb2bayer);`
- **Dependencies:** `gst/gst.h`, optional `config.h`.
- **Integration role:** Connects plugin entry (`gstbayer.c`) with per-element registration definitions in implementation units.
- **Risks/edge cases:** Minimal; risk is mostly mismatch if declaration and defining translation units diverge.
- **Study notes:** Useful as a map of module-level element inventory.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstbayerorc-dist.c`

- **Purpose:** Auto-generated ORC C output implementing SIMD-friendly kernels (plus scalar fallbacks) used by Bayer conversion.
- **Important symbols/configuration:**
  - Declares and defines a large set of kernels:
    - Horizontal upsampling (`bayer_orc_horiz_upsample*`, `bayer16_orc_horiz_upsample_*`)
    - Merge/interpolation kernels for channel order variants (`*_merge_bg_*`, `*_merge_gr_*`)
    - Reorder/bit-depth conversion (`bayer16to16_orc_reorder`, `bayer16to8_orc_reorder`, `bayer8to16_orc_reorder`)
  - `#ifdef DISABLE_ORC`: scalar C path; otherwise ORC runtime JIT path with `OrcProgram`, `OrcExecutor`, `OrcOnce`.
  - Includes local integer/union typedef layer (`orc_union16/32/64`) and helper macros (`ORC_SWAP_*`, clamp macros).
- **Dependencies:** GLib and ORC runtime (`orc/orc.h`) unless ORC-disabled build path is used.
- **Integration role:** Performance backend called from `gstbayer2rgb.c`; encapsulates pixel math kernels so main element code stays at pipeline/control level.
- **Risks/edge cases:**
  - Generated file is large and hard to safely hand-edit; regeneration from `.orc` source should be preferred.
  - Behavior depends on ORC availability and runtime codegen; scalar fallback and JIT paths must stay functionally aligned.
  - Architecture/compiler-specific conditionals (e.g., Apple/GCC/i386 volatile workarounds) indicate portability-sensitive areas.
- **Study notes:** Treat this as generated artifact; inspect function signatures and high-level kernel intent, not line-by-line maintenance unless debugging a specific kernel.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstbayerorc-dist.h`

- **Purpose:** Auto-generated public header for ORC kernel function prototypes used by Bayer conversion code.
- **Important symbols/configuration:**
  - Exposes all ORC kernel APIs declared/implemented in `gstbayerorc-dist.c`.
  - Provides ORC integer typedefs/unions and visibility/restrict macros.
  - C++ compatibility via `extern "C"`.
- **Dependencies:** `glib.h`; optional standard integer headers based on compiler/platform.
- **Integration role:** Compile-time interface boundary between element logic (`gstbayer2rgb.c`) and generated ORC implementation.
- **Risks/edge cases:** Signature drift risk if `.c`/`.h` generation gets out of sync or if downstream code assumes different argument types/stride semantics.
- **Study notes:** Use as the authoritative API list for available Bayer ORC kernels; pair each call site in `gstbayer2rgb.c` with its prototype here.

