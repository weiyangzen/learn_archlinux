# Research: sources/graphics/mesa/src/freedreno/computerator/meson.build

Source group: `group-020916-2205db059d2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/computerator/README.rst`

- **Purpose:** Defines Computerator as a lightweight Freedreno compute-shader assembly runner for instruction-level experimentation without full compiler/driver stack complexity.
- **Key configuration surface:** Header directives drive runtime setup: `@localsize`, `@buf`, `@const`, `@invocationid`, `@wgid`, `@numwg`. Buffer header order defines `g[]` indexing.
- **Integration role:** Serves as the user contract that maps assembly annotations to backend behavior in `main.cc` + generation-specific emit code.
- **Dependencies implied:** IR3 assembler syntax, Freedreno compute execution path, register naming conventions (`rN`, `cN`), SSBO semantics.
- **Risks/constraints:** `@wgid` requires high registers (`r48+`), buffer sizes are in dwords, and misuse of register bindings can silently produce wrong results.
- **Study notes:** The example plus `--groups=X,Y,Z` usage is the fastest path to understand end-to-end data flow (header -> constants/regs -> memory writeback).

## `sources/graphics/mesa/src/freedreno/computerator/a4xx.cc`

- **Purpose:** Implements the A4xx backend (`assemble`, `disassemble`, `emit_grid`) by assembling IR3 compute kernels and emitting A4 packet streams.
- **Important symbols/config:**
  - `struct a4xx_backend` stores compiler/device.
  - `cs_program_emit()` programs SP/HLSQ/TP state and shader BO.
  - `emit_const()` uploads constants and patches buffer-address slots via `kernel->buf_addr_regs`.
  - `cs_ibo_emit()` programs SSBO state and size metadata.
  - `a4xx_emit_grid()` writes NDRANGE + `CP_EXEC_CS`.
- **Dependencies:** `ir3_compiler`, `ir3_asm_*`, Freedreno ringbuffer packet macros (`OUT_PKT*`, `OUT_RING`, `OUT_RELOC`), `fd4_hw` register definitions.
- **Integration role:** Concrete backend selected by `main.cc` when `fd_dev_gen()==4`; consumes `kernel` metadata produced by parser/assembler.
- **Risks:** Hardcoded register values and `#if 1` branches indicate tuning/bring-up assumptions; constant patching relies on correct register index math; no explicit cache flush TODO remains.
- **Study notes:** Track data path: shader variant info (`max_reg`, `constlen`, `has_ssbo`) -> register programming -> dispatch packets; compare with A6xx for architectural evolution.

## `sources/graphics/mesa/src/freedreno/computerator/a6xx.cc`

- **Purpose:** Implements templated A6xx/A7xx/A8xx compute backend with richer state programming, UAV/UBO handling, cache flush, and optional perf-counter sampling.
- **Important symbols/config:**
  - `struct a6xx_backend`: compiler/device/dev-info, sequence/control memory, perf counter state.
  - `cs_restore_emit<CHIP>()`: restore magic/SP state.
  - `cs_program_emit_regs<CHIP>()`: core compute stage setup (thread size, const config, sysval bindings, pvtmem).
  - `cs_const_emit<CHIP>()`: mutates immediate constants with `numwg` and buffer IOVA addresses.
  - `cs_uav_emit<CHIP>()` and `cs_ubo_emit()`: descriptor/state upload for UAV/UBO buffers.
  - `cache_flush<CHIP>()` + `event_write<CHIP>()`: synchronization via timestamped events and waits.
  - `a6xx_emit_grid<CHIP>()`: full dispatch path plus optional perf snapshots.
- **Dependencies:** `fd6_hw/fd6_pack` packet builders, `fdl6_buffer_view_init`, `fd_dev_info` feature flags (`has_lpac`, cache size), IR3 variant metadata, Freedreno BO/ringbuffer APIs.
- **Integration role:** Main compute backend for gen 6/7/8 selected in `main.cc`; only backend exposing `set_perfcntrs/read_perfcntrs`.
- **Risks:** `imm_state->values` is modified in place (state reuse assumptions), perf/query BO lifecycle is minimally managed, many chip-conditional branches can regress silently per generation.
- **Study notes:** Read in this order: `a6xx_emit_grid` -> `cs_*_emit` helpers -> `cache_flush`; this reveals full command stream assembly and perf instrumentation flow.

## `sources/graphics/mesa/src/freedreno/computerator/ir3_asm.cc`

- **Purpose:** Bridge from textual IR3 assembly input to executable kernel object + optional disassembly.
- **Important symbols/config:**
  - `ir3_asm_assemble()`: allocates `ir3_kernel`, calls `ir3_parse_asm`, copies parsed kernel metadata into generic `kernel`, allocates shader BO, uploads binary.
  - `ir3_asm_disassemble()`: wraps `ir3_shader_disasm_options`.
- **Dependencies:** IR3 parser/compiler/shader interfaces, Freedreno BO allocation/upload/dump marking.
- **Integration role:** Shared by A4xx/A6xx backends as assembly front-end.
- **Risks:** Process exits via `errx` on parse failure; BO size uses `v->info.size` and assumes parser/compiler correctness.
- **Study notes:** This file defines the canonical transfer point where parser-derived metadata (`buf_types`, sizes, addr regs, init data) becomes backend-consumable launch state.

## `sources/graphics/mesa/src/freedreno/computerator/ir3_asm.h`

- **Purpose:** Declares `ir3_kernel` wrapper and assembly/disassembly API.
- **Important symbols/config:** `struct ir3_kernel` embeds generic `kernel` plus IR3-specific fields (`info`, `backend`, variant pointer, binary pointer); `define_cast(kernel, ir3_kernel)` provides unchecked cast helper.
- **Dependencies:** `main.h`, IR3 parser/shader headers.
- **Integration role:** Type bridge between generic frontend/backend API and IR3 implementation details.
- **Risks:** Cast macro is unsafe if wrong type is passed; ownership/lifetime of `bin`/`v` is implicit.
- **Study notes:** Use this header to understand which metadata backends can rely on beyond the generic `kernel` fields.

## `sources/graphics/mesa/src/freedreno/computerator/main.cc`

- **Purpose:** CLI entrypoint for assembly ingestion, optional disassembly, GPU dispatch, buffer dump, and optional perf counter reporting.
- **Important symbols/config:**
  - CLI flags: `--disasm`, `--disasm-print-raw`, `--file`, `--groups`, `--perfcntr`.
  - Counter mapping: `parse_perfcntrs()` + `setup_counter()` bind countable names to hardware counter registers/selectors.
  - Backend selection by `fd_dev_gen()` (`a4xx_init`, `a6xx_init<A6XX/A7XX/A8XX>`).
  - Buffer provisioning from parsed kernel metadata, including optional init data uploads.
- **Dependencies:** libdrm/freedreno device/pipe/submit/fence APIs, IR3 disasm options, perfcntr database (`freedreno_perfcntr.h`).
- **Integration role:** Orchestrator tying parser, backend, memory setup, dispatch, result readback, and perf output into one tool.
- **Risks:** Limited argument validation, early return when `grid[0]==0` (disasm-only mode), no explicit cleanup path for many allocations/BOs, assumes host locale `en_US.UTF-8`.
- **Study notes:** Execution pipeline is linear and clear: parse args -> open GPU -> assemble -> allocate/init buffers -> dispatch -> wait -> dump outputs/perf.

## `sources/graphics/mesa/src/freedreno/computerator/main.h`

- **Purpose:** Defines shared frontend/backend contracts and core data structures.
- **Important symbols/config:**
  - `MAX_BUFS 4` hard-limits exposed buffers.
  - `struct kernel` contains launch metadata and runtime BO handles.
  - `struct perfcntr` encapsulates selected hardware counter + countable selector.
  - `struct backend` virtual interface (`assemble`, `disassemble`, `emit_grid`, optional perf APIs).
  - `COND` and `define_cast` utility macros.
- **Dependencies:** Freedreno DRM/ringbuffer/common hw headers, IR3 assembler enums/types.
- **Integration role:** ABI-like boundary all backend implementations conform to.
- **Risks:** Static limits (`MAX_BUFS`) and untyped casts can constrain/extensibility and safety.
- **Study notes:** Start here before backend files; it defines exactly what state must be produced by parser and consumed by emitters.

## `sources/graphics/mesa/src/freedreno/computerator/meson.build`

- **Purpose:** Build recipe for the `computerator` executable within Mesa’s Freedreno tooling.
- **Important symbols/config:**
  - `computerator_files` includes core sources plus generated XML header files and parser output.
  - Custom warning suppressions in `computerator_cpp_args`.
  - Links against Freedreno DRM/IR3/layout/perf/common libs and depends on `libdrm`, `mesautil`, and `nir` headers.
  - `build_by_default` / `install` gated by `with_tools.contains('freedreno')`.
- **Dependencies:** Mesa build graph targets (`freedreno_xml_header_files`, `ir3_parser`, libraries/deps variables).
- **Integration role:** Ensures tool is built only when Freedreno tools are enabled, with correct internal library linkage.
- **Risks:** Warning suppressions may hide genuine issues; implicit dependence on generated parser/header targets can break if upstream build wiring changes.
- **Study notes:** Useful for mapping compile/link boundaries and understanding why NIR appears despite no direct use in source.

