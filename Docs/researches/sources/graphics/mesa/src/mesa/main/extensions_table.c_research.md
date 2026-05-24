# Research: sources/graphics/mesa/src/mesa/main/extensions_table.c

Source group: `group-021608-88464dc6b6db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/main/errors.c`
- **Purpose:** Core Mesa error/warning/debug reporting path for API validation, internal problems, and `KHR_debug`/`ARB_debug_output` message emission.
- **Important symbols/configuration:** `flush_delayed_errors`, `should_output`, `_mesa_error`, `_mesa_gl_vdebugf`, `_mesa_shader_debug`; env var `MESA_DEBUG`; `MAX_DEBUG_MESSAGE_LENGTH`; context fields like `ErrorValue`, `ErrorDebugCount`, `ErrorDebugFmtString`, `DebugMutex`.
- **Dependencies:** `gl_context`, enum-to-string helpers, debug output subsystem (`_mesa_log_msg`, `_mesa_debug_is_message_enabled`), logging (`mesa_log_if_debug`), OS env option lookup.
- **Integration role:** Central sink used by validation code across `main/` and elsewhere to set GL error state (`glGetError`) and optionally mirror errors to debug channels.
- **Risks:** `should_output` uses static cached debug flag (process-global, coarse behavior); `_mesa_error` uses one static message ID for many errors (reduced filtering granularity); oversized formatted messages hit `assert` + early return (can skip setting `ErrorValue` in that path).
- **Study notes:** Distinguish three layers: `glGetError` state (`ctx->ErrorValue`), stderr/dev logging (`mesa_log_if_debug`), and structured debug callbacks (`_mesa_log_msg`).

### `sources/graphics/mesa/src/mesa/main/errors.h`
- **Purpose:** Public declarations/macros for Mesa internal error/debug helpers.
- **Important symbols/configuration:** `_mesa_warning`, `_mesa_problem`, `_mesa_error`, `_mesa_gl_debug[f]`, `_mesa_shader_debug`, `_mesa_perf_debug` macro.
- **Dependencies:** Mesa enums/types (`menums.h`, `glheader.h`), `PRINTFLIKE` annotations for compile-time format checking.
- **Integration role:** Shared contract for callers across Mesa subsystems; `_mesa_perf_debug` gates perf messages on `GL_CONTEXT_FLAG_DEBUG_BIT`.
- **Risks:** `_mesa_perf_debug` uses a per-callsite static `msg_id`; behavior depends on macro expansion site identity.
- **Study notes:** Good map of “which API to call” by message type (warning/problem/error/perf/debug output).

### `sources/graphics/mesa/src/mesa/main/es1_conversion.c`
- **Purpose:** OpenGL ES 1.x fixed-point/alt-entry compatibility shims that convert arguments and forward to float/double Mesa core functions.
- **Important symbols/configuration:** Many `_mesa_*x` / `_mesa_*xv` wrappers; repeated fixed-point scale factor `65536.0f`; parameter-validation branches for ES1 enums.
- **Dependencies:** Large set of state modules (`fog`, `light`, `texparam`, `matrix`, etc.), current-context lookup, `_mesa_error` for validation failures.
- **Integration role:** Compatibility bridge layer so ES1 fixed-point entrypoints reuse common float-based implementation.
- **Risks:** Conversion precision/rounding and potential overflow in `float<->fixed` transforms; correctness depends on per-`pname` “convert vs passthrough” decisions (easy regression surface); many manual switch tables.
- **Study notes:** Audit by pattern: (1) enum validation, (2) number of params, (3) whether values are scaled or treated as enums/booleans.

### `sources/graphics/mesa/src/mesa/main/eval.c`
- **Purpose:** Implements legacy evaluator/map APIs (`glMap1/2*`, `glGetMap*`, `glMapGrid*`) including control-point storage and initialization.
- **Important symbols/configuration:** `_mesa_evaluator_components`, `get_1d_map/get_2d_map`, `_mesa_copy_map_points*`, `map1/map2`, `_mesa_GetnMap*ARB`, `_mesa_init_eval`, `_mesa_free_eval_data`; `MAX_EVAL_ORDER`.
- **Dependencies:** `gl_context` eval/evalmap state, VBO exec hook `vbo_exec_update_eval_maps`, vertex flush path, Mesa error path.
- **Integration role:** Owns evaluator state lifecycle in context init/free and provides API entrypoints for legacy fixed-function evaluators.
- **Risks:** OOM in map-copy helpers yields `NULL` points without explicit `GL_OUT_OF_MEMORY` here; heavy reliance on manual stride/order validation; latent typo-level issues in error strings can hinder debugging.
- **Study notes:** Key mental model: map APIs copy user memory into contiguous internal buffers, then eval enable/dispatch consumes `ctx->EvalMap` + grid metadata in `ctx->Eval`.

### `sources/graphics/mesa/src/mesa/main/eval.h`
- **Purpose:** Header for evaluator helpers and eval-state lifecycle functions.
- **Important symbols/configuration:** `_mesa_evaluator_components`, four `_mesa_copy_map_points*` helpers, `_mesa_init_eval`, `_mesa_free_eval_data`.
- **Dependencies:** `dd.h`, `gl_context` declarations via included headers.
- **Integration role:** Narrow interface used by evaluator API implementation and context setup/teardown.
- **Risks:** Copy helpers return raw heap buffers; callers must handle `NULL` and ownership correctly.
- **Study notes:** Treat as ownership boundary definition for evaluator control-point buffers.

### `sources/graphics/mesa/src/mesa/main/extensions.c`
- **Purpose:** Runtime extension enablement policy: defaults, user overrides, extension string construction, and enabled-extension enumeration.
- **Important symbols/configuration:** `_mesa_one_time_init_extension_overrides`, `_mesa_override_extensions`, `_mesa_init_extensions`, `_mesa_make_extension_string`, `_mesa_get_extension_count`, `_mesa_get_enabled_extension`; env vars `MESA_EXTENSION_MAX_YEAR` and override string input.
- **Dependencies:** `_mesa_extension_table` metadata, `gl_extensions` layout, context version/API, utility libc routines (`bsearch`, `qsort`, `strtok`), `_mesa_problem/_mesa_debug`.
- **Integration role:** Central policy engine translating driver capability bits + API/version constraints + env overrides into advertised extension surface.
- **Risks:** Offset-bytes indexing assumes packed boolean layout semantics; override parsing is destructive (`strtok`) and not thread-safe on shared strings (mitigated by local copy); unknown-extension handling capped at 16 entries.
- **Study notes:** Two-step support test is critical: capability bit **and** minimum version in table for current API.

### `sources/graphics/mesa/src/mesa/main/extensions.h`
- **Purpose:** Public definitions for extension table schema and extension-query helpers.
- **Important symbols/configuration:** `struct mesa_extension`, `_mesa_extension_table`, `MESA_EXTENSION_*` enum generation, `_mesa_has_<ext>` inline generators, override globals.
- **Dependencies:** `mtypes.h` (API/version and `gl_extensions` layout), `extensions_table.h` macro list.
- **Integration role:** Compile-time glue tying string names, driver capability fields, API version gates, and helper predicates together.
- **Risks:** Macro-generated API is sensitive to `extensions_table.h` correctness; typo in `_mesa_init_extensions` parameter name (`extentions`) is harmless but noisy.
- **Study notes:** Read this with `extensions_table.h` side-by-side; that file is the canonical data source.

### `sources/graphics/mesa/src/mesa/main/extensions_table.c`
- **Purpose:** Materializes `_mesa_extension_table` from macro list into concrete runtime metadata.
- **Important symbols/configuration:** `o(x)` offset macro; `EXT(...)` expansion mapping name/offset/version/year into `mesa_extension` entries.
- **Dependencies:** `main/extensions.h`, `extensions_table.h`.
- **Integration role:** Data backbone consumed by lookup/sorting/advertisement logic in `extensions.c`.
- **Risks:** Any mismatch between `driver_cap` field names and `struct gl_extensions` members becomes silent metadata bugs.
- **Study notes:** Pure data-generation unit; behavior changes mostly come from editing `extensions_table.h`.

### `sources/graphics/mesa/src/mesa/main/extensions_table.h`
- **Purpose:** Master extension manifest (alphabetized) with per-extension driver-cap field mapping and minimum API versions.
- **Important symbols/configuration:** `EXT(name_str, driver_cap, gll_ver, glc_ver, gles_ver, gles2_ver, yyyy)` rows; constants `GLL/GLC/ES1/ES2=0`, `x=~0` sentinel.
- **Dependencies:** Included by multiple macro-expansion sites (`extensions.c/.h/.c`).
- **Integration role:** Single source of truth for extension naming, exposure gates, and chronology used for extension-string ordering.
- **Risks:** Manual edits can break alphabetical invariant, map wrong capability field, or misstate version/year (directly affects advertised API contract).
- **Study notes:** Understand special `driver_cap` values like `dummy_true` vs real capability bits; they control disablability and default behavior.

### `sources/graphics/mesa/src/mesa/main/externalobjects.c`
- **Purpose:** Implements EXT/NV external object interop: memory objects, semaphore objects, import paths (FD/Win32), and texture storage backed by external memory.
- **Important symbols/configuration:** alloc/delete helpers for `gl_memory_object` and `gl_semaphore_object`; `DummySemaphoreObject`; `create_real_semaphore`; `texstorage_memory*` / `texturestorage_memory*`; wait/signal paths using `fence_server_sync/signal`.
- **Dependencies:** Mesa object/hash/context systems, texture storage validators, Gallium `pipe_screen/pipe_context` interop hooks, platform handle types, extension feature checks (`_mesa_has_EXT_*`, `_mesa_has_NV_*`).
- **Integration role:** Bridge from GL entrypoints to driver winsys resource/fence import and synchronization semantics.
- **Risks:** `size` argument in import helpers is not locally validated/used; `srcLayouts/dstLayouts` are accepted but unused; in Win32 semaphore import, error on unsupported timeline import does not immediately return in shown code path; frequent heap allocs in wait/signal hot paths.
- **Study notes:** Lifecycle pattern is key: name generation -> placeholder object -> import real handle -> immutable/use in storage/sync -> hash-based deletion.

### `sources/graphics/mesa/src/mesa/main/externalobjects.h`
- **Purpose:** Lookup helpers and deletion declarations for memory/semaphore objects.
- **Important symbols/configuration:** `_mesa_lookup_*` and `_mesa_lookup_*_locked` inline helpers over shared hash tables.
- **Dependencies:** `gl_context` shared-object hashes, hash API.
- **Integration role:** Small utility header centralizing object retrieval semantics across interop code.
- **Risks:** Correct lock discipline is on callers (`locked` vs unlocked variants); ID `0` always treated as invalid/null.
- **Study notes:** Useful for tracing object-lookup behavior and when API calls silently no-op on unknown names.

