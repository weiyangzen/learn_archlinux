# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/ppc_zoom_ultimate.h

Source group: `group-024988-c70d0491aa63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/motif_goom1.h`
- **Purpose:** Defines a static `Motif` constant (`CONV_MOTIF1`) as a large 2D intensity/kernel table used by GOOM visual convolution/motif logic.
- **Important symbols/configuration:** `static Motif CONV_MOTIF1`; values are mostly `15` with structured lower-value regions (`0..14`) forming a shape/mask.
- **Dependencies:** Requires `Motif` type definition from other GOOM headers; no functions here.
- **Integration role:** Data asset compiled into plugin; likely selected by rendering/effect code as a precomputed pattern.
- **Risks:** Huge hardcoded table is hard to audit/change; `static` in header duplicates data per translation unit that includes it.
- **Study notes:** Compare with other motif headers to understand pattern variants and selection logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/motif_goom2.h`
- **Purpose:** Second static motif table (`CONV_MOTIF2`) for convolution/pattern effects.
- **Important symbols/configuration:** `static Motif CONV_MOTIF2`; mostly flat `15`s with a different sparse low-value structure than motif 1.
- **Dependencies:** Same `Motif` type dependency.
- **Integration role:** Alternate precomputed pattern for the same rendering path.
- **Risks:** Same header-level large-static duplication and maintainability concerns.
- **Study notes:** Useful to diff against `CONV_MOTIF1` to infer effect diversity and runtime switching behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/plugin_info.c`
- **Purpose:** Initializes/frees central `PluginInfo`, runtime state machines, parameters, visuals list, and CPU-optimized method dispatch.
- **Important symbols/configuration:** `plugin_info_init`, `plugin_info_add_visual`, `plugin_info_free`, `setOptimizedMethods`; sound params (`biggoom_speed_limit_p`, `biggoom_factor_p`), `states[8]`, `zoomFilterData`, `sintable[0xffff]`.
- **Dependencies:** GStreamer (`gst/gst.h`, cpuid helpers), GOOM internals (`goom_plugin_info.h`, `goom_fx.h`, `drawmethods.h`), optional MMX/PPC headers.
- **Integration role:** Core bootstrap for visual engine; wires function pointers (`draw_line`, `zoom_filter`) and aggregates effect parameter sets for UI/control.
- **Risks:** `malloc` results are unchecked; PPC optimized path is effectively disabled (`#if 0`); large trig-table computation at init time; x86 optimization gated to i386 path.
- **Study notes:** This file is key for understanding lifecycle and CPU feature fallback behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/ppc_drawings.h`
- **Purpose:** Declares PowerPC brightness routines (generic, G4, G5).
- **Important symbols/configuration:** `ppc_brightness_generic`, `ppc_brightness_G4`, `ppc_brightness_G5`.
- **Dependencies:** Uses `Pixel` type from GOOM headers.
- **Integration role:** Optional architecture-specific acceleration interface.
- **Risks:** Declaration-only; runtime selection depends on disabled/legacy code paths elsewhere.
- **Study notes:** Pair with `ppc_drawings.s` and `setOptimizedMethods`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/ppc_drawings.s`
- **Purpose:** PowerPC assembly implementations for per-pixel draw/blend macros and brightness kernels (generic + Altivec G4/G5).
- **Important symbols/configuration:** Macros (`DRAWMETHOD_*_MACRO`), exported functions `_DRAWMETHOD_PLUS*`, `_DRAWMETHOD_HALF*`, `_ppc_brightness_generic`, `_ppc_brightness_G4`, `_ppc_brightness_G5`; `_DRAW_LINE_PPC` is stubbed.
- **Dependencies:** PPC ABI, Altivec instructions, static helper vectors (`vectorZERO`, `vectortmpwork`).
- **Integration role:** Low-level fast paths for color ops/brightness in PPC builds.
- **Risks:** `_DRAW_LINE_PPC` not implemented; platform/toolchain-specific syntax (Mach-O style); difficult portability/testing.
- **Study notes:** Brightness code uses packed-channel multiply/shift-saturate behavior; compare against C path for correctness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/ppc_zoom_ultimate.h`
- **Purpose:** Declares PPC zoom filter implementations.
- **Important symbols/configuration:** `ppc_zoom_generic`, `ppc_zoom_G4`.
- **Dependencies:** `Pixel` and shared zoom arguments including `precalCoef[16][16]`.
- **Integration role:** Hook points for PPC-accelerated zoom filter.
- **Risks:** No G5 declaration despite G4 specialization; may reflect incomplete optimization matrix.
- **Study notes:** Signature matches interpolation-style zoom kernels in assembly file.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/ppc_zoom_ultimate.s`
- **Purpose:** PPC assembly for dynamic zoom/interpolation (`_ppc_zoom_generic`, `_ppc_zoom_G4`).
- **Important symbols/configuration:** Uses per-pixel coordinate evolution (`brutS/brutD`, `buffratio`), 4-tap coefficient fetch from `precalCoef`, bounds checks and black fill.
- **Dependencies:** PPC integer math, loop counter register `ctr`, data stream hints (`dst`) in G4 variant.
- **Integration role:** Performance-critical transform stage used by GOOM zoom filter pipeline.
- **Risks:** Assumes specific ABI/register conventions; heavy hand-optimized code is hard to maintain; out-of-range behavior is hardcoded black.
- **Study notes:** G4 version adds cache/prefetch behavior (`dcbz`, `dst`) over generic path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/sound_tester.c`
- **Purpose:** Converts stereo PCM snapshots into normalized sound dynamics and “goom” event metrics.
- **Important symbols/configuration:** `evaluate_sound`; constants `BIG_GOOM_DURATION`, `ACCEL_MULT`, `SPEED_MULT`; adaptive thresholds `goom_limit`/`bigGoomLimit`; GUI feedback updates via `FVAL` and listeners.
- **Dependencies:** `SoundInfo`/param macros from GOOM plugin info/config; `memcpy`.
- **Integration role:** Main audio-analysis stage driving visual responsiveness and trigger events.
- **Risks:** Uses only positive maxima from one channel sample stride (`i += 2`), ignores negative amplitude magnitude; magic constants dominate behavior; assumes listeners are valid callbacks.
- **Study notes:** The 64-cycle control loop is the key adaptive threshold mechanism.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/sound_tester.h`
- **Purpose:** Public declaration for sound analysis function.
- **Important symbols/configuration:** `evaluate_sound(gint16 data[2][512], SoundInfo *sndInfo)`.
- **Dependencies:** `goom_plugin_info.h`, `goom_config.h`.
- **Integration role:** Interface used by update loop/effects to refresh `SoundInfo`.
- **Risks:** Fixed frame size baked into API (`512`).
- **Study notes:** Stable, minimal wrapper header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/surf3d.c`
- **Purpose:** Implements 3D grid/surface allocation, update, transform, and line rendering.
- **Important symbols/configuration:** `grid3d_new/free/draw/update`, `surf3d_rotate`, `surf3d_translate`; uses `Y_ROTATE_V3D`, `TRANSLATE_V3D`, `v3d_to_v2d`.
- **Dependencies:** `surf3d.h`, `goom_plugin_info.h`; draw via `plug->methods.draw_line`.
- **Integration role:** Shared 3D geometry utility used by effects (notably tentacles).
- **Risks:** Per-frame `malloc/free` in `grid3d_draw` (`v2_array`) can be costly; no allocation failure checks; sentinel `-666` visibility convention is implicit.
- **Study notes:** `grid3d_update` includes waveform injection and vertical propagation smoothing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/surf3d.h`
- **Purpose:** Declares 3D surface/grid structures and APIs.
- **Important symbols/configuration:** `surf3d`, `grid3d` structs; high-level grid APIs and lower-level transform/draw functions.
- **Dependencies:** `v3d.h`, `goom_graphic.h`, `goom_typedefs.h`.
- **Integration role:** Core geometry contract for 3D GOOM effects.
- **Risks:** Declares `surf3d_draw` as `int *buf`/`int *back` while other code uses `Pixel *` paths, suggesting legacy mismatch.
- **Study notes:** Header exposes both data and operations; central for effect authors.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/surf3d.s`
- **Purpose:** x86 assembly output version of `surf3d` routines (compiled artifact style).
- **Important symbols/configuration:** Implements `grid3d_new`, `grid3d_update`, `surf3d_draw`, `surf3d_rotate`, `surf3d_translate`; includes MMX ops in `surf3d_draw`.
- **Dependencies:** Old GCC 2.95-style AT&T assembly, x87/MMX.
- **Integration role:** Likely historical/optional precompiled optimized path rather than primary source.
- **Risks:** Divergence risk from `surf3d.c`; very old compiler assumptions; maintainability and portability are poor.
- **Study notes:** Treat as generated/legacy unless build system explicitly assembles it.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/tentacle3d.c`
- **Purpose:** Implements the “3D Tentacles” visual effect as a `VisualFX`.
- **Important symbols/configuration:** `TentacleFXData`; lifecycle wrappers `tentacle_fx_init/apply/free/create`; internals `tentacle_new/free/update`, `pretty_move`, color utilities (`lighten`, `lightencolor`, `evolutecolor`); constants `nbgrid`, `definitionx`, `definitionz`.
- **Dependencies:** `surf3d`, `v3d`, GOOM random/tools/config/plugin interfaces.
- **Integration role:** Consumes sound samples/acceleration and current state (`drawTentacle`) to animate multiple grids with evolving camera motion and color transitions.
- **Risks:** Many magic numbers; unchecked allocations; potential strict-aliasing/endianness assumptions in `lightencolor` via byte-wise reinterpret of `int`.
- **Study notes:** `pretty_move` is the motion-state core (random “happens/lock” bursts + smooth rotational wrapping).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/tentacle3d.h`
- **Purpose:** Public constructor declaration for tentacle FX module.
- **Important symbols/configuration:** `tentacle_fx_create(VisualFX *fx)`.
- **Dependencies:** `goom_visual_fx.h`.
- **Integration role:** Plug-in registration/creation entry point for this effect.
- **Risks:** None beyond module-level dependencies.
- **Study notes:** Small API surface, all behavior in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/v3d.c`
- **Purpose:** Projects 3D vertices to 2D screen coordinates.
- **Important symbols/configuration:** `v3d_to_v2d`; perspective projection with `distance * x/z`, `distance * y/z`; sentinel invalid point `(-666, -666)` when `z <= 2`.
- **Dependencies:** `v3d.h` and `F2I` macro.
- **Integration role:** Fundamental geometry conversion used before 2D line drawing.
- **Risks:** Hardcoded near-plane cutoff and sentinel value convention; no clipping other than near-plane.
- **Study notes:** Equivalent logic also exists as macro `V3D_TO_V2D` in header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/v3d.h`
- **Purpose:** Defines vector types and core 3D transform/projection macros.
- **Important symbols/configuration:** Types `v3d`, `v2d`, `v2g`; macros `V3D_TO_V2D`, `Y_ROTATE_V3D`, `TRANSLATE_V3D`, `MUL_V3D`; function declaration `v3d_to_v2d`.
- **Dependencies:** `mathtools.h`, standard math headers.
- **Integration role:** Shared math substrate across 3D effects.
- **Risks:** Macro-based math can hide side effects if called with non-trivial expressions.
- **Study notes:** Keep coordinate conventions in mind (`y` inverted in screen projection).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/xmmx.c`
- **Purpose:** x86 MMX-extended optimized routines: support check, zoom filter, and line drawing.
- **Important symbols/configuration:** `xmmx_supported`, `zoom_filter_xmmx`, `draw_line_xmmx`; compile gates `HAVE_MMX`; constants for fixed-point/buffer behavior; uses `emms`.
- **Dependencies:** `mmx.h`, `goom_graphic.h`, GOOM config/types, inline asm/MMX intrinsics macros.
- **Integration role:** Fast path selected in `plugin_info.c` when CPUID reports MMX-ext.
- **Risks:** Highly architecture-specific inline asm; fallback correctness depends on C versions; some commented/legacy code paths suggest historical tuning.
- **Study notes:** `zoom_filter_xmmx` fuses motion-vector interpolation + 2x2 pixel weighted blend with precomputed coefficients.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/xmmx.h`
- **Purpose:** Legacy helper header for MMX/XMMX feature detection and instruction macros.
- **Important symbols/configuration:** `mmx_t` union, `mm_support`, `xmmx_ok`, many asm helper macros (`movq_*`, `padd*`, `pmul*`, etc.), optional `XMMX_TRACE`.
- **Dependencies:** GCC inline asm, x86 CPUID/EFLAGS behavior.
- **Integration role:** Provides low-level abstraction used by `xmmx.c` (and potentially other MMX code).
- **Risks:** Very old compiler/assembler assumptions; inline asm constraints can break on modern toolchains/ABIs.
- **Study notes:** `mm_support` includes vendor-specific CPUID logic (Intel/AMD/Cyrix), reflecting late-1990s portability concerns.

