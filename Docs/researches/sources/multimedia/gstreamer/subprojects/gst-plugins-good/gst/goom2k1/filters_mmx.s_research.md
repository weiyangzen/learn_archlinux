# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/filters_mmx.s

Source group: `group-024989-b7effc16fd18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/README`
- **Purpose:** Minimal provenance/licensing note for the GOOM visualization code used by the plugin.
- **Important symbols/configuration:** No code symbols; references original GOOM homepage and LGPL licensing.
- **Dependencies:** Historical upstream project (`ios.free.fr`) and LGPL terms.
- **Integration role:** Documents origin of algorithmic code now embedded in `gst-plugins-good`.
- **Risks:** Link is legacy and likely stale; no technical build/runtime guidance here.
- **Study notes:** Treat as attribution context, not implementation documentation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/filters.c`
- **Purpose:** Core pixel-warp/zoom engine and point drawing for the visualization; computes transformed sampling and writes next frame.
- **Important symbols/configuration:** `ZoomFilterData`, `zoomFilterNew`, `zoomFilterSetResolution`, `zoomFilterFastRGB`, `calculatePXandPY`, `pointFilter`; effect modes (`WAVE_MODE`, `WATER_MODE`, `CRYSTAL_BALL_MODE`, `AMULETTE_MODE`, `SCRUNCH_MODE`); `EFFECT_DISTORS` changes with ASM usage.
- **Dependencies:** `filters.h`, `graphic.h`, `goom_tools.h`, `goom_core.h`, `math.h`; optional ASM globals/functions (`mmx_zoom`, `ppc_zoom*`) behind `USE_ASM`.
- **Integration role:** Called by `goom_core.c` once per update; updates interpolation tables when parameters change, then renders via C or architecture-specific ASM path.
- **Risks:** Big-endian `getPixelRGB_` path appears suspicious (channel assignment inconsistency); interpolation/index math is performance-tuned and boundary-sensitive; global/static state (`sintable`, ASM globals) is not thread-isolated per instance; latent ASM branch uses `resx/resy` identifiers not visible in this file (likely dead in this build due `-UUSE_ASM`).
- **Study notes:** Main behavior lives in `calculatePXandPY` and coefficient generation loop; understanding `vitesse`, `pertedec`, `sqrtperte`, and plane/noise effects is key.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/filters.h`
- **Purpose:** Public interface and state struct for zoom/point filters.
- **Important symbols/configuration:** Mode constants (`NORMAL_MODE`..`WATER_MODE`), `struct ZoomFilterData` fields controlling warp physics and interpolation buffers, function prototypes (`zoomFilterNew`, `zoomFilterDestroy`, `zoomFilterFastRGB`, `pointFilter`), `SIN_*` constants (legacy/commented feature).
- **Dependencies:** `glib.h`, `graphic.h`, `goom_core.h`.
- **Integration role:** Shared contract between GOOM core and filter implementation.
- **Risks:** Tight coupling via large mutable struct; no encapsulation barrier for parameter invariants.
- **Study notes:** Use this as the map of tunable effect state consumed throughout `goom_core.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/filters_mmx.s`
- **Purpose:** Hand-written x86 MMX implementation of the zoom/interpolation inner loop.
- **Important symbols/configuration:** Exported `mmx_zoom`; externs `coeffs`, `expix1`, `expix2`, `mmx_zoom_size`, `zoom_width`; uses packed byte/word ops (`punpck*`, `pmullw`, `paddw`, `packuswb`).
- **Dependencies:** C-side globals prepared by `filters.c` ASM path.
- **Integration role:** Optional acceleration backend replacing C pixel loop.
- **Risks:** Architecture/ABI fragility, inline assembly maintenance burden, no safety checks, and likely inactive in current Meson config (`-UMMX -UUSE_ASM`).
- **Study notes:** Useful mainly for historical optimization understanding; not primary path in current build setup.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/goom_core.c`
- **Purpose:** Main visualization state machine; ingests audio samples, updates effect parameters, renders frame, and swaps buffers.
- **Important symbols/configuration:** `goom_init`, `goom_set_resolution`, `goom_update`, `goom_close`, `STOP_SPEED`; runtime controls `speedvar`, `lockvar`, `goomlimit`, `lineMode`, `agoom`; calls `pointFilter`, `zoomFilterFastRGB`, `goom_lines`.
- **Dependencies:** `goom_tools.h` RNG macros, `filters.h`, `lines.h`, libc memory functions.
- **Integration role:** Central algorithm layer used by GStreamer wrapper (`gstgoom.c`) for each audio block.
- **Risks:** Heuristic-heavy random state transitions can be hard to reason about; one direct `rand()` call bypasses `iRAND`; many magic numbers; parameter mutation logic is complex and regression-prone.
- **Study notes:** Read in order: audio energy extraction -> motion/“goom” trigger -> mode/parameter mutation -> zoom render -> optional line overlay -> buffer swap.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/goom_core.h`
- **Purpose:** Defines `GoomData` instance state and lifecycle/update API.
- **Important symbols/configuration:** `GoomData` holds frame buffers, dimensions, cycle counters, effect-control fields, RNG table, and `ZoomFilterData *zfd`; API: `goom_init`, `goom_set_resolution`, `goom_update`, `goom_close`.
- **Dependencies:** `glib.h`; forward declaration of `ZoomFilterData`.
- **Integration role:** Shared state object between plugin wrapper and algorithm modules.
- **Risks:** Large mutable struct makes accidental cross-module coupling easy.
- **Study notes:** This struct is the boundary for per-instance memory ownership and lifetime.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/goom_tools.h`
- **Purpose:** RNG helper macros and random-table buffering.
- **Important symbols/configuration:** `NB_RAND`, `RAND_INIT`, `RAND`, `RAND_CLOSE`, `iRAND`.
- **Dependencies:** Uses `srand/rand` and GLib allocation (`g_malloc/g_free`) via caller includes.
- **Integration role:** Provides fast deterministic-ish pseudo-random access pattern for effect jitter.
- **Risks:** Macro side effects, modulo bias in `iRAND`, global `srand/rand` interaction, undefined behavior if `iRAND(...,0)` ever occurs.
- **Study notes:** `GoomData.rand_tab/rand_pos` is required initialization before any `RAND()` usage.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/graphic.c`
- **Purpose:** Defines constant palette colors used by the renderer.
- **Important symbols/configuration:** `BLACK`, `WHITE`, `RED`, `GREEN`, `BLUE`, `YELLOW`, `ORANGE`, `VIOLET`.
- **Dependencies:** `graphic.h`.
- **Integration role:** Shared visual constants for point and line drawing.
- **Risks:** None significant; static constants only.
- **Study notes:** Color channel semantics are `r,v,b` (`v` = green component naming legacy).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/graphic.h`
- **Purpose:** Basic graphics type definitions and color extern declarations.
- **Important symbols/configuration:** `typedef unsigned int Uint;`, `Color { unsigned short r,v,b; }`, extern palette constants.
- **Dependencies:** `glib.h` for portability expectations.
- **Integration role:** Common header for pixel helpers and drawing routines.
- **Risks:** `unsigned short` channels are wider than 8-bit packed output paths; implicit truncation assumptions in write routines.
- **Study notes:** Track endianness/pixel packing in `filters.c` when mapping `Color` to frame buffers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/gstgoom.c`
- **Purpose:** GStreamer element implementation (`goom2k1`) bridging audio input to GOOM frame generation.
- **Important symbols/configuration:** Pad templates (`audio/x-raw` S16 mono/stereo in, RGB video out via `RGB_ORDER`), class hooks `setup`/`render`, `GOOM2K1_SAMPLES` usage, `GST_PLUGIN_DEFINE`.
- **Dependencies:** GStreamer core/pbutils (`GstAudioVisualizer`), `goom_core.h`.
- **Integration role:** Plugin entrypoint and runtime adapter; converts mapped audio buffer into `[2][512]` sample block and publishes `goom_update` output as video frame data.
- **Risks:** `gst_buffer_map` return value not checked explicitly; `video->data[0]` is pointed directly at internal GOOM buffer (lifetime assumptions rely on visualizer contract).
- **Study notes:** This file is mostly glue; algorithm behavior is in GOOM core/filter modules.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/gstgoom.h`
- **Purpose:** Type declarations/macros for the GStreamer `GstGoom2k1` element.
- **Important symbols/configuration:** `GOOM2K1_SAMPLES`, GObject type/check macros, `GstGoom2k1` struct fields (`channels`, `width`, `height`, `GoomData goomdata`), registration declarations.
- **Dependencies:** `gst/pbutils/gstaudiovisualizer.h`, `goom_core.h`.
- **Integration role:** Public internal header tying GObject class layout to implementation.
- **Risks:** Minimal; mostly standard GObject boilerplate.
- **Study notes:** Confirms per-element embedded `GoomData` instance (no global core singleton).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/lines.c`
- **Purpose:** Optional overlay line effects rendered during “goom” peaks.
- **Important symbols/configuration:** `lighten`, `goom_lines`, IDs `0` (horizontal stereo lines) and `1` (stereo circles), `power`-driven brightness boost.
- **Dependencies:** `lines.h`, `math.h`.
- **Integration role:** Called from `goom_update` when `agoom > 15`; draws directly into current output buffer.
- **Risks:** Direct index writes with no explicit bounds checks depend on formula correctness and input ranges; unsupported ID triggers `g_assert_not_reached`.
- **Study notes:** `ID` selection currently reduced by caller logic (`lineMode / 10`), effectively limiting to two visual variants.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/lines.h`
- **Purpose:** Declaration for line-overlay renderer.
- **Important symbols/configuration:** `goom_lines(GoomData*, gint16 data[2][512], unsigned int ID, unsigned int *p, guint32 power)`.
- **Dependencies:** `glib.h`, `graphic.h`, `goom_core.h`.
- **Integration role:** Small interface layer between GOOM core and line drawing implementation.
- **Risks:** No include guard in shown snippet (can rely on transitive protection but is brittle).
- **Study notes:** Function signature shows it operates in-place on caller-provided pixel buffer.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom2k1/meson.build`
- **Purpose:** Build definition for the `gstgoom2k1` plugin library.
- **Important symbols/configuration:** `goom2k1_args` macro-renames many symbols/constants (namespacing to avoid collisions with other GOOM variants), `filter_args = ['-UMMX', '-UUSE_ASM']` disables ASM path, source/header lists, plugin registration metadata collection.
- **Dependencies:** `gstpbutils_dep`, `gstbase_dep`, `libm`, shared `gst_plugins_good_args`.
- **Integration role:** Produces installable plugin `gstgoom2k1` and integrates docs source mapping into plugin source index.
- **Risks:** Heavy preprocessor renaming can complicate debugging/stack traces; disabled ASM may leave untested dormant code paths.
- **Study notes:** The `-D...` renames are central to coexistence with other GOOM implementations in the same plugin set.

