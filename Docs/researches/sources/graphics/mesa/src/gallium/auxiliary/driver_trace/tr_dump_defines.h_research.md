# Research: sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_dump_defines.h

Source group: `group-020976-a60ff04bbeaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/README`
- **Purpose:** User-facing overview of Gallium trace pipe driver: captures incoming Gallium calls into a trace file.
- **Important config:** `GALLIUM_TRACE=<file>` enables tracing; docs mention `dump.py` for long traces and `trace.xsl` browser visualization.
- **Dependencies:** Operationally tied to `src/gallium/tools/trace/dump.py`, `trace.xsl`, and related remote debug docs.
- **Integration role:** Describes wrapper pattern: create real `pipe_screen`, wrap with `trace_screen_create`, then use wrapped screen/contexts.
- **Risks:** Doc language is old and minimal; may not reflect newer Gallium features/options.
- **Study notes:** Start here to understand runtime activation and expected output artifacts before reading C wrappers.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/enums2names.py`
- **Purpose:** Codegen tool that parses Gallium enum headers and emits C/H enum-to-string helpers (`tr_util_*_name`).
- **Important symbols/config:** `lst_enum_include` is the authoritative required enum list; `-C`/`-H` control output files; supports `-` stdin input.
- **Dependencies:** Python stdlib (`argparse`, `re`, `textwrap`, `signal`); generated code depends on `pipe/p_defines.h` and `pipe/p_video_enums.h`.
- **Integration role:** Feeds trace dumping macros (`trace_dump_arg_enum`, `trace_dump_member_enum`) with stable string conversion functions.
- **Risks:** Parser is regex/line-based (not full C parser), so unusual enum formatting/macros/comments can break extraction; missing enum list entries hard-fail generation.
- **Study notes:** When adding new traced enums, update `lst_enum_include` and regenerate util files together.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_context.c`
- **Purpose:** Main `pipe_context` wrapper layer that logs calls/args/returns and forwards to underlying driver context.
- **Important symbols/config:** `trace_context` struct usage, `TR_CTX_INIT` hook table wiring, `trace_query` wrapper/unwrapper, `seen_fb_state` handling, `trace_dump_is_triggered()` deep-state behavior.
- **Dependencies:** `tr_dump*`, `tr_texture`, `tr_video`, Gallium `pipe_context` API, util helpers (`u_framebuffer`, `u_formats`, hash table/ralloc).
- **Integration role:** Core per-context interception point; complements `tr_screen.c` by wrapping context creation and object lifetimes (queries, sampler views, transfers, shaders, video objects).
- **Risks:** Very large manual wrapper surface is drift-prone as Gallium API evolves; some traces are intentionally lossy (e.g., texture data dumping limits), and threaded-context paths rely on careful `threaded_query(...)->flushed` propagation.
- **Study notes:** Read in clusters: draw/dispatch, state objects, transfers, sync, video; then confirm each hook is wired in `trace_context_create`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_context.h`
- **Purpose:** Defines `trace_context` wrapper type and creation/access helpers.
- **Important symbols/config:** `struct trace_context` fields (`pipe`, state hash tables, `unwrapped_state`, `threaded`, threaded-context callback slots); `trace_context_create[_threaded]`.
- **Dependencies:** `pipe/p_context.h`, `u_threaded_context.h`, hash table/debug/compiler utilities.
- **Integration role:** Shared contract between screen wrapper, texture/video wrappers, and context wrapper implementation.
- **Risks:** Structure fields are tightly coupled to implementation expectations in `tr_context.c`/`tr_screen.c`; changes must stay synchronized.
- **Study notes:** Use this as the map of wrapper-owned state and threaded-context glue points.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_dump.c`
- **Purpose:** Implements trace output backend (XML writer, call framing, synchronization, trigger control).
- **Important symbols/config:** `GALLIUM_TRACE`, `GALLIUM_TRACE_NIR`, `GALLIUM_TRACE_TRIGGER`; global `stream`, `call_mutex`, `dumping`, `trigger_active`; `trace_dump_call_begin/end`.
- **Dependencies:** stdio/stdlib, Mesa util threading/time/debug/string/format APIs, NIR printer.
- **Integration role:** Central serialization layer used by all trace wrappers; enforces call-level locking and XML shape.
- **Risks:** Global mutable state limits composability; `trace_dump_writef` uses fixed 1024-byte buffer (truncation risk for long formatted fragments); trigger-file flow depends on file-system behavior.
- **Study notes:** Follow lifecycle: `trace_dump_trace_begin` -> `trace_dumping_start` -> per-call begin/end -> `atexit` close.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_dump.h`
- **Purpose:** Public API/macros for emitting typed trace data.
- **Important symbols/config:** Dump primitives (`trace_dump_*`) and macro layer (`trace_dump_arg`, `trace_dump_ret`, array/member helpers, enum helpers via `tr_util_*_name`).
- **Dependencies:** `util/compiler.h`, `util/format/u_formats.h`; generated enum-name helpers.
- **Integration role:** Shared abstraction used across context/screen/state/video wrappers to keep output structure consistent.
- **Risks:** Macros evaluate arguments directly; misuse can produce side effects or inconsistent trace formatting.
- **Study notes:** Understand macros first; most wrapper code is thin composition of these macros.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_dump_defines.h`
- **Purpose:** Small inline adapters for dumping frequently used enum-like types.
- **Important symbols/config:** `trace_dump_format`, `trace_dump_chroma_format`, `trace_dump_query_type`, `trace_dump_query_flags`.
- **Dependencies:** util format/chroma/query string helpers, `tr_dump.h`.
- **Integration role:** Bridges raw numeric fields to human-readable enum names inside trace output.
- **Risks:** `trace_dump_query_flags` currently uses `util_str_query_type(...)`, which may not represent flags semantics correctly.
- **Study notes:** Check these helpers whenever new enum/string dump needs are introduced.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_dump_state.c`
- **Purpose:** Serializers for complex Gallium structs (state objects, draw info, queries, video descriptors, etc.).
- **Important symbols/config:** Large family of `trace_dump_*` struct emitters; query-result switch in `trace_dump_query_result`; shader/TGSI/NIR dumping paths.
- **Dependencies:** Gallium `p_state/p_video`, TGSI dump, format helpers, winsys handle types, `tr_util` enum-name helpers.
- **Integration role:** Provides high-fidelity argument/return rendering used by wrappers in `tr_context.c`, `tr_screen.c`, `tr_video.c`.
- **Risks:** High maintenance burden as structs evolve; partial/conditional dumping may hide fields; some outputs intentionally simplified (e.g., masks/swizzles text forms).
- **Study notes:** Pair each wrapper callsite with its serializer to understand exactly what trace data is preserved.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_dump_state.h`
- **Purpose:** Declarations for all high-level state serializer functions.
- **Important symbols/config:** Function inventory effectively defines traceable struct coverage.
- **Dependencies:** Gallium state/shader/video headers.
- **Integration role:** Interface boundary consumed by wrappers and dump helpers.
- **Risks:** Declaration/definition drift can break build quickly; wide surface area requires consistent updates.
- **Study notes:** Use as quick index to locate serialization logic for a given Gallium type.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_public.h`
- **Purpose:** Public entry points for trace wrapping.
- **Important symbols/config:** `trace_screen_create(struct pipe_screen*)`, `trace_enabled(void)`.
- **Dependencies:** Minimal (`util/compiler.h`, forward declarations).
- **Integration role:** External-facing hook for plugging trace driver into Gallium frontend/target.
- **Risks:** Very small API means behavior is mostly implicit in implementation/files around it.
- **Study notes:** This is the stable integration surface; implementation details are in `tr_screen.c`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_screen.c`
- **Purpose:** `pipe_screen` wrapper implementation; logs screen-level ops and wraps created contexts/resources/fences/memory objects.
- **Important symbols/config:** `trace_enabled`, `trace_screen_create`, `SCR_INIT` hook wiring, `trace_screens` hash table, `GALLIUM_TRACE_TC`, zink/lavapipe routing (`MESA_LOADER_DRIVER_OVERRIDE`, `ZINK_TRACE_LAVAPIPE`).
- **Dependencies:** dump/state/texture/context modules, util hash table/debug, full `pipe_screen` API.
- **Integration role:** Top-level wrapper root; installs screen callbacks and arranges context wrapping (normal and threaded).
- **Risks:** Broad callback coverage can miss new driver hooks; some calls intentionally skip tracing to avoid recursive lock issues (notably `resource_destroy`); threaded-context interposition is subtle.
- **Study notes:** Review create/destroy path first, then threaded-context shim (`trace_context_create_threaded`) for multi-thread behavior.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_screen.h`
- **Purpose:** Defines `trace_screen` wrapper struct and accessor.
- **Important symbols/config:** `trace_screen` fields: wrapped `screen`, threaded-context busy callback, `trace_tc` flag; helper `tr_util_mesa_shader_stage_name`.
- **Dependencies:** `pipe/p_screen.h`, threaded-context headers.
- **Integration role:** Shared structural contract between `tr_screen.c` and context/video/texture helpers.
- **Risks:** `trace_tc` and callback pointers must stay aligned with threaded wrapping logic.
- **Study notes:** Use alongside `tr_context.h` to understand screen-context wrapper ownership model.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_texture.c`
- **Purpose:** Wraps transfer and sampler-view objects so tracing can track mapped memory and wrapped object identity.
- **Important symbols/config:** `trace_transfer_create/destroy`, `trace_sampler_view_create/destroy/unwrap`; copies either `threaded_transfer` or `pipe_transfer` depending on `tr_ctx->threaded`.
- **Dependencies:** `u_inlines`, hash/memory helpers, `tr_context.h`, `tr_screen.h`.
- **Integration role:** Support module used by context/video wrappers for map/unmap and sampler-view wrapping.
- **Risks:** Correct struct-size copy depends on threaded flag correctness; error path unmaps transfer immediately, so caller assumptions must match.
- **Study notes:** Focus on resource refcount handling and unwrap semantics used by `set_sampler_views`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_texture.h`
- **Purpose:** Declares texture-related wrapper structs and helper APIs.
- **Important symbols/config:** `trace_sampler_view`, `trace_transfer`, inline casters, create/destroy/unwrap declarations.
- **Dependencies:** Gallium `p_state`, threaded-context types, `tr_screen.h`.
- **Integration role:** Type bridge between context code and texture wrapper internals.
- **Risks:** Wrapper structs mirror low-level Gallium structs; ABI/layout assumptions matter.
- **Study notes:** Use as reference for what wrapper-private fields exist (`map`, underlying pointers, list links).

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_video.c`
- **Purpose:** Wraps `pipe_video_codec` and `pipe_video_buffer` APIs with trace logging and reference-frame unwrapping.
- **Important symbols/config:** `trace_video_codec_create`, `trace_video_buffer_create`; `unwrap_refrence_frames*` deep-copy/unwrap logic by reduced video profile; sampler-view wrapping for per-plane/component views.
- **Dependencies:** video codec/enums headers, `u_video`, `vl_defines`, dump/state/texture/context modules.
- **Integration role:** Extends trace coverage to Gallium video decode/encode/VPP paths and keeps wrapped video resources consistent.
- **Risks:** Manual per-codec picture-desc copying is fragile to struct changes; misspelled `refrence` helpers indicate legacy/manual paths; `process_frame` wrapper returns `0` instead of propagating codec return.
- **Study notes:** Validate each profile-specific picture descriptor path against current Gallium video structs when updating.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/tr_video.h`
- **Purpose:** Declares video wrapper structs/helpers.
- **Important symbols/config:** `trace_video_codec`, `trace_video_buffer` wrappers and inline casts; cached sampler-view arrays for planes/components.
- **Dependencies:** `pipe/p_video_codec.h`, `vl/vl_defines.h`, `tr_context.h`.
- **Integration role:** Shared type/API layer for video wrappers used by context interception code.
- **Risks:** Wrapper lifetime and sampler-view references must stay consistent with underlying video buffer ownership.
- **Study notes:** Read with `tr_video.c` to track how wrapper-local sampler view caches are maintained.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_trace/trace.xsl`
- **Purpose:** XSLT stylesheet to render XML trace files as readable HTML call listings.
- **Important symbols/config:** Templates for `call`, `arg/member`, `ret`, primitive tags (`bool/int/uint/float/enum/ptr/null`), array/struct formatting, multiline string breaker.
- **Dependencies:** XSLT 1.0-capable browser/processor; expects XML schema emitted by `tr_dump.c`.
- **Integration role:** Human inspection frontend for trace artifacts generated via `GALLIUM_TRACE`.
- **Risks:** Presentation-only and intentionally lossy (`bytes` shown as `...`); styling/format assumptions may age poorly in modern browsers.
- **Study notes:** Useful for quick visual triage; for complete data use textual tools (e.g., dump scripts) when bytes/details matter.

