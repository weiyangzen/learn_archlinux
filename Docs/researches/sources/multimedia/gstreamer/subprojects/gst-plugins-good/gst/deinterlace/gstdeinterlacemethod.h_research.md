# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/gstdeinterlacemethod.h

Source group: `group-024977-c63e4cbee7c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/gstdeinterlace.c`
- **Purpose:** Main `deinterlace` GStreamer element implementation: caps negotiation, frame history/state tracking, telecine pattern lock, timestamp/QoS handling, and dispatch to selected deinterlacing method.
- **Important symbols/configuration:**  
  `GstDeinterlace` lifecycle (`init/reset/finalize`), properties (`mode`, `method`, `fields`, `tff/layout`, `locking`, `ignore-obscure`, `drop-orphans`), `telecine_patterns[]`, buffer-state flags (`P/I/TC/RFF`), `gst_deinterlace_output_frame()`, `gst_deinterlace_setcaps()`, `gst_deinterlace_getcaps()`, `gst_deinterlace_chain()`, allocation/bufferpool helpers.
- **Dependencies:** GStreamer core/video APIs, `gstdeinterlace.h`, `gstdeinterlacemethod.h` APIs via method objects, tvtime/yadif method type factories, optional ORC init.
- **Integration role:** Central coordinator between upstream buffers/events and per-method pixel processors; owns policy decisions (passthrough vs deinterlace, framerate doubling, telecine behavior).
- **Risks:** Very stateful and branch-heavy; lock-sensitive paths (`reconfigure`, QoS updates, history mutation) can regress easily. Telecine/timestamp code has explicit FIXME notes (e.g., reverse playback handling, telecine timecode warning). Caps/field-order negotiation edge cases are complex.
- **Study notes:** Read in this order: property setup → `setcaps/getcaps` → `push_history/output_frame` → locking/pattern detection → event/query handlers. Track how `history_count/cur_field_idx/state_count/pattern_*` evolve together.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/gstdeinterlace.h`
- **Purpose:** Public/internal struct and enum definitions for the deinterlace element.
- **Important symbols/configuration:**  
  Enums for methods/fields/layout/mode/locking; `TelecinePattern`; `GstDeinterlaceBufferState`; large `GstDeinterlace` state struct including history, QoS, caps negotiation, locking/pattern fields.
- **Dependencies:** GStreamer video headers and `gstdeinterlacemethod.h` (`GstDeinterlaceField`, method object type).
- **Integration role:** Shared contract between element implementation and method framework; exposes plugin registration declaration.
- **Risks:** Header has a suspicious macro typo: `GST_IS_DEINTERLACE_CLASS(obj)` uses `klass` identifier in macro body; likely latent bug or unused macro.
- **Study notes:** Use this as the map for mutable state variables referenced throughout `gstdeinterlace.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/gstdeinterlacemethod.c`
- **Purpose:** Base class framework for deinterlace algorithms (`GstDeinterlaceMethod`) and a reusable “simple method” implementation (`GstDeinterlaceSimpleMethod`) that handles scanline orchestration.
- **Important symbols/configuration:**  
  `gst_deinterlace_method_supported/setup/deinterlace_frame/get_fields_required/get_latency`; format-to-function dispatch tables; `get_line()` field-aware fetch logic (including `ALTERNATE` mode adjustments); generic packed/planar/NV12/NV21 execution loops.
- **Dependencies:** `gstdeinterlacemethod.h`, GStreamer video frame APIs.
- **Integration role:** Abstraction layer allowing `gstdeinterlace.c` to be algorithm-agnostic while method subclasses provide scanline functions.
- **Risks:** Function-pointer setup must exactly match formats; missing per-format callbacks silently makes method unsupported. Edge-line clamping and alternate-field handling are correctness-critical.
- **Study notes:** Understand `LinesGetter` + `get_line()` first; most method behavior is “which callbacks are wired,” not per-method control flow here.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/gstdeinterlacemethod.h`
- **Purpose:** Method framework API and data structures for deinterlace algorithms.
- **Important symbols/configuration:**  
  `GstDeinterlaceMethodClass` callback surface per pixel format, `fields_required`, `latency`; `GstDeinterlaceField` carrying frame + metadata (`tc`, caption); `GstDeinterlaceSimpleMethodClass` scanline callback matrix; `GstDeinterlaceScanlineData` neighborhood contract.
- **Dependencies:** GStreamer core/video; optional build macro gating for x86 ASM (`BUILD_X86_ASM`).
- **Integration role:** ABI contract for all concrete methods (tvtime filters, yadif, weave variants).
- **Risks:** High callback surface area increases chance of partial/incorrect implementation in new methods.
- **Study notes:** The scanline diagrams are key to understanding temporal/spatial sample meaning expected by interpolation code.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/meson.build`
- **Purpose:** Build wiring for the `gstdeinterlace` plugin, including ORC generation/fallback and optional NASM x86-64 YADIF objects.
- **Important symbols/configuration:**  
  `interlace_sources/headers`; `get_option('deinterlace')`; ORC path (`tvtime.orc` → generated `.c/.h` or `*-dist` copy); NASM config (`PIC`, symbol prefix, output format per OS); library target `gstdeinterlace`.
- **Dependencies:** Meson options/toolchain (`orcc`, `nasm`), `orc_dep`, `gstbase_dep`, `gstvideo_dep`.
- **Integration role:** Decides whether optimized generated code or bundled fallback gets compiled; controls platform-specific SIMD path inclusion.
- **Risks:** Toolchain/CPU-condition mismatches can silently change performance profile; fallback and generated outputs must stay in sync semantically.
- **Study notes:** For performance debugging, first check whether build selected ORC + NASM paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime-dist.c`
- **Purpose:** Autogenerated C implementation of ORC kernels from `tvtime.orc` with runtime ORC JIT path plus backup scalar path.
- **Important symbols/configuration:**  
  Exported kernels such as `deinterlace_line_vfir`, `_16bits`, `linear`, `linear_blend`, `greedy`; `DISABLE_ORC` compile-time path; `OrcOnce` initialization and bytecode blobs.
- **Dependencies:** GLib types/macros, ORC runtime (`orc/orc.h`) unless disabled.
- **Integration role:** Low-level pixel primitives used by tvtime-derived deinterlace method implementations.
- **Risks:** Autogenerated file is large and hard to review manually; direct edits are brittle and should be treated as generated artifact.
- **Study notes:** Treat as output of `tvtime.orc`; verify behavior against the `.orc` source, not by modifying this file.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime-dist.h`
- **Purpose:** Autogenerated header declaring the ORC-derived tvtime kernel functions and ORC typedef helpers.
- **Important symbols/configuration:**  
  Function prototypes for `deinterlace_line_*` kernels; portability typedef/macro block.
- **Dependencies:** GLib; consumed by tvtime method C files.
- **Integration role:** Compile-time interface between method code and generated/fallback kernel implementations.
- **Risks:** Must match generated `tvtime-dist.c`; drift causes link/signature issues.
- **Study notes:** Regenerate together with `.c` from `.orc` source to keep ABI consistent.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/tvtime.orc`
- **Purpose:** Canonical ORC DSL source for tvtime line-processing kernels.
- **Important symbols/configuration:**  
  Kernel definitions: `deinterlace_line_vfir`, `*_16bits`, `linear`, `linear_blend`, `greedy`; arithmetic and clamp behavior encoded declaratively.
- **Dependencies:** ORC compiler (`orcc`) during build or release artifact generation.
- **Integration role:** Single-source performance kernel spec; feeds generated `tvtime-dist.c/.h`.
- **Risks:** Algorithm changes here require regeneration and validation across ORC-enabled and fallback build modes.
- **Study notes:** Best place to reason about kernel math; much clearer than generated C bytecode wrappers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/yadif.c`
- **Purpose:** YADIF method implementation as a `GstDeinterlaceSimpleMethod` subclass, with C path plus optional SSE2/SSSE3 line filters.
- **Important symbols/configuration:**  
  Class init sets `fields_required=5`, `latency=2`, and format-specific interpolate/copy callbacks; `FILTER`/`CHECK` macros encode YADIF spatial-temporal decision logic; `filter_mode0/2` function pointers set at init based on CPU features.
- **Dependencies:** GStreamer core, method framework headers, optional ORC SSE CPU flag detection, optional NASM-provided functions declared in `yadif.h`.
- **Integration role:** High-quality adaptive method selectable via `method=yadif` in main element.
- **Risks:** Macro-heavy control flow is hard to audit; SIMD and C paths must remain behaviorally aligned. Edge handling/startup null-substitution paths are correctness-sensitive.
- **Study notes:** Focus on callback wiring first, then `filter_scanline_yadif*`, then macro-expanded filtering logic and mode0/mode2 distinction.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/deinterlace/yadif.h`
- **Purpose:** Public declarations for YADIF method type and external SIMD filter entry points.
- **Important symbols/configuration:**  
  `gst_deinterlace_method_yadif_get_type()` and SSE2/SSSE3 filter function prototypes.
- **Dependencies:** Used by `yadif.c`; linked with optional NASM object outputs from build system.
- **Integration role:** Header bridge between C method code and architecture-specific optimized routines.
- **Risks:** Prototype/signature mismatch with assembly implementations would be runtime-critical.
- **Study notes:** Cross-check with Meson NASM conditions when diagnosing missing-symbol or non-optimized builds.

