# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/x86-64_macros.inc

Source group: `group-024978-d1001d4738ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/greedy.c`
- **Purpose:** Implements `greedyl` (“Motion Adaptive: Simple Detection”), a lightweight deinterlacer using simple comb detection plus clipping.
- **Key symbols/config:** `GstDeinterlaceMethodGreedyL` with property `max-comb` (`0..255`, default `15`); `fields_required=2`, `latency=1`.
- **Core behavior:** For missing history (`m1==NULL`) falls back to linear interpolation; otherwise uses `deinterlace_line_greedy(...)` with `max_comb`. Copy path is direct `memcpy` of `m0`.
- **Dependencies:** `gstdeinterlacemethod.h`, `tvtime.h` (`deinterlace_line_linear`, `deinterlace_line_greedy`), GObject type/property system.
- **Integration role:** Registers scanline handlers for many packed/planar formats in the `GstDeinterlaceSimpleMethodClass` vtable.
- **Risks/study notes:** Planar U/V functions duplicate Y logic intentionally; quality/runtime tuning is mostly through `max-comb`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/greedyh.asm`
- **Purpose:** High-performance inline-assembly scanline kernel(s) for `greedyh` (packed YUY2/UYVY shown), with MMX-family SIMD paths via macros.
- **Key symbols/config:** Uses macro-selected opcodes (`V_PAVGB`, `V_PMAXUB`, `V_PMINUB`, `V_MOVNTQ`), local masks (`YMask`, `UVMask`, `ShiftMask`), and runtime params (`max_comb`, `motion_threshold`, `motion_sense`).
- **Core behavior:** Chooses between current/previous weave pixels by comb metric, clips against `[L1,L3] ± MaxComb`, then motion-blends weave vs bob (luma-biased).
- **Dependencies:** `x86-64_macros.inc` register/ISA abstraction; C fallback hooks `C_FUNCT_YUY2`/`C_FUNCT_UYVY`.
- **Integration role:** Included multiple times from `greedyh.c` with different SIMD defines to produce MMXEXT/3DNOW/MMX variants.
- **Risks/study notes:** Width fallback guard exists but no early return in shown code after calling C fallback; inline asm correctness is sensitive to constraints/clobbers and old x86 assumptions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/greedyh.c`
- **Purpose:** Implements `greedyh` (“Motion Adaptive: Advanced Detection”) with C scanline logic plus optional x86 asm acceleration.
- **Key symbols/config:** `GstDeinterlaceMethodGreedyH` properties: `max-comb` (default `5`), `motion-threshold` (`25`), `motion-sense` (`30`); `fields_required=4`, `latency=1`.
- **Core behavior:** Per-pixel adaptive weave/bob decision with diagonal smoothing, clipping, and luma motion compensation; separate handlers for AYUV/YUY2/UYVY/planar Y+UV.
- **Dependencies:** `greedyhmacros.h`, optional `greedyh.asm`, `plugins.h`, GStreamer video frame APIs, CPUID helpers.
- **Integration role:** Frame-level driver (`deinterlace_frame_di_greedyh_plane`) handles history/field order/alternate interlace mode and dispatches format-specific scanline funcs; linear method used as insufficient-history fallback.
- **Risks/study notes:** Snippet shows suspicious identifier typos (`cpuid__3dnow`) and strict assumptions around history indices/field flags; packed vs planar luma/chroma treatment differs intentionally.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/greedyhmacros.h`
- **Purpose:** Macro layer mapping abstract vector ops to MMX/MMXEXT/3DNOW instruction strings for inline asm inclusion.
- **Key symbols/config:** `SIMD_TYPE` must be predefined; dispatch macros (`V_PAVGB*`, `V_PMAXUB*`, `V_PMINUB*`, `V_MOVNTQ*`).
- **Dependencies:** Consumed by asm-bearing sources (not standalone runtime code).
- **Integration role:** Enables one asm template (`greedyh.asm`) to emit multiple ISA variants.
- **Risks/study notes:** Stringized-asm macros are fragile; incorrect `SIMD_TYPE` setup silently generates wrong instruction sequences.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/linear.c`
- **Purpose:** Implements `linear` (“Television: Full resolution”) deinterlacing by line averaging.
- **Key symbols/config:** `fields_required=1`, `latency=0`; supports packed, planar, and planar 16-bit callbacks.
- **Core behavior:** `deinterlace_line_linear` / `deinterlace_line_linear_16bits`; no motion adaptivity.
- **Dependencies:** `gstdeinterlacemethod.h`, `tvtime.h`.
- **Integration role:** Baseline simple method; also used as fallback by more complex methods when history is insufficient.
- **Risks/study notes:** Predictable but can blur motion/detail; minimal state and low failure surface.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/linearblend.c`
- **Purpose:** Implements temporal-blur deinterlacing (`linearblend`), combining adjacent fields with prior/current data.
- **Key symbols/config:** `fields_required=2`, `latency=1`; both interpolate and copy hooks are overridden.
- **Core behavior:** Interpolate path blends `t0/b0` with optional `m1`; copy path blends `t1/b1` with `m0` when available, else raw copy.
- **Dependencies:** `tvtime.h` (`deinterlace_line_linear_blend`), `gstdeinterlacemethod.h`.
- **Integration role:** Alternative quality mode favoring smoothness over sharpness for comb suppression.
- **Risks/study notes:** Expected temporal ghosting on fast motion; broad format coverage but no SIMD specialization here.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/mmx.h`
- **Purpose:** Legacy MMX helper header: data types, CPUID feature probe, and large macro set for MMX inline asm ops.
- **Key symbols/config:** `mmx_t` union; `mm_support()` / `mmx_ok()`; optional `MMX_TRACE`; many `*_m2r/r2m/r2r` macros.
- **Dependencies:** GCC inline asm and x86-specific registers/instructions.
- **Integration role:** Utility for older MMX paths (e.g., optional VFIR MMX code).
- **Risks/study notes:** Highly architecture/compiler-version sensitive; heavy macro indirection complicates debugging/portability.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/plugins.h`
- **Purpose:** Central type declarations/macros for tvtime deinterlace methods.
- **Key symbols/config:** `GST_TYPE_DEINTERLACE_*` macros and `gst_deinterlace_method_*_get_type()` prototypes.
- **Dependencies:** GObject type system and method implementation files.
- **Integration role:** Shared include enabling registration/instantiation of all tvtime methods.
- **Risks/study notes:** Mostly declarative; mismatch with implementation names/signatures would surface at build/link time.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/scalerbob.c`
- **Purpose:** Implements `scalerbob` (“Double lines”) by line duplication.
- **Key symbols/config:** `fields_required=1`, `latency=0`.
- **Core behavior:** All interpolate callbacks are plain `memcpy(scanlines->t0)`.
- **Dependencies:** `gstdeinterlacemethod.h`, C `memcpy`.
- **Integration role:** Fast/low-quality bob-like method, useful as minimal-cost fallback or compatibility mode.
- **Risks/study notes:** Produces visible bob/jitter artifacts; no motion analysis.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/sse.h`
- **Purpose:** Legacy SSE macro helper library (similar spirit to `mmx.h`) for inline asm wrappers.
- **Key symbols/config:** `sse_t` aligned type; optional `SSE_TRACE`; large macro catalog for SSE/MMX-ish operations.
- **Dependencies:** GCC inline asm, x86 SSE instruction support.
- **Integration role:** Generic utility header; in this snippet no direct consumer is shown within these files.
- **Risks/study notes:** Contains dated/complex macros and disabled CPUID probe block (`#if 0`); high maintenance burden and potential assembler incompatibilities.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/tomsmocomp.c`
- **Purpose:** Implements `tomsmocomp` (“Motion Adaptive: Motion Search”), higher-complexity motion-compensated deinterlacing.
- **Key symbols/config:** Properties `search-effort` (`0..27`, default `5`) and `strange-bob` (bool); `fields_required=4`, `latency=1`.
- **Core behavior:** Pulls algorithm body from `tomsmocomp/TomsMoCompAll.inc`; builds C and optional MMX/3DNOW/MMXEXT variants.
- **Dependencies:** `plugins.h`, `gstdeinterlacemethod.h`, optional x86 macro headers and included algorithm file.
- **Integration role:** Selects runtime function pointers based on CPUID for YUY2/YVYU frame handlers.
- **Risks/study notes:** Algorithm source is external include, so behavior details live elsewhere; snippet shows suspicious `cpuid__3dnow` identifier usage.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/vfir.c`
- **Purpose:** Implements `vfir` (“Blur Vertical”) using a 5-tap vertical FIR-like reconstruction (`[-1,4,2,4,-1]` flavor).
- **Key symbols/config:** `fields_required=2`, `latency=1`; supports packed/planar and explicit 16-bit planar paths.
- **Core behavior:** Uses linear fallback when mid-history line is absent; otherwise calls `deinterlace_line_vfir` (or 16-bit variant).
- **Dependencies:** `tvtime.h`, `gstdeinterlacemethod.h`; optional MMX path exists but `BUILD_X86_ASM` is undefined in snippet.
- **Integration role:** Quality mode between simple linear and heavier motion-adaptive methods.
- **Risks/study notes:** Snippet includes stale/likely broken CPUID logging (`cpuid->mmx`) in disabled asm branch; FIR filtering trades sharpness for reduced combing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/weave.c`
- **Purpose:** Implements generic `weave` method (field weaving/progressive reconstruction).
- **Key symbols/config:** `fields_required=2`, `latency=1`; many format callbacks for interpolate/copy.
- **Core behavior:** Interpolate uses `m1` when available else `t0`; copy is always `m0`.
- **Dependencies:** `gstdeinterlacemethod.h`, `memcpy`.
- **Integration role:** Baseline weave mode when input is effectively progressive or cadence is stable.
- **Risks/study notes:** Strong combing artifacts on true interlaced motion.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/weavebff.c`
- **Purpose:** Implements `weavebff` (“Progressive: Bottom Field First”).
- **Key symbols/config:** `fields_required=2`, `latency=1`; same callback structure as `weave`.
- **Core behavior:** First fallback line uses `b0` (BFF semantics) when `m1` is unavailable; otherwise same weave/copy strategy.
- **Dependencies:** `gstdeinterlacemethod.h`, `memcpy`.
- **Integration role:** Explicit field-order variant for BFF streams.
- **Risks/study notes:** Wrong selection on TFF material causes temporal mis-order artifacts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/weavetff.c`
- **Purpose:** Implements `weavetff` (“Progressive: Top Field First”).
- **Key symbols/config:** `fields_required=2`, `latency=1`.
- **Core behavior:** Fallback line uses `t0` (TFF semantics); otherwise weave/copy equivalent to base weave.
- **Dependencies:** `gstdeinterlacemethod.h`, `memcpy`.
- **Integration role:** Explicit TFF counterpart to `weavebff`.
- **Risks/study notes:** Field-order mismatch creates jitter/combing despite otherwise simple logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime/x86-64_macros.inc`
- **Purpose:** Architecture abstraction macros for inline asm register names/opcodes across x86-32 and x86-64.
- **Key symbols/config:** `XAX/XBX/...`, `MOVX/LEAX/DECX/...`; selected by `HAVE_CPU_I386` vs `HAVE_CPU_X86_64`.
- **Dependencies:** Build-time CPU defines and `config.h`.
- **Integration role:** Shared by asm-heavy files (`greedyh.asm`, tomsmocomp asm includes) to keep templates portable across x86 word sizes.
- **Risks/study notes:** Misconfigured CPU defines fail build (`#error Undefined architecture`); correctness of all inline asm depends on these mappings.

