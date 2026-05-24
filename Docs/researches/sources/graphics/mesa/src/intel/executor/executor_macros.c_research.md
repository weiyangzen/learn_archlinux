# Research: sources/graphics/mesa/src/intel/executor/executor_macros.c

Source group: `group-021525-527f0def7305`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/graphics/mesa/src/intel/executor/executor.h

- **Purpose**: Core public interface/types for the Intel `executor` tool. Defines execution context, buffer object model, macro-processing entrypoint, and gen-specific function declarations.
- **Important symbols/config**
  - `executor_bo`: tracked BO slice (`size`, DRM `handle`, CPU `map`, allocation `cursor`, GPU `addr`).
  - `executor_context`: per-dispatch state: device/ISL pointers, fd, backend state (`i915.ctx_id` or `xe.vm_id/queue_id`), BO set (`batch/extra/data/perf`), perf query handles, `batch_start`.
  - `executor_params`: input source + assembled kernel blob (`kernel_bin`, `kernel_size`).
  - `executor_address` + `executor_combine_address()`: address wrapper used by genxml pack macros.
  - Multi-include `executor_genx.h` with `genX(...)` remapping for gfx9/11/12/12.5/20/30.
- **Dependencies**: Intel device info (`intel_device_info`), ISL (`isl_device`), Intel perf query/context APIs, and genxml-generated per-platform symbols via `executor_genx.h`.
- **Integration role**: Shared contract between command submission (`executor_main.c`), macro expansion (`executor_macros.c`), and per-generation batch emitters (`executor_genx.c`).
- **Risks**
  - ABI-like struct layout coupling across C units; field changes can silently break assumptions.
  - `executor_combine_address` ignores `data`/`location`; okay for current model, risky if relocation semantics grow.
- **Study notes**
  - The gen-dispatch strategy is compile-time multi-version, runtime-selected in caller (`genX_call` macro in main).
  - BO model is intentionally simple linear sub-allocation from persistent mapped chunks.

---

## sources/graphics/mesa/src/intel/executor/executor_genx.c

- **Purpose**: Emits GPU command streams for compute execution and perf instrumentation, specialized per gfx generation through `GENX(...)` packing.
- **Important symbols/config**
  - `executor_batch_emit(...)`: central macro that allocates batch dwords and packs genxml command structs; optional Valgrind definedness check.
  - Pipeline/control helpers: `emit_pipe_control()`, `genX(emit_perf_stall)`.
  - Perf command helpers: `genX(emit_mi_report_perf_count)`, `genX(store_register_mem)`.
  - `emit_state_base_address()`: sets base addresses/buffer sizes/MOCS, with version-gated fields (`BindlessSamplerStateMOCS`, `L1CacheControl`).
  - `genX(emit_execute)`: full dispatch sequence:
    - copies kernel into `extra` BO,
    - aligns and records `batch_start`,
    - emits pipeline/select/state setup,
    - chooses `COMPUTE_WALKER` path for `GFX_VERx10 >= 125`, otherwise legacy `MEDIA_INTERFACE_DESCRIPTOR_LOAD + GPGPU_WALKER`,
    - wraps walker with OA begin/end if enabled,
    - closes with `MI_BATCH_BUFFER_END`.
- **Dependencies**: `executor.h` alloc/address APIs, genxml `gen_macros.h` + `genX_pack.h`, ISL MOCS selection, Intel perf begin/end query APIs.
- **Integration role**: Hardware-facing encoder called from `executor_main.c` via runtime generation switch.
- **Risks**
  - Hardcoded execution geometry/thread settings (`MaximumNumberofThreads = 64`, dimensions = 1) may not generalize.
  - Minimal error handling around BO allocation assumptions (relies on `executor_alloc_bytes*` fail-fast).
  - Perf begin/end brackets differ by code path; future edits could accidentally unbalance query lifecycle.
- **Study notes**
  - Clear split between Xe2+ and pre-12.5 walker programming.
  - Uses fixed single-thread dispatch design; tool targets instruction experiments, not full workload scheduling.

---

## sources/graphics/mesa/src/intel/executor/executor_genx.h

- **Purpose**: Declares per-generation emitted functions included multiple times through `genX` macro remapping.
- **Important symbols/config**
  - Declares: `genX(emit_execute)`, `genX(emit_perf_stall)`, `genX(emit_mi_report_perf_count)`, `genX(store_register_mem)`.
  - Guard requires inclusion through `executor.h`.
- **Dependencies**: `executor_context`, `executor_bo` types from `executor.h`; macro expansion mechanism from caller include pattern.
- **Integration role**: Thin bridge enabling one implementation file (`executor_genx.c`) to materialize multiple symbol versions.
- **Risks**
  - Include-order misuse would fail compile (intentional), but macro namespace mistakes can create wrong symbol bindings.
- **Study notes**
  - This is a template header, not a standalone interface in normal include graphs.

---

## sources/graphics/mesa/src/intel/executor/executor_macros.c

- **Purpose**: Expands custom high-level assembly macros (`@mov`, `@read`, etc.) into generation-specific BRW assembly text before assembling.
- **Important symbols/config**
  - Parsing utilities: `parse_args()`, `find_macro_symbol()`, `match_macro_name()`.
  - Macro emitters:
    - `executor_macro_mov`: numeric immediate handling (float bitcast vs integer path), SIMD width varies by `verx10`.
    - `executor_macro_syncnop`: version-specific sync.nop form or no-op on older gens.
    - `executor_macro_eot`: generation-specific EOT send sequence.
    - `executor_macro_id`: lane-id materialization pattern differs for Xe2+.
    - `executor_macro_write` / `executor_macro_read`: emits SEND/UGM memory ops against fixed data BO base (`ec->bo.data.addr`), then syncnop.
  - `executor_apply_macros()`: line-by-line transformer; unknown macro fails hard.
- **Dependencies**: ralloc string builders, BRW assembler expectations, `devinfo->verx10`, and `executor_context` BO address metadata.
- **Integration role**: Source preprocessing stage called from `l_execute()` in main prior to `brw_assemble`.
- **Risks**
  - Parser is whitespace/comment sensitive and simplistic; malformed lines fail at runtime.
  - Uses `g127` scratch register conventions unconditionally; user assembly conflicts are possible.
  - Assumes data BO address fits 32-bit (`assert(ec->bo.data.addr <= 0xFFFFFFFF)`), tightly coupled to fixed virtual map.
- **Study notes**
  - Macro system deliberately small and explicit; easiest extension point is adding new entry in `macros[]`.
  - Version branches mirror ISA/message model shifts (HDC-style vs UGM).

---

## sources/graphics/mesa/src/intel/executor/executor_main.c

- **Purpose**: Main executable implementation: CLI/Lua integration, device/context setup, BO management, shader assemble/dispatch, optional OA counter capture, and output handling.
- **Important symbols/config**
  - Fixed virtual BO layout:
    - `BATCH=0x10000000`, `EXTRA=0x20000000`, `DATA=0x30000000`, `PERF=0x40000000`, each default size `10 MiB`.
  - Global state `E`: device, ISA/ISL, OA option parsing/result state, CSV stream state.
  - Runtime gen dispatch macro `genX_call(...)` keyed by `E.devinfo.verx10`.
  - BO lifecycle: `executor_create_bo`, `executor_destroy_bo`, sub-allocation via `executor_alloc_bytes_aligned`.
  - OA integration:
    - Custom `intel_perf` vtbl adapters mapping perf internals to executor BO model.
    - OA spec parsing (`PROFILE[:COUNTERS]` or counters-only fallback to `ComputeBasic`).
    - Query creation per execute and CSV emission in `executor_perf_finish_query`.
  - Lua API:
    - `execute({src=..., data=...})` compiles/dispatches and returns full data buffer table.
    - `dump(array, count)`.
    - globals: `arg`, `devinfo`.
  - KMD split:
    - i915 path: GEM context + execbuffer/wait.
    - Xe path: VM + exec queue + explicit VM bind and syncobjs.
- **Dependencies**
  - System/lib: Lua, libdrm, mmap/ioctl, getopt.
  - Intel stack: BRW asm/ISA, gen decoder, intel_gem helpers, xe engine query, ISL, intel perf.
- **Integration role**: Orchestrator tying macro expansion, assembly, batch emission, kernel submission, and optional performance telemetry into a scriptable tool.
- **Risks**
  - Large global mutable `E` reduces reentrancy/testability and can hide state-coupling bugs.
  - Lua integer conversions and data indexing have TODO-noted numeric-limit concerns.
  - Returns full 10 MiB/4 table each execute; potentially heavy for scripts.
  - Error path uses `failf(...)->exit(1)`; limited cleanup on intermediate failures.
  - Xe path rebinding/syncobj create-destroy each dispatch may be expensive.
- **Study notes**
  - Strong diagnostic hooks through `INTEL_DEBUG` (`cs`, `bat`, `color`).
  - Manual/help text documents intended user model and macro contract; useful as behavioral spec.
  - OA flow is “one query row per execute()”, with user-selected column ordering preserved.

---

## sources/graphics/mesa/src/intel/executor/meson.build

- **Purpose**: Build definition for `executor` and per-generation static helper libs.
- **Important symbols/config**
  - Generates six static libs from same `executor_genx.c` with `-DGFX_VERx10={90,110,120,125,200,300}`.
  - Main executable sources: `executor_main.c`, `executor_macros.c`.
  - Links all generated per-gen libs into `executor`.
  - `build_by_default: false` on hw libs (built as needed via linkage).
- **Dependencies**: libdrm, Lua, valgrind, BRW asm/genxml/intel decoder/intel dev/intel perf/intel common internal deps.
- **Integration role**: Encodes the multi-target codegen strategy that enables runtime generation switching without JIT-compiling command packers.
- **Risks**
  - Adding new hardware generation requires synchronized updates across Meson list, `executor.h` include remaps, and `genX_call` switch.
  - Symbol visibility hidden; external reuse is not intended.
- **Study notes**
  - Build system structure confirms template-compilation design rather than runtime code generation.

