# Research: sources/graphics/mesa/src/gallium/auxiliary/driver_ddebug/dd_context.c

Source group: `group-020974-13527f4e7b48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_ddebug/dd_context.c`
- Purpose: Implements the `pipe_context` wrapper layer for Gallium ddebug, forwarding real driver calls while snapshotting mutable draw/compute state for later hang diagnostics and call dumps.
- Important symbols/config:
- `safe_memcpy`: defensive copy helper (`NULL` source => zero-fill), used heavily for state arrays and unbind ranges.
- `DD_CSO_*` macros: generate create/bind/delete wrappers for immutable CSOs (`blend`, `rasterizer`, `dsa`, `sampler`, `vertex_elements`).
- `DD_SHADER` / `DD_SHADER_NOCREATE`: shader wrappers that duplicate TGSI tokens for debug-lifetime safety.
- `dd_context_create`: installs function-table hooks via `CTX_INIT`, initializes log context, worker thread (`dd_thread_main`), and state defaults.
- `dd_context_destroy` / `dd_thread_join`: orderly async thread teardown, optional log-page dump when `DD_DUMP_ALL_CALLS`.
- Dependencies: `dd_pipe.h` core structs/macros, TGSI parser helpers (`tgsi_dup_tokens/free_tokens`), Mesa util threading/log/list helpers, underlying `pipe_context` implementation.
- Integration role: Bridge between screen wrapper (`dd_screen_context_create`) and draw wrapper (`dd_init_draw_functions`); owns shared state (`dctx->draw_state`) consumed by asynchronous record dumps in `dd_draw.c`.
- Risks:
- Wrappers assume underlying function pointers exist when installed; correctness depends on `CTX_INIT` gating.
- State copies rely on fixed-size arrays and consistent slot counts; mismatches can silently corrupt dump fidelity.
- Partial coverage: some setters (e.g., `set_patch_vertices`, window rectangles) forward without mirrored state fields, limiting dump completeness.
- Study notes: Good entry point for “what state is captured vs only forwarded”; compare with `dd_copy_draw_state` in `dd_draw.c` to see which fields are actually persisted per record.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_ddebug/dd_draw.c`
- Purpose: Records draw/dispatch/resource/transfer calls, snapshots state, watches fences asynchronously for hangs, and emits per-call dump files.
- Important symbols/config:
- Dump utilities: `dd_get_debug_filename_and_mkdir`, `dd_write_header`, `dd_dump_*` family, `dd_dump_call` switch.
- Hang pipeline: `dd_before_draw` (pre-fences + enqueue), `dd_after_draw` (post-fence + callback), worker `dd_thread_main` (wait/timeout/report/free), `dd_report_hang` (triage table + per-record dumps + driver state + dmesg).
- Record lifecycle: `dd_create_record`, `dd_add_record`, `dd_free_record`, `dd_unreference_copy_of_call`.
- State copy/unref: `dd_init_copy_of_draw_state`, `dd_copy_draw_state`, `dd_unreference_copy_of_draw_state`.
- Config effects (from `dd_screen`): timeout behavior, `flush_always`, `skip_count`, `dump_mode`, `transfers`.
- Dependencies: `dd_pipe.h` data model, util queue fence + C11 threading primitives, TGSI scan/parse for shader/viewport introspection, OS/process/time/file helpers.
- Integration role: Provides most `pipe_context` execution hooks via `dd_init_draw_functions`; consumes state tracked by `dd_context.c`; outputs artifacts under `DD_DIR`.
- Risks:
- Debug overhead is high (state copy, refs, fences, file IO, possible per-call flushes).
- `clear_buffer` stores raw `clear_value` pointer, not deep-copied bytes; dump-time reads may observe invalid/stale memory.
- Some dump handlers are TODO (`clear_texture`, `clear_render_target`, `clear_depth_stencil`, `generate_mipmap`) reducing forensic detail.
- Hang response is process-terminating (`exit(1)`), intentionally disruptive.
- Study notes: To understand false positives/latency, follow timeout logic in `dd_thread_main` and fence placement in `dd_before_draw`/`dd_after_draw`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_ddebug/dd_pipe.h`
- Purpose: Central internal ABI for ddebug: wrapper structs, call-record schemas, state snapshot containers, helper casts, and function declarations.
- Important symbols/config:
- `dd_screen`: runtime options (`timeout_ms`, `dump_mode`, `flush_always`, `transfers`, `verbose`, `skip_count`, `apitrace_dump_call`).
- `dd_context`: wrapped context, live `draw_state`, async record queue/thread synchronization fields.
- `dd_call` + `enum call_type`: discriminated union describing captured API operations.
- `dd_draw_state` / `dd_draw_state_copy`: live references vs owned snapshot storage.
- `CTX_INIT` macro: assigns wrapper function pointers only when backend implements member.
- Dependencies: Gallium `pipe_*` headers, Mesa util threading/list/log/queue helpers, `dd_util.h`.
- Integration role: Contract between `dd_screen.c` (screen/context creation), `dd_context.c` (state wrappers), and `dd_draw.c` (recording/dumping/hang detection).
- Risks:
- Union-based call storage requires strict init/unref discipline; missing branch handling leaks refs or prints garbage.
- `dd_draw_state` size/complexity (~large) impacts memory and copy costs per call.
- Study notes: Treat this file as the schema map; when adding new wrapped calls, update `enum call_type`, `dd_call.info`, dump switch, copy/unref paths.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_ddebug/dd_public.h`
- Purpose: Minimal public entry point exposing screen wrapping API.
- Important symbols/config:
- `ddebug_screen_create(struct pipe_screen *screen)`: returns original screen if disabled, or wrapped ddebug screen.
- Dependencies: forward declaration of `pipe_screen`; `PUBLIC` export macro from Mesa build environment.
- Integration role: External callers use this header to opt into ddebug without depending on internal structures.
- Risks: Very thin API; behavior/configuration is environment-driven (`GALLIUM_DDEBUG`, parsed in `dd_screen.c`) and not explicit in function signature.
- Study notes: Pair with `dd_screen.c` to understand operational modes and side effects.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_ddebug/dd_screen.c`
- Purpose: Implements `pipe_screen` wrapper and environment-option parsing; creates debug contexts and forwards most screen/resource/fence operations.
- Important symbols/config:
- `ddebug_screen_create`: parses `GALLIUM_DDEBUG` tokens (`timeout`, `always`, `apitrace <call#>`, `flush`, `transfers`, `verbose`) and `GALLIUM_DDEBUG_SKIP`.
- `dd_screen_context_create`: forces `PIPE_CONTEXT_DEBUG`, wraps backend context via `dd_context_create`.
- Resource wrappers reset returned object’s `screen` pointer to wrapper screen (`resource_create/from_handle/...`, `create_vertex_state`).
- Capability passthrough copies: `caps`, `compute_caps`, `shader_caps`, `nir_options`.
- Parsing helpers: `skip_space`, `match_word`, `match_uint`.
- Dependencies: `dd_pipe.h`, `dd_public.h`, Mesa debug option helpers, standard C parsing/stdio.
- Integration role: Top-level activation and configuration hub; controls whether draw/transfer recording and hang detection are active and how aggressive they are.
- Risks:
- Invalid option combinations/process arguments call `exit(1)`; `help` path exits process intentionally.
- Wrapping correctness depends on consistently rebinding ownership pointers (`res->screen`, `state->screen`) to wrapper.
- Potential subtle forwarding bug surface if a new `pipe_screen` callback is added upstream but not wrapped/copied here.
- Study notes: This is the operational control plane; verify environment variables first when diagnosing unexpected dump behavior/perf.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/driver_ddebug/dd_util.h`
- Purpose: Shared utility declarations/constants for dump file naming and metadata writing.
- Important symbols/config:
- `DD_DIR` = `"ddebug_dumps"` output directory under `$HOME`.
- Declarations: `dd_get_debug_filename_and_mkdir`, `dd_get_debug_file`, `dd_parse_apitrace_marker`, `dd_write_header`.
- Dependencies: stdio and `pipe_screen` forward usage.
- Integration role: Utility boundary used by both context/draw paths for consistent dump file creation and headers.
- Risks: Small surface; main risk is callers assuming file operations always succeed.
- Study notes: Implementation lives in `dd_draw.c` for these declarations; this header keeps cross-file coupling minimal.

