# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/goom_config_param.h

Source group: `group-024987-22eaf87b98a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/goom/README`
- **Purpose:** provenance/integration note for GOOM inside GStreamer.
- **Key symbols/config:** says plugin is based on `goom2k4`; CPU detection moved toward Orc/GStreamer arch ifdefs.
- **Dependencies:** upstream GOOM codebase, GStreamer build/runtime.
- **Integration role:** explains why this tree differs from upstream.
- **Risks:** explicitly lists stale files (`filters_mmx.s`, `goomsl*`, `surf3d.s`) as currently unused; maintenance drift risk.
- **Study notes:** trust this file when deciding what legacy code can be ignored.

### `.../config_param.c`
- **Purpose:** parameter initialization/helpers for plugin UI/runtime control.
- **Key symbols/config:** `goom_secure_*`, `goom_plugin_parameters`, `goom_set_str_param_value`, `goom_set_list_param_value`.
- **Dependencies:** `PluginParam`/macros from `goom_config_param.h`; libc alloc/string.
- **Integration role:** all FX wrappers use these helpers for safe defaults and parameter exposure.
- **Risks:** only param pointer arrays are freed; string/list heap members rely on callers/lifecycle discipline.
- **Study notes:** macro aliases (`secure_param` etc.) are central to understanding call sites.

### `.../convolve_fx.c`
- **Purpose:** post-processing visual FX wrapper (“Bright Flash”/motif brightness effect).
- **Key symbols/config:** `ConvData`, `compute_tables`, `convolve_apply`, `DRAW_MOTIF` (currently undefined).
- **Dependencies:** `goom_fx.h`, `goom_plugin_info.h`, `goom_config.h`, motif headers, optional MMX asm.
- **Integration role:** registered as `convolve_fx`; invoked at end of `goom_update`.
- **Risks:** with `DRAW_MOTIF` off, it mostly copies `src->dest`; effect logic partly dormant; inline asm path is architecture-fragile.
- **Study notes:** runtime still updates factor/visibility params even when rendering path is bypassed.

### `.../drawmethods.c`
- **Purpose:** low-level line rasterizer with additive blending.
- **Key symbols/config:** `DRAWMETHOD_PLUS`, `draw_line(...)`.
- **Dependencies:** `Pixel` layout from `goom_graphic.h` via header.
- **Integration role:** assigned into `PluginInfo.methods.draw_line`, used by lines/stars effects.
- **Risks:** clipping is coarse (early out if endpoints out of bounds), so partially visible lines are dropped.
- **Study notes:** fixed-point incremental stepping; historical commented clipping code shows intended but disabled behavior.

### `.../drawmethods.h`
- **Purpose:** declaration boundary for line drawing backend.
- **Key symbols/config:** `draw_line` prototype.
- **Dependencies:** `goom_config.h`, `goom_graphic.h`.
- **Integration role:** abstraction point for C/MMX draw-line implementations.
- **Risks:** none beyond tight coupling to `Pixel` ABI.
- **Study notes:** small but critical for method injection.

### `.../filters.c`
- **Purpose:** core zoom/displacement filter implementation and zoom FX wrapper state machine.
- **Key symbols/config:** `ZoomFilterFXWrapperData`, `zoomFilterFastRGB`, `makeZoomBufferStripe`, `c_zoom`, `generatePrecalCoef`.
- **Dependencies:** filter/graphic/tool/plugin headers, math, random source, `goomInfo->methods.zoom_filter`.
- **Integration role:** main image warp stage in `goom_update`; drives transitions between displacement maps.
- **Risks:** heavy manual memory/alignment and stateful interlace logic (`interlace_start`) make resize/reinit bugs likely; commented legacy code indicates historical complexity.
- **Study notes:** wrapper `apply` is intentionally empty; production path is direct call to `zoomFilterFastRGB`.

### `.../filters_mmx.s`
- **Purpose:** legacy hand-written MMX zoom filter assembly.
- **Key symbols/config:** global `mmx_zoom`, external state symbols (`brutS`, `brutD`, `buffratio`, etc.).
- **Dependencies:** x86/MMX ABI assumptions, global C symbols.
- **Integration role:** effectively historical; README marks it unused.
- **Risks:** appears stale/incomplete relative to current C paths; very high portability/maintainability risk.
- **Study notes:** treat as archival reference, not active execution path.

### `.../flying_stars_fx.c`
- **Purpose:** particle system FX (fireworks/rain/fountain modes).
- **Key symbols/config:** `FSData`, `Star`, `addABomb`, `fs_sound_event_occured`, `fs_apply`.
- **Dependencies:** math tables (`sin256/cos256`), random, draw-line method, sound metrics.
- **Integration role:** `star_fx` layer rendered after tentacles in core loop.
- **Risks:** `maxStars` reused as both allocation cap and user limit; parameter labels (“Particules”) and min/max semantics are somewhat confusing.
- **Study notes:** dead-particle compaction by swap-with-last keeps updates O(n).

### `.../goom.h`
- **Purpose:** public GOOM core API.
- **Key symbols/config:** `goom_init`, `goom_set_resolution`, `goom_update`, `goom_set_screenbuffer`, `goom_close`, `NB_FX`.
- **Dependencies:** `PluginInfo` and config headers.
- **Integration role:** used by `gstgoom.c` as the bridge between GStreamer and visualization core.
- **Risks:** API exposes raw pointers/buffers; caller must honor ownership and lifecycle.
- **Study notes:** `forceMode` contract documented here, implemented in `goom_core.c`.

### `.../goom_config.h`
- **Purpose:** compile-time platform/config flags.
- **Key symbols/config:** byte-order color selection, channel index macros (`BLEU/VERT/ROUGE/ALPHA`), `HAVE_MMX`.
- **Dependencies:** GLib byte-order macros, build defines.
- **Integration role:** drives `Pixel` channel interpretation and optional MMX code.
- **Risks:** hardcoded `#if 1` channel mapping can hide intended alternate layouts.
- **Study notes:** this header is foundational for all color math correctness.

### `.../goom_config_param.h`
- **Purpose:** parameter model definitions and helper API.
- **Key symbols/config:** `PluginParam`, `PluginParameters`, `ParamType`, macros `IVAL/FVAL/...`, alias macros (`secure_*`).
- **Dependencies:** stdlib only.
- **Integration role:** shared contract between FX internals and potential GUI/control surfaces.
- **Risks:** union-based typing requires strict `type` discipline; misuse yields silent corruption.
- **Study notes:** alias macros explain older call style in code.

### `.../goom_core.c`
- **Purpose:** main visualization engine orchestration (`goom_update`).
- **Key symbols/config:** buffer init/swap, effect registration, state machine for zoom modes/lines/IFS, `choose_a_goom_line`.
- **Dependencies:** almost all subsystem modules (`filters`, `lines`, `ifs`, `tentacle3d`, `sound_tester`, FX wrappers).
- **Integration role:** central frame pipeline from audio samples to output pixels.
- **Risks:** very large, stateful function with many magic constants and random branches; high regression risk when modifying behavior.
- **Study notes:** understand update order: sound eval -> zoom/IFS/points -> tentacles/stars -> scope lines -> convolve output.

### `.../goom_filters.h`
- **Purpose:** zoom filter data contract and public filter function declarations.
- **Key symbols/config:** `ZoomFilterData`, mode constants (`NORMAL_MODE`..`SPEEDWAY_MODE`), `zoomFilterFastRGB`.
- **Dependencies:** typedefs/visualfx/graphic headers.
- **Integration role:** shared interface between core logic and filter implementation.
- **Risks:** comments/documentation are legacy and partially French; semantics require reading implementation.
- **Study notes:** mode IDs are used directly by random mode selection in core.

### `.../goom_fx.h`
- **Purpose:** declarations for selected FX creators and fallback zoom C routine.
- **Key symbols/config:** `convolve_create`, `flying_star_create`, `zoom_filter_c`.
- **Dependencies:** visual FX and plugin info types.
- **Integration role:** lets core and filter modules register/call FX consistently.
- **Risks:** limited surface; drift if additional FX creators aren’t declared here.
- **Study notes:** `zoom_filter_c` is used via function-pointer backend in plugin info methods.

### `.../goom_graphic.h`
- **Purpose:** pixel/color primitives and channel/offset macros.
- **Key symbols/config:** `Color`, `Pixel` union (BGRA vs ARGB), `*_OFFSET`/`*_CHANNEL`.
- **Dependencies:** `goom_config.h` byte-order/channel config.
- **Integration role:** ABI for every rendering/filter routine.
- **Risks:** union/endianness assumptions are low-level and error-prone across platforms.
- **Study notes:** many routines manipulate `Pixel.val` directly, so offsets must stay coherent.

### `.../goom_plugin_info.h`
- **Purpose:** central runtime state struct definition (`PluginInfo`) and related types.
- **Key symbols/config:** `SoundInfo`, `GoomState`, update internals, method function pointers.
- **Dependencies:** nearly all core headers.
- **Integration role:** shared state bus connecting core loop, FX modules, sound analyzer, and rendering backends.
- **Risks:** huge mutable struct with mixed public/private fields; tight coupling across files.
- **Study notes:** `methods.draw_line` and `methods.zoom_filter` are key indirection points for C/MMX switching.

### `.../goom_tools.c`
- **Purpose:** random buffer initialization/update.
- **Key symbols/config:** `goom_random_init`, `goom_random_update_array`, `goom_random_free`.
- **Dependencies:** stdlib RNG.
- **Integration role:** supplies fast pseudo-random values for FX/state variation.
- **Risks:** global `srand` side effect and non-thread-safe `rand` usage.
- **Study notes:** array-based RNG is consumed via inline helpers in header.

### `.../goom_tools.h`
- **Purpose:** RNG wrapper type and inline accessors.
- **Key symbols/config:** `GOOM_NB_RAND`, `GoomRandom`, `goom_random`, `goom_irand`.
- **Dependencies:** `goom_config.h`.
- **Integration role:** ubiquitous random API across visual modules.
- **Risks:** `goom_irand(..., i)` undefined behavior for `i==0`; callers must guard.
- **Study notes:** `unsigned short pos` wrap-around is intentional ring behavior.

### `.../goom_typedefs.h`
- **Purpose:** forward declarations to break circular header deps.
- **Key symbols/config:** typedefs for `PluginInfo`, `SoundInfo`, `GMLine`, `ZoomFilterData`, `VisualFX`.
- **Dependencies:** none.
- **Integration role:** lightweight include in many headers.
- **Risks:** minimal.
- **Study notes:** useful map of principal object model.

### `.../goom_visual_fx.h`
- **Purpose:** generic visual FX interface.
- **Key symbols/config:** `struct _VISUAL_FX` with `init/free/apply`, `fx_data`, `params`.
- **Dependencies:** config-param, graphic, typedef headers.
- **Integration role:** polymorphic FX registration/execution in core.
- **Risks:** function-pointer API requires strict lifecycle discipline.
- **Study notes:** every FX module follows this wrapper pattern.

### `.../goomsl_lex.l`
- **Purpose:** lexer for GOOMSL scripting language.
- **Key symbols/config:** token rules, comment/string states, literal/type tokens.
- **Dependencies:** `goomsl` parser/private headers and yacc token definitions.
- **Integration role:** compiles scripts to internal representation (legacy subsystem).
- **Risks:** fixed `string[1024]` buffer; overflow risk if lexer receives long strings.
- **Study notes:** README indicates `goomsl*` currently unused in this plugin build.

### `.../goomsl_yacc.y`
- **Purpose:** parser/codegen for GOOMSL, including AST construction and instruction emission.
- **Key symbols/config:** many `new_*`/`commit_*` routines, struct layout prep (`gsl_prepare_struct`), grammar for declarations/control flow/calls.
- **Dependencies:** GLib, goom hash/heap/instr internals via `goomsl_private.h`.
- **Integration role:** dynamic scripting/compiler path for GOOM runtime logic.
- **Risks:** very large monolithic parser actions with manual memory management and many `g_assert_not_reached` abort paths.
- **Study notes:** treat as separate subsystem; likely dormant in current gst-goom path.

### `.../graphic.c`
- **Purpose:** color constant definitions.
- **Key symbols/config:** `BLACK`, `WHITE`, `RED`, `GREEN`, `BLUE`, `YELLOW`, `ORANGE`, `VIOLET`.
- **Dependencies:** `goom_graphic.h`.
- **Integration role:** shared palette values for point/line effects.
- **Risks:** none significant.
- **Study notes:** channel semantics depend on `Color` struct (`r,v,b` naming).

### `.../gstgoom.c`
- **Purpose:** GStreamer element implementation (`goom` audio visualizer).
- **Key symbols/config:** pad templates, `gst_goom_setup`, `gst_goom_render`, plugin registration macros.
- **Dependencies:** GStreamer core/pbutils + GOOM core API (`goom.h`).
- **Integration role:** marshals audio buffers into `gint16[2][512]`, gets frame pointer from `goom_update`, exposes as video frame.
- **Risks:** writes `video->data[0]` directly from GOOM pointer (ownership/lifetime assumptions tied to audio-visualizer framework behavior).
- **Study notes:** mono input duplicated to both channels before GOOM processing.

### `.../gstgoom.h`
- **Purpose:** GObject type declarations for gst-goom element.
- **Key symbols/config:** `GstGoom` struct fields (`channels`, `width`, `height`, `plugin`), type macros, `GOOM_SAMPLES`.
- **Dependencies:** `gstaudiovisualizer.h`, `goom.h`.
- **Integration role:** class/instance ABI for plugin module.
- **Risks:** minimal.
- **Study notes:** plugin state is compact; core complexity remains in `PluginInfo`.

### `.../ifs.c`
- **Purpose:** IFS fractal visual effect adapted into GOOM VisualFX.
- **Key symbols/config:** `FRACTAL`, `SIMI`, `IfsData`, `init_ifs`, `draw_ifs`, `ifs_update`, wrapper creators.
- **Dependencies:** math, random, optional MMX helpers, plugin update increment.
- **Integration role:** optional layer toggled by core state machine (`ifs_fx.apply` when `ifs_incr>0`).
- **Risks:** many static locals in `ifs_update` imply shared mutable state; potential non-reentrant behavior.
- **Study notes:** interpolates between random similitude sets for morphing fractals.

### `.../ifs.h`
- **Purpose:** IFS wrapper declaration header.
- **Key symbols/config:** `ifs_visualfx_create`.
- **Dependencies:** core type headers.
- **Integration role:** exposes IFS as pluggable `VisualFX`.
- **Risks:** comments contain stale standalone API snippets (disabled).
- **Study notes:** only the wrapper creator is active API now.

### `.../lines.c`
- **Purpose:** animated oscilloscope line geometry/color transitions.
- **Key symbols/config:** `goom_lines_*` lifecycle and draw functions, `genline`, `lightencolor`, `getcouleur`.
- **Dependencies:** math, random, `drawmethods`, plugin method dispatch.
- **Integration role:** `goom_core` uses two `GMLine` instances to render scope overlays from audio samples.
- **Risks:** heuristic smoothing and color/power dynamics rely on magic constants; behavior-sensitive to small changes.
- **Study notes:** line shape transitions are done by moving current points toward target `points2`.

### `.../lines.h`
- **Purpose:** data structures/constants/API for line subsystem.
- **Key symbols/config:** `GMUnitPointer`, `GMLine`, geometry IDs (`GML_*`), color mode IDs.
- **Dependencies:** typedefs/graphic/config.
- **Integration role:** consumed by core and line implementation.
- **Risks:** field-level mutability exposed publicly.
- **Study notes:** comments clarify expected meaning of line mode parameters.

### `.../mathtools.c`
- **Purpose:** precomputed trig lookup tables.
- **Key symbols/config:** `sin256[256]`, `cos256[256]`.
- **Dependencies:** `mathtools.h`.
- **Integration role:** used by particle/tentacle-like effects for cheap trig.
- **Risks:** table correctness is fixed; negligible runtime risk.
- **Study notes:** avoids per-particle `sin/cos` calls in hot loops.

### `.../mathtools.h`
- **Purpose:** math utility macros and trig table declarations.
- **Key symbols/config:** `F2I`, `SINCOS`, endian helpers for old fixed-point trick.
- **Dependencies:** GLib.
- **Integration role:** shared micro-optimizations for FX math.
- **Risks:** some optimization paths disabled/commented; historical baggage can confuse.
- **Study notes:** current `F2I` is simple cast, not magic-number conversion.

### `.../meson.build`
- **Purpose:** build manifest for gst-goom plugin.
- **Key symbols/config:** `goom_sources`, `goom_headers`, plugin docs map, `library('gstgoom', ...)`, `get_option('goom')`.
- **Dependencies:** GStreamer deps + `libm`.
- **Integration role:** defines exactly which files are compiled; governs active vs dead code.
- **Risks:** unused legacy files present in tree but excluded can drift silently.
- **Study notes:** `mmx.c`/`goomsl*` are not listed in `goom_sources` here.

### `.../mmx.c`
- **Purpose:** optional MMX-optimized implementations (`zoom_filter_mmx`, `draw_line_mmx`) plus CPU feature query.
- **Key symbols/config:** `mmx_supported`, macros around MMX instructions, `#ifdef HAVE_MMX`.
- **Dependencies:** `mmx.h`, `goom_graphic.h`, compile-time MMX flags.
- **Integration role:** potential backend for function-pointer methods when enabled elsewhere.
- **Risks:** x86-specific inline asm and ABI assumptions; portability and maintenance risk.
- **Study notes:** appears outside current Meson source list, so likely inactive in this build.

### `.../mmx.h`
- **Purpose:** MMX instruction macro layer and CPU capability detection.
- **Key symbols/config:** `mmx_t`, `mm_support`, instruction helper macros (`movq_*`, `padd*`, `emms`, etc.), optimized function prototypes.
- **Dependencies:** compiler inline asm support, x86 CPUID conventions.
- **Integration role:** low-level foundation for MMX codepaths in legacy GOOM modules.
- **Risks:** architecture/compiler fragility; very hard to validate across modern toolchains.
- **Study notes:** heavy macro metaprogramming; read alongside generated asm behavior, not as generic C code.

