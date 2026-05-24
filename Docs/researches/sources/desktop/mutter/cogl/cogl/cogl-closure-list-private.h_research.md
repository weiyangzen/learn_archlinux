# Research: sources/desktop/mutter/cogl/cogl/cogl-closure-list-private.h

Source group: `group-011544-a9de5add5e55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/cogl/cogl/cogl-blit.c`
- **Purpose:** Internal texture-to-texture blit engine with multiple backend strategies and runtime fallback.
- **Important symbols/config:** `_cogl_blit_modes[]` ordered preference (`texture-render`, `framebuffer`, `copy-tex-sub-image`, `get-tex-data`); `_cogl_blit_default_mode`; env override `COGL_ATLAS_DEFAULT_BLIT_MODE`.
- **Dependencies:** `CoglTexture`, `CoglFramebuffer`/offscreen FBOs, `CoglPipeline`, driver feature checks (`COGL_FEATURE_ID_BLIT_FRAMEBUFFER`), texture format compatibility.
- **Integration role:** Called via `_cogl_blit_begin/_cogl_blit/_cogl_blit_end`; used by atlas migration/copy paths and adapts to current GPU capabilities.
- **Risks:** Silent error swallowing in fallback paths (`ignore_error`); CPU fallback copies whole source texture; static default mode is process-global; assumptions around long-lived destination texture for cached pipeline rebinding.
- **Study notes:** Read this with `cogl-context-private.h` (`blit_texture_pipeline`) and driver feature plumbing to understand why mode selection changes over time.

## `sources/desktop/mutter/cogl/cogl/cogl-blit.h`
- **Purpose:** Internal API/contracts for batched blit sessions.
- **Important symbols/config:** `CoglBlitMode` function table (`begin/blit/end`), `CoglBlitData` working state (textures, dimensions, FBOs, pipeline, optional CPU image buffer).
- **Dependencies:** `cogl-texture.h`, `cogl-framebuffer.h`, pixel format types.
- **Integration role:** Shared structure between generic blit entrypoints and mode-specific implementations in `cogl-blit.c`.
- **Risks:** Lifecycle correctness depends on pairing begin/end and using mode-owned fields consistently.
- **Study notes:** Useful as a map for which fields are valid in each mode.

## `sources/desktop/mutter/cogl/cogl/cogl-boxed-value.c`
- **Purpose:** Stores/copies/compares typed uniform-like values (int/float/matrix, scalar/vector/arrays) and dispatches uniform upload.
- **Important symbols/config:** `CoglBoxedType`, `_cogl_boxed_value_set_x`, transpose handling for matrices, `_cogl_boxed_value_equal`, `_cogl_boxed_value_set_uniform`.
- **Dependencies:** GLib alloc/string helpers, `CoglContext` + `CoglDriverClass::set_uniform`.
- **Integration role:** Bridge between pipeline/uniform state and backend driver uniform calls.
- **Risks:** Equality uses raw `memcmp` on floats (bitwise, not tolerance-based); requires correct init/destroy discipline for dynamic arrays.
- **Study notes:** Focus on count==1 inline storage vs count>1 heap storage split.

## `sources/desktop/mutter/cogl/cogl/cogl-boxed-value.h`
- **Purpose:** Internal boxed-value type definition and mutation API.
- **Important symbols/config:** `CoglBoxedValue` union layout (`float_value[4]`, `int_value[4]`, `matrix[16]`, dynamic pointers); `_cogl_boxed_value_init` macro.
- **Dependencies:** `cogl-context.h`, GLib types.
- **Integration role:** Header contract for uniform packing/manipulation across Cogl internals.
- **Risks:** Caller must initialize before copy/set and call destroy when dynamic storage may be used.
- **Study notes:** Inline capacities imply max vec4 / mat4 for single values.

## `sources/desktop/mutter/cogl/cogl/cogl-buffer-impl-private.h`
- **Purpose:** Defines abstract backend implementation object for buffer storage operations.
- **Important symbols/config:** `CoglBufferImplClass` vfuncs: `create`, `destroy`, `map_range`, `unmap`, `set_data`.
- **Dependencies:** `GObject`, `CoglBuffer` API types.
- **Integration role:** Hardware/backend-specific behavior behind generic `CoglBuffer`.
- **Risks:** Backend must enforce mapping semantics/error propagation correctly.
- **Study notes:** Compare with `cogl-buffer.c` call sites for required behavior.

## `sources/desktop/mutter/cogl/cogl/cogl-buffer-impl.c`
- **Purpose:** Registers `CoglBufferImpl` as an abstract GObject base.
- **Important symbols/config:** `G_DEFINE_ABSTRACT_TYPE`.
- **Dependencies:** `cogl-buffer-impl-private.h`.
- **Integration role:** Type system anchor for concrete driver buffer impl classes.
- **Risks:** None here; all behavior in subclasses.
- **Study notes:** Minimal scaffold, intentionally empty init/class_init.

## `sources/desktop/mutter/cogl/cogl/cogl-buffer-private.h`
- **Purpose:** Internal `CoglBuffer` object layout + private helpers.
- **Important symbols/config:** `CoglBufferFlags` (`BUFFER_OBJECT`, `MAPPED`, `MAPPED_FALLBACK`), fields `impl`, `data`, `use_malloc`, fallback map helpers.
- **Dependencies:** `CoglContext`, `CoglBufferImpl`.
- **Integration role:** Shared internal state used by buffer core implementation and higher-level users.
- **Risks:** Bitflag consistency critical for map/unmap correctness.
- **Study notes:** Fallback mapping API is explicitly non-nestable (global context buffer).

## `sources/desktop/mutter/cogl/cogl/cogl-buffer.c`
- **Purpose:** Core `CoglBuffer` behavior: construction props, mapping/unmapping, data upload, malloc fallback when PBOS unavailable.
- **Important symbols/config:** Construct-only props (`context`, `impl`, `size`, `default-target`, `update-hint`); `use_malloc` path for pixel pack/unpack without PBO feature; `_cogl_buffer_map_range_for_fill_or_fallback`.
- **Dependencies:** Driver feature checks, `CoglBufferImpl` vfuncs, context fallback byte array.
- **Integration role:** Uniform buffer interface for attribute/pixel buffer subclasses and rendering/upload paths.
- **Risks:** errors are frequently ignored for public convenience APIs; assumes no concurrent nested fallback map usage; map/unmap misuse guarded only by runtime checks.
- **Study notes:** Key for understanding CPU fallback behavior on unsupported hardware.

## `sources/desktop/mutter/cogl/cogl/cogl-buffer.h`
- **Purpose:** Public buffer API and docs for mapping and uploading.
- **Important symbols/config:** enums `CoglBufferUpdateHint`, `CoglBufferAccess`, `CoglBufferMapHint`, `CoglBufferBindTarget`; APIs `map_range`, `unmap`, `set_data`.
- **Dependencies:** Public Cogl types and GLib GObject typing.
- **Integration role:** Stable client-facing abstraction for pixel/attribute/index-like buffers.
- **Risks:** Behavior undefined if access mask is violated while mapped.
- **Study notes:** Docs explain intended async upload/mmap usage patterns.

## `sources/desktop/mutter/cogl/cogl/cogl-clip-stack.c`
- **Purpose:** Implements persistent/refcounted clip stack (rectangles/regions), bounds calculation, and driver flush hook.
- **Important symbols/config:** `_cogl_clip_stack_push_rectangle`, `cogl_clip_stack_push_region`, `_cogl_clip_stack_pop`, `_cogl_clip_stack_get_bounds`, `_cogl_clip_stack_flush`.
- **Dependencies:** matrix entries, graphene transforms, framebuffer/context/driver, `MtkRegion`.
- **Integration role:** Supplies clip state and conservative scissor bounds to rendering backend.
- **Risks:** exact float comparisons for scissor eligibility may misclassify near-axis-aligned transforms; correctness relies on refcounted parent-chain discipline.
- **Study notes:** The stack is structurally shared (persistent list), not mutable in-place.

## `sources/desktop/mutter/cogl/cogl/cogl-clip-stack.h`
- **Purpose:** Internal clip stack data model and API.
- **Important symbols/config:** `CoglClipStackType`, base node with bounds/refcount/parent, specialized `Rect` and `Region` nodes with extra payload.
- **Dependencies:** framebuffer, matrix stack, primitive headers.
- **Integration role:** Contract between state-tracking code and backend clip flushing.
- **Risks:** manual reference handling across shared ancestry paths.
- **Study notes:** Header comments explain ownership model and stack-sharing tree semantics clearly.

## `sources/desktop/mutter/cogl/cogl/cogl-closure-list-private.h`
- **Purpose:** Lightweight callback list utility (signal-like, no marshalling).
- **Important symbols/config:** `CoglClosure` struct, add/disconnect APIs, `_cogl_closure_list_invoke` macros.
- **Dependencies:** Cogl intrusive list utilities, GLib `GDestroyNotify`.
- **Integration role:** Internal event/callback fanout mechanism across subsystems.
- **Risks:** callback signature correctness is caller-enforced (void* function pointer); invoke macros evaluate args multiple times.
- **Study notes:** Safe iteration macros allow callbacks to disconnect during invocation.

## `sources/desktop/mutter/cogl/cogl/cogl-closure-list.c`
- **Purpose:** Implements closure add/disconnect/disconnect-all.
- **Important symbols/config:** `_cogl_closure_disconnect`, `_cogl_closure_list_add`.
- **Dependencies:** GLib allocation, Cogl list operations.
- **Integration role:** Runtime support for callback lifecycle and cleanup.
- **Risks:** misuse after disconnect/free if external code keeps stale pointer.
- **Study notes:** Destruction callback runs on disconnect, including bulk disconnect.

## `sources/desktop/mutter/cogl/cogl/cogl-color.c`
- **Purpose:** `CoglColor` boxed type implementation, parsing/formatting, color math (HSL/RGBA), hashing/equality, GValue and GParamSpec integration.
- **Important symbols/config:** parsers for `rgb/rgba/hsl/hsla/#rgb/#rgba/#rrggbb/#rrggbbaa`; `cogl_color_premultiply`; custom param spec type.
- **Dependencies:** GLib/GObject type/value systems, C stdlib parsing.
- **Integration role:** Common color utility for API properties and rendering config.
- **Risks:** parser is permissive in some paths and has strict no-leading-whitespace contract from docs; integer conversion truncation on float init.
- **Study notes:** Transform funcs automatically register string<->color conversion in GValue.

## `sources/desktop/mutter/cogl/cogl/cogl-color.h`
- **Purpose:** Public `CoglColor` type and API declaration.
- **Important symbols/config:** struct channels (`uint8_t`), `COGL_COLOR_INIT`, parse/serialize, channel getters, HSL conversion, param-spec helpers.
- **Dependencies:** public Cogl types/macros, GLib object system.
- **Integration role:** foundational color representation used broadly in public API.
- **Risks:** API users must distinguish premultiplied vs non-premultiplied semantics manually.
- **Study notes:** Good reference for accepted string formats and channel ranges.

## `sources/desktop/mutter/cogl/cogl/cogl-context-private.h`
- **Purpose:** Full internal `CoglContext` state layout.
- **Important symbols/config:** caches for pipelines/layers/samplers, framebuffer tracking, clip state, buffer map fallback storage, atlas callbacks, named pipelines map, debug/runtime state caches.
- **Dependencies:** nearly all core private subsystems (driver, framebuffer, texture, winsys, bitmask, etc.).
- **Integration role:** central state hub coordinating rendering, resource caches, and backend interactions.
- **Risks:** large mutable shared state increases coupling; lifecycle order in dispose is critical.
- **Study notes:** Key file for understanding cross-cutting dependencies and cache invalidation.

## `sources/desktop/mutter/cogl/cogl/cogl-context.c`
- **Purpose:** `CoglContext` construction/destruction and core accessors/helpers.
- **Important symbols/config:** `cogl_context_new`, resource/caches initialization, default pipeline/layers, default 1x1 texture, named pipeline map, winsys/driver init chaining.
- **Dependencies:** display/renderer/winsys/driver, pipeline init helpers, matrix utilities, GLib containers.
- **Integration role:** bootstraps all runtime subsystems and exposes top-level context services.
- **Risks:** constructor has multiple failure paths with mixed cleanup patterns; many subsystems depend on successful context init ordering.
- **Study notes:** Track ownership between `display->context` and context object lifecycle.

## `sources/desktop/mutter/cogl/cogl/cogl-context.h`
- **Purpose:** Public top-level context API.
- **Important symbols/config:** creation (`cogl_context_new`), renderer/display access, named pipeline API, sync FD query, feature query, flush.
- **Dependencies:** display/driver/pipeline/public types.
- **Integration role:** entry point for app/toolkit integration and global resource namespace.
- **Risks:** docs warn context destruction leaves dependent resources inconsistent.
- **Study notes:** Named pipeline API intentionally stores without taking new ref at set-time semantics (cleanup at context teardown/overwrite).

## `sources/desktop/mutter/cogl/cogl/cogl-cpu-caps.c`
- **Purpose:** Runtime CPU capability detection (currently F16C on x86_64).
- **Important symbols/config:** global `cogl_cpu_caps`; `cogl_init_cpu_caps`; CPUID/XGETBV checks for AVX+OSXSAVE preconditions.
- **Dependencies:** inline asm paths gated by `__GCC_ASM_FLAG_OUTPUTS__`, x86_64 only.
- **Integration role:** enables CPU-specific fast paths elsewhere.
- **Risks:** non-x86_64 path leaves caps default zero; compiler/asm capability gates can suppress detection.
- **Study notes:** detection mirrors Mesa-style conservative checks.

## `sources/desktop/mutter/cogl/cogl/cogl-cpu-caps.h`
- **Purpose:** CPU capability flags and query helpers.
- **Important symbols/config:** `CoglCpuCaps` enum (`COGL_CPU_CAP_F16C`), exported global mask, `cogl_cpu_has_cap`.
- **Dependencies:** `cogl-types.h`, GLib boolean.
- **Integration role:** lightweight global feature gate for CPU-dependent code.
- **Risks:** global mutable state requires init before use.
- **Study notes:** Currently very small surface; likely to expand with new caps.

## `sources/desktop/mutter/cogl/cogl/cogl-debug-options.h`
- **Purpose:** Declarative list of debug options consumed via `OPT(...)` macro expansion.
- **Important symbols/config:** tracing, visualization, root-cause toggles (e.g., `disable-pbos`, `clipping`, `stencilling`).
- **Dependencies:** macro consumer defines `OPT`.
- **Integration role:** central catalog for debug option metadata/help text.
- **Risks:** duplicated mask name typo exists (`DISABLE_BLENDING` used for program-caches entry) and could confuse generators depending on macro handling.
- **Study notes:** Pair with `cogl-debug.c` to see which keys actually map to runtime flags.

## `sources/desktop/mutter/cogl/cogl/cogl-debug.c`
- **Purpose:** Parses debug environment variables and toggles global debug flags.
- **Important symbols/config:** `_cogl_debug_flags`, key tables for log vs behavioral flags, special values `all`, `verbose`, `help`; env vars `COGL_DEBUG`, `COGL_NO_DEBUG`.
- **Dependencies:** GLib `g_parse_debug_string`, Cogl flags macros, profile tracing.
- **Integration role:** runtime diagnostics/control plane affecting logging and behavior toggles.
- **Risks:** bit-packing complexity for multi-long flag arrays; environment-driven behavioral changes can significantly alter rendering behavior.
- **Study notes:** “all/verbose” intentionally excludes behavioral flags.

## `sources/desktop/mutter/cogl/cogl/cogl-debug.h`
- **Purpose:** Debug flag enum, global flag storage, and trace macro `COGL_NOTE`.
- **Important symbols/config:** `CoglDebugFlags`, `COGL_DEBUG_ENABLED/SET/CLEAR_FLAG`, `_cogl_debug_instances`.
- **Dependencies:** profile tracing utilities, flags helpers.
- **Integration role:** compile-time/runtime diagnostic hooks used throughout Cogl internals.
- **Risks:** macro-based logging may incur formatting overhead when enabled.
- **Study notes:** `COGL_NOTE` behavior differs slightly for GCC vs non-GCC variadic handling.

## `sources/desktop/mutter/cogl/cogl/cogl-depth-state-private.h`
- **Purpose:** Internal magic constant for `CoglDepthState` validity checks.
- **Important symbols/config:** `COGL_DEPTH_STATE_MAGIC`.
- **Dependencies:** none beyond inclusion.
- **Integration role:** defensive runtime validation for public depth-state mutators.
- **Risks:** only catches uninitialized/corrupt state in debug/runtime checks, not compile-time.
- **Study notes:** Used directly in `cogl-depth-state.c` guards.

## `sources/desktop/mutter/cogl/cogl/cogl-depth-state.c`
- **Purpose:** Initializes and mutates `CoglDepthState` structs.
- **Important symbols/config:** defaults mirror GL (`test off`, `write on`, `LESS`, range `[0,1]`); setter functions validate magic.
- **Dependencies:** private magic header, public depth-state API.
- **Integration role:** supplies depth-state objects later attached to pipelines.
- **Risks:** no clamping in `set_range` despite API docs saying clamped.
- **Study notes:** lightweight state holder; application occurs elsewhere (`cogl_pipeline_set_depth_state` path).

## `sources/desktop/mutter/cogl/cogl/cogl-depth-state.h`
- **Purpose:** Public depth-state type and mutator API declarations/docs.
- **Important symbols/config:** `CoglDepthState` private-field struct, setters for test/write/function/range.
- **Dependencies:** public Cogl enum types.
- **Integration role:** user-facing declarative depth config object.
- **Risks:** callers must call `cogl_depth_state_init` before use.
- **Study notes:** docs emphasize this object does not immediately change GPU state.

## `sources/desktop/mutter/cogl/cogl/cogl-display-private.h`
- **Purpose:** Internal `CoglDisplay` structure.
- **Important symbols/config:** fields `context`, `setup`, `renderer`, winsys-private pointer.
- **Dependencies:** display/renderer public headers.
- **Integration role:** stores display lifecycle and winsys attachment data.
- **Risks:** context backpointer ties lifecycle to context initialization order.
- **Study notes:** minimal internal state by design.

## `sources/desktop/mutter/cogl/cogl/cogl-display.c`
- **Purpose:** `CoglDisplay` object lifecycle and setup orchestration via winsys.
- **Important symbols/config:** `cogl_display_new`, `cogl_display_setup`, dispose calls `winsys_class->display_destroy` if setup.
- **Dependencies:** renderer private/winsys class interfaces.
- **Integration role:** display configuration gate before context creation/use.
- **Risks:** setup is one-way mutable->configured model; teardown relies on winsys implementation.
- **Study notes:** explicit setup is optional but enables graceful error handling.

## `sources/desktop/mutter/cogl/cogl/cogl-display.h`
- **Purpose:** Public `CoglDisplay` API and design rationale docs.
- **Important symbols/config:** create/get-renderer/setup APIs.
- **Dependencies:** renderer types, GObject.
- **Integration role:** user-controlled display pipeline configuration object.
- **Risks:** implicit setup via context creation can abort on errors (per docs).
- **Study notes:** important for EGL/FB config compatibility constraints.

## `sources/desktop/mutter/cogl/cogl/cogl-dma-buf-handle.c`
- **Purpose:** Wrapper for exported dma-buf framebuffer handles, sync, mmap, and metadata access.
- **Important symbols/config:** `CoglDmaBufHandle` stores fds/strides/offsets/format/modifier/planes; `sync_read` via `DMA_BUF_IOCTL_SYNC`; mmap/munmap helpers.
- **Dependencies:** Linux dma-buf API (`linux/dma-buf.h`, ioctl/mmap), GLib/GIO errors, framebuffer object refs.
- **Integration role:** CPU-side read/sync access path for exported framebuffer buffers.
- **Risks:** several ops assert `n_planes == 1`; multi-plane formats only partially supported by helper methods.
- **Study notes:** close semantics handled in free (`g_clear_fd` per plane).

## `sources/desktop/mutter/cogl/cogl/cogl-dma-buf-handle.h`
- **Purpose:** Public API for dma-buf handle lifecycle and metadata/read-sync access.
- **Important symbols/config:** constructor/free, sync start/end, mmap/munmap, per-plane getters.
- **Dependencies:** framebuffer/type headers.
- **Integration role:** consumer-facing interface for clients integrating dma-buf workflows.
- **Risks:** API allows plane index input; caller must respect plane count.
- **Study notes:** autoptr cleanup macro provided.

## `sources/desktop/mutter/cogl/cogl/cogl-driver-private.h`
- **Purpose:** Internal virtual interface for rendering drivers.
- **Important symbols/config:** `CoglDriverClass` vfuncs for context/features/framebuffer state flush, clip flush, buffer/texture impl creation, sampler ops, uniform upload.
- **Dependencies:** many private core headers (buffer impl, framebuffer driver, sampler, textures, attributes).
- **Integration role:** abstraction seam between core Cogl and backend-specific GL/GLES implementations.
- **Risks:** broad interface surface; incomplete backend implementation causes runtime failures.
- **Study notes:** read with `cogl-driver.c` and concrete driver subclasses.

## `sources/desktop/mutter/cogl/cogl/cogl-driver.c`
- **Purpose:** Base `CoglDriver` abstract implementation + feature bitset management.
- **Important symbols/config:** private `features[]`; default abstract vfunc stubs for impl creation assert; `cogl_driver_has_feature/set_feature`.
- **Dependencies:** debug flags (disables PBO feature in init if requested), flags macros.
- **Integration role:** shared driver behavior and feature cache for all backend drivers.
- **Risks:** debug flag mutation of features can force slow/fallback paths globally.
- **Study notes:** feature storage is driver-instance-private, not global.

## `sources/desktop/mutter/cogl/cogl/cogl-driver.h`
- **Purpose:** Public driver API: capabilities, feature enum, reset status, upload support.
- **Important symbols/config:** `CoglFeatureID` list, `cogl_driver_has_feature`, `cogl_driver_format_supports_upload`, reset status enum.
- **Dependencies:** public Cogl macros/types.
- **Integration role:** capability negotiation surface for applications and internal feature gating.
- **Risks:** feature checks required for non-portable capabilities; misuse can cause unsupported-path calls.
- **Study notes:** enum includes both core features and quirks.

## `sources/desktop/mutter/cogl/cogl/cogl-enum-types.c.in`
- **Purpose:** Template used to generate enum GType registration C source.
- **Important symbols/config:** `g_once_init_enter/leave` pattern; generated `GEnumValue/GFlagsValue` table.
- **Dependencies:** build-time code generation tooling.
- **Integration role:** automates GLib type exposure for many Cogl enums.
- **Risks:** template/header mismatch can break generated type symbols.
- **Study notes:** inspect generated output to debug missing enum types.

## `sources/desktop/mutter/cogl/cogl/cogl-enum-types.h.in`
- **Purpose:** Template for generated enum-type declarations/macros.
- **Important symbols/config:** per-enum `*_get_type()` prototypes and `COGL_TYPE_*` macros.
- **Dependencies:** build generator substituting placeholders.
- **Integration role:** public/internal typed enum support in GLib ecosystem.
- **Risks:** stale generated headers if build rules fail to regenerate.
- **Study notes:** paired with `.c.in` template.

## `sources/desktop/mutter/cogl/cogl/cogl-feature-private.c`
- **Purpose:** GL/GLES extension/core-version probing and function pointer binding.
- **Important symbols/config:** `_cogl_feature_check`, namespace/suffix matching logic, `COGL_EXT_*` macro expansion from `cogl-all-functions.h`, `_cogl_feature_check_ext_functions`.
- **Dependencies:** renderer proc-address lookup, driver ID, GL extension strings, GL driver private function table layout.
- **Integration role:** dynamically enables feature-backed entry points and nulls unsupported ones.
- **Risks:** extension naming/suffix logic is complex; wrong offsets/function tables would corrupt dispatch pointers.
- **Study notes:** good place to trace why a GL function pointer is NULL at runtime.

## `sources/desktop/mutter/cogl/cogl/cogl-feature-private.h`
- **Purpose:** Internal feature-probing data structures and APIs.
- **Important symbols/config:** `COGL_CHECK_GL_VERSION`, `CoglFeatureFunction`, `CoglFeatureData`, GLES availability flags.
- **Dependencies:** renderer/context/driver ID types.
- **Integration role:** declarative metadata model used by probing implementation.
- **Risks:** metadata errors directly affect runtime capability detection.
- **Study notes:** `namespaces` and `extension_names` are NUL-separated string lists.

## `sources/desktop/mutter/cogl/cogl/cogl-flags.h`
- **Purpose:** Fixed-size bitset macros over `unsigned long[]`.
- **Important symbols/config:** size/index/mask/get/set macros; iteration macros `COGL_FLAGS_FOREACH_START/END`.
- **Dependencies:** GLib macros/util helpers, compiler builtin `__builtin_ffsl`.
- **Integration role:** foundational bitflag storage for debug flags, features, winsys capabilities.
- **Risks:** macro-heavy API; misuse of bounds/enum sizes can cause subtle errors.
- **Study notes:** optimized for compile-time-known flag counts (vs dynamic bitmask type).

## `sources/desktop/mutter/cogl/cogl/cogl-frame-info-private.h`
- **Purpose:** Internal `CoglFrameInfo` layout and private flags.
- **Important symbols/config:** `CoglFrameInfoFlag` (`SYMBOLIC`, `HW_CLOCK`, `ZERO_COPY`, `VSYNC`); timing/counter fields.
- **Dependencies:** context and public frame-info type.
- **Integration role:** transports presentation timing/quality metadata through frame event pipeline.
- **Risks:** semantics of symbolic vs real timestamps require callers to check flags.
- **Study notes:** includes both global and per-view frame counters.

## `sources/desktop/mutter/cogl/cogl/cogl-frame-info.c`
- **Purpose:** `CoglFrameInfo` object implementation and getters.
- **Important symbols/config:** `cogl_frame_info_new`, getters for counters/timestamps/flags/sequence.
- **Dependencies:** GObject, private header.
- **Integration role:** exposes frame completion/presentation metadata to higher layers.
- **Risks:** several getters only warn (not fail) when symbolic data lacks physical timing meaning.
- **Study notes:** constructor stores context pointer without ref logic shown here.

## `sources/desktop/mutter/cogl/cogl/cogl-frame-info.h`
- **Purpose:** Public frame info API declaration/docs.
- **Important symbols/config:** getters for presentation time, refresh rate, counters, symbolic/hw/vsync/zero-copy flags.
- **Dependencies:** public Cogl types, GLib object.
- **Integration role:** external-facing telemetry API for frame presentation analysis.
- **Risks:** consumers must handle missing/approximate timing on some platforms.
- **Study notes:** docs clarify CLOCK_MONOTONIC units for presentation timestamps.

## `sources/desktop/mutter/cogl/cogl/cogl-framebuffer-driver.c`
- **Purpose:** Abstract framebuffer-driver base class with virtual dispatch wrappers and default no-op implementations.
- **Important symbols/config:** `CoglFramebufferDriverPrivate.framebuffer`; vfunc wrappers (`clear`, `draw_*`, `read_pixels_into_bitmap`, etc.); construct-only `framebuffer` property.
- **Dependencies:** framebuffer private/public types, attribute/pipeline/index types.
- **Integration role:** backend-specific framebuffer operations layer used by core framebuffer logic.
- **Risks:** defaults mostly no-op/success, so missing subclass overrides can hide functional gaps.
- **Study notes:** property plumbing binds driver instance to owning framebuffer.

## `sources/desktop/mutter/cogl/cogl/cogl-framebuffer-driver.h`
- **Purpose:** Declares framebuffer-driver class interface.
- **Important symbols/config:** `CoglFramebufferBits`, `CoglFramebufferDriverClass` vfunc contract, wrapper function prototypes.
- **Dependencies:** framebuffer and attribute private headers.
- **Integration role:** contract implementers must satisfy for concrete backend framebuffers.
- **Risks:** struct has typo `parent_cleass` (name only, still ABI-sensitive if changed); subclass completeness is critical.
- **Study notes:** read together with `cogl-framebuffer-driver.c` for default behavior and expectations.

