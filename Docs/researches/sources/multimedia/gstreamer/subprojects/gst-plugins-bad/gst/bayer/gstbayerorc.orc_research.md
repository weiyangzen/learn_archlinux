# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstbayerorc.orc

Source group: `group-024438-91b3b88677bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [gstbayerorc.orc](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstbayerorc.orc)
- **Purpose:** ORC DSL kernels for Bayer processing hot paths: horizontal upsampling, channel merge into packed RGB(A)/BGR(A) layouts, and 8/16-bit reorder/bit-depth conversion helpers.
- **Important symbols/configuration:**  
  `bayer_orc_horiz_upsample*`, `bayer_orc_merge_{bg,gr}_{bgra,abgr,rgba,argb}`, `bayer16_orc_*` equivalents, `bayer16to16_orc_reorder`, `bayer16to8_orc_reorder`, `bayer8to16_orc_reorder`.  
  Uses `avgub/avguw`, `mergebw/mergewl/mergelq`, mask/or patterns to place green/high-low words correctly per pixel format.
- **Dependencies:** ORC toolchain (`orcc`) to generate C/header; runtime ORC dependency in plugin build.
- **Integration role:** Generated code is compiled into the `gstbayer` plugin and used by Bayer conversion elements (notably the Bayer-to-RGB path) for SIMD-friendly execution.
- **Risks:**  
  Format-specific kernels are easy to misuse (wrong pattern => channel swap artifacts).  
  Endianness-sensitive 16-bit paths (`_le/_be`, masks) are fragile.  
  ORC/dist fallback divergence can cause behavior/perf mismatch across environments.
- **Study notes:** Compare generated `gstbayerorc.c` with call sites to map each kernel to exact caps/format branches; verify 16-bit source type declarations and packing assumptions in callers.

### [gstrgb2bayer.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstrgb2bayer.c)
- **Purpose:** `rgb2bayer` GStreamer `GstBaseTransform` element converting `video/x-raw` ARGB into `video/x-bayer` (8/10/12/14/16-bit, LE/BE, multiple Bayer mosaics).
- **Important symbols/configuration:**  
  Pad templates: sink fixed to `ARGB`; src exposes Bayer formats via `BAYER_CAPS_*` macros.  
  Core methods: `transform_caps`, `get_unit_size`, `set_caps`, `transform`.  
  State fields set in `set_caps`: `width`, `height`, `format` enum, `bpp`, `bigendian`.  
  `bayer_scale_and_swap()` performs bit expansion and host/endian swap for >8-bit output.
- **Dependencies:** GStreamer core/base/video APIs (`GstBaseTransform`, `GstVideoInfo`, `GstVideoFrame`, caps utilities); local header/enum definitions.
- **Integration role:** Producer-side converter feeding Bayer-consuming elements/devices in pipelines; complements Bayer decoding elements in the same plugin.
- **Risks:**  
  `gst_buffer_map(outbuf, ..., GST_MAP_READ)` then writes to `map.data`; mapping flag appears inconsistent with write behavior.  
  Buffer-size math rounds Bayer stride with `GST_ROUND_UP_4(width)`, so assumptions must match downstream consumers.  
  Input support is currently only `ARGB` despite commented broader formats.
- **Study notes:** Validate write-map semantics against current GStreamer API expectations; add tests for each Bayer pattern/bit depth/endian and odd-width frames.

### [gstrgb2bayer.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/gstrgb2bayer.h)
- **Purpose:** Public/private type declarations and format enum for the `rgb2bayer` element.
- **Important symbols/configuration:**  
  GObject type/check macros, `GstRGB2Bayer` struct state (`info`, `width`, `height`, `format`, `bpp`, `bigendian`), Bayer order enum values (`BGGR`, `GBRG`, `GRBG`, `RGGB`).
- **Dependencies:** GStreamer base/video headers; consumed by `gstrgb2bayer.c` and element registration code.
- **Integration role:** Defines ABI/struct contract for the transform instance and class within the plugin.
- **Risks:** Macro typo risk: `GST_IS_RGB_2_BAYER_CLASS(obj)` references `klass` in body, which is inconsistent and can break if macro is used.
- **Study notes:** Confirm whether this macro is referenced anywhere; if unused, issue is latent but should still be corrected for maintainability.

### [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/bayer/meson.build)
- **Purpose:** Build definition for the `gstbayer` plugin and ORC code generation/fallback.
- **Important symbols/configuration:**  
  `bayer_sources`, `bayer_headers`, `plugin_sources` doc aggregation.  
  Feature gate: `get_option('bayer').disabled()`.  
  ORC path: generate `gstbayerorc.{c,h}` via `orcc` when available, else copy `-dist` pre-generated files.  
  Final target: shared library `gstbayer` with deps `[gstbase_dep, gstvideo_dep, orc_dep]`.
- **Dependencies:** Meson, ORC compiler/runtime, GStreamer base/video development deps.
- **Integration role:** Produces installable plugin artifact and ensures deterministic fallback when ORC compiler is absent.
- **Risks:** ORC-generated vs `-dist` sources can drift if regeneration discipline is weak; feature option may silently skip plugin in builds.
- **Study notes:** Check CI matrix covers both `have_orcc=true/false`; verify `-dist` files are refreshed when `.orc` changes.

