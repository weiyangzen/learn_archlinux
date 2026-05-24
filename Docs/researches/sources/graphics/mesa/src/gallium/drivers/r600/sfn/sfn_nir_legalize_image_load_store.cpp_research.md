# Research: sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_legalize_image_load_store.cpp

Source group: `group-021113-2706d5cf13e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_alugroup.h`
- **Purpose:** Declares `AluGroup`, the ALU clause container/scheduling unit (up to 5 ALU slots) for r600 backend IR.
- **Important symbols/config:** `Slots` (`std::array<AluInstr*,5>`), slot masks (`m_free_slots`, `s_all_slot_mask`), chip-class globals (`s_chip_class`, `s_max_slots`), read-port tracking (`AluReadportReservation`), LDS/addr/predicate flags, `require_push()`, `fix_last_flag()`.
- **Dependencies:** `sfn_instr_alu.h`, `sfn_alu_readport_validation.h`, visitor interfaces from `Instr`.
- **Integration role:** Central to ALU packing, read-port legality, clause boundaries (`end_group()`), and source replacement during optimization/scheduling.
- **Risks:** Header only; heavy mutable state and static globals imply ordering/thread-safety sensitivity if backend is used concurrently.
- **Study notes:** Follow corresponding `.cpp` for slot assignment policy, trans/vec placement rules, and `update_readport_reserver*` behavior.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_controlflow.cpp`
- **Purpose:** Implements `ControlFlowInstr` and `IfInstr` behavior, printing, parsing, and nesting semantics.
- **Important symbols/config:** `CFType` printing/parsing; `nesting_corr()` / `nesting_offset()`; `promote_alu_cf(cf_alu -> cf_alu_push_before)`; `IfInstr::slots()` (literal predicate may need 2 slots).
- **Dependencies:** `sfn_instr_controlflow.h`, `AluInstr`, stream parsing helpers.
- **Integration role:** Represents non-ALU structural flow in IR and participates in CFG depth tracking and scheduler block boundaries.
- **Risks:** `cf_pop`/`cf_push` print as `"GDS"` (likely unintended); `from_string` handles only subset of CF tokens.
- **Study notes:** Compare nesting methods with live-range scope logic in `sfn_liverangeevaluator.cpp`.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_controlflow.h`
- **Purpose:** Declares control-flow IR nodes `ControlFlowInstr` and `IfInstr`.
- **Important symbols/config:** `CFType` enum (ALU/TEX/VTX/loop/if/wait forms), `end_block()` overrides, parsing entry points (`from_string`).
- **Dependencies:** `sfn_instr_alu.h` for predicate instruction type.
- **Integration role:** API used by instruction factory, scheduler, and live-range evaluator for block/scope transitions.
- **Risks:** API permits only specific ALU CF promotion path; misuse could violate assert contracts.
- **Study notes:** `IfInstr` embeds predicate `AluInstr*`; ownership/lifetime assumptions matter during cloning/replacement.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_export.cpp`
- **Purpose:** Implements export/writeout-family instructions (`ExportInstr`, `ScratchIOInstr`, `StreamOutInstr`, `MemRingOutInstr`, `EmitVertexInstr`, `WriteTFInstr`).
- **Important symbols/config:** export types (`param/pos/pixel`), last-export flag, scratch addressing (`@addr[size]`), stream-out opcode selection by gfx level, mem-ring write kinds (`WRITE`, `WRITE_IDX`, `WRITE_ACK`, `WRITE_IDX_ACK`).
- **Dependencies:** `sfn_instr_export.h`, `sfn_valuefactory.h`, opcode/constants from backend headers.
- **Integration role:** Bridges IR to shader outputs, scratch memory IO, transform feedback, and ring writes.
- **Risks:** `ExportInstr::type_from_string` is stubbed (always `param`); `MemRingOutInstr::from_string` passes `index->as_register()` even when `index` can be null for non-indexed types.
- **Study notes:** Check parser/serializer symmetry carefully; this file mixes many instruction families and parse formats.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_export.h`
- **Purpose:** Declares output/memory-write instruction classes.
- **Important symbols/config:** Base `WriteOutInstr(RegisterVec4)`, per-class readiness/print/parse methods, channel mask queries (`allowed_src_chan_mask`), ring and RAT-style metadata fields.
- **Dependencies:** `sfn_instr.h`, `ValueFactory`, GPU opcode enums/types.
- **Integration role:** Type contracts used by visitors, parser (`InstrFactory`), live-range analysis, and code emission.
- **Risks:** Several classes rely on optional pointers (`m_address`, `m_export_index`) with assert-based safety.
- **Study notes:** `MemRingOutInstr::index_reg()` assumes non-null index; consumers must guard by write type.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_fetch.cpp`
- **Purpose:** Implements fetch-family instructions and parsing: generic `FetchInstr`, `QueryBufferSizeInstr`, `LoadFromBuffer`, `LoadFromScratch`.
- **Important symbols/config:** fetch flags bitset (`WQ/UCF/SRF/BNS/AC/TC/VPM/UNCACHED/INDEXED`), format table `s_data_format_map`, token parsers for params (`MFC`, `ARRB`, `ARRS`, `ES`).
- **Dependencies:** `sfn_instr_fetch.h`, `sfn_valuefactory.h`, ALU defines/constants.
- **Integration role:** Handles buffer/scratch load IR, text serialization, and readiness/dependency tracking for scheduler.
- **Risks:** Debug `std::cerr` in parser; map appears to contain a suspicious duplicated key/value pair around `11_11_10F`; parsing assumes strict token structure.
- **Study notes:** `AddrResolver` in `LoadFromScratch` is key for deciding literal-vs-indexed scratch addressing semantics.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_fetch.h`
- **Purpose:** Declares fetch instruction APIs and subclasses.
- **Important symbols/config:** enums `EFlags`, `EPrintSkip`; source/resource fields; one-slot instruction model; parse entrypoints.
- **Dependencies:** `sfn_instr.h`, `ValueFactory`, backend fetch enums.
- **Integration role:** Common abstraction for all fetch-like reads used by memory/image/texture lowering paths.
- **Risks:** `src()` accessor asserts non-null; callers must ensure source is configured (not true for some construction phases).
- **Study notes:** `InstrWithVectorResult` inheritance gives shared destination/resource handling with texture instructions.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_lds.cpp`
- **Purpose:** Implements LDS pseudo-instructions (`LDSReadInstr`, `LDSAtomicInstr`) and lowering-to-ALU split.
- **Important symbols/config:** `split()` expansion into `DS_OP_*` ALU plus `LDS_OQ_A_POP` moves; LDS group flags (`alu_lds_group_start/end`, `alu_lds_address`); component-pruning in `remove_unused_components`.
- **Dependencies:** `sfn_instr_lds.h`, `sfn_instr_alu.h`, debug/value helpers.
- **Integration role:** Converts higher-level LDS ops into scheduler-consumable ALU sequences with required dependency chaining.
- **Risks:** `do_ready()` is intentionally unreachable (must be lowered first); `remove_unused_components` return logic is non-obvious and easy to misread.
- **Study notes:** Replacement logic in `LDSAtomicInstr::replace_source` encodes important constraints (kcache count, indirect constants, array pins).

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_lds.h`
- **Purpose:** Declares LDS read/atomic IR wrappers before lowering.
- **Important symbols/config:** `split(...)` contract for both classes, source/dest accessors, `replace_dest`/`replace_source`.
- **Dependencies:** `sfn_instr_alu.h`, `sfn_valuefactory.h`.
- **Integration role:** Intermediate representation used before scheduler/live-range phases.
- **Risks:** These types are not scheduler-ready; pipeline must guarantee split/lowering first.
- **Study notes:** Good entry point for understanding LDS transformation boundaries in SFN backend.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_mem.cpp`
- **Purpose:** Implements memory-related IR and NIR lowering emitters for `GDSInstr` and `RatInstr` (atomics, SSBO, image load/store/size/samples, global store).
- **Important symbols/config:** opcode mapping helpers (`get_opcode*`, `get_rat_opcode*`), chip-class bifurcation (<CAYMAN vs CAYMAN+), ACK/wait flow (`cf_wait_ack` + follow-up fetch), resource offset handling.
- **Dependencies:** NIR intrinsic headers, `sfn_shader`, ALU/fetch/tex instruction classes, virtual value helpers.
- **Integration role:** Main translation layer from NIR memory intrinsics to r600 backend IR sequences.
- **Risks:** `GDSInstr::is_equal_to` calls `sfn_value_equal` but ignores return value for `m_dest`; `RatInstr::is_equal_to` is stub/assert(0); many pathways rely on strict assumptions about formats/components and hardware generation.
- **Study notes:** For correctness, trace each `emit_*` path with stage/chip preconditions and ACK ordering.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_mem.h`
- **Purpose:** Declares GDS and RAT memory instruction classes and NIR emit entry points.
- **Important symbols/config:** `RatInstr::ERatOp` enum (store/atomic return variants), ack/mark flags, resource-indirect update hooks.
- **Dependencies:** `sfn_instr.h`, `sfn_valuefactory.h`.
- **Integration role:** Public API for memory op emission and subsequent scheduling/printing/live-range visiting.
- **Risks:** Equality and parsing interfaces are incomplete/stubbed in implementation; consumers must avoid relying on unimplemented comparisons.
- **Study notes:** Distinguish `cf_opcode` (clause op) from `rat_op` (operation semantics).

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_tex.cpp`
- **Purpose:** Implements texture IR (`TexInstr`) plus major NIR texture lowering pass (`LowerTexToBackend`).
- **Important symbols/config:** opcode map and parser, coord offset handling (`OX/OY/OZ`), normalization flags (`UNNN` string), gather component mode, prepare instructions (`set_gradients`, `set_offsets`), backend1/backend2 lowering protocol.
- **Dependencies:** `nir_builder`, `sfn_instr_alu/fetch`, `sfn_nir`, shader/valuefactory.
- **Integration role:** Converts diverse NIR tex ops to backend-compatible encoded texture instructions and pre-ops.
- **Risks:** Many opcode/dimension special-cases; parser token names include inconsistent strings (`OP_GATHER4_C_O`); correctness sensitive to backend2 packed control values.
- **Study notes:** `LowerTexToBackend` is critical: understand `prepare_coord`, `finalize`, and txf_ms two-step lowering.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_tex.h`
- **Purpose:** Declares `TexInstr`, texture input unpacking (`Inputs`), and backend-lowering helpers.
- **Important symbols/config:** `Opcode`/`Flags` enums, `TexFlags` array, sampler resource wrapper, `prepare_instr()` override.
- **Dependencies:** `sfn_instr.h`, `sfn_shader.h`, `sfn_valuefactory.h`.
- **Integration role:** Shared interface for text parsing, NIR emission, scheduler readiness, and RA source tracking.
- **Risks:** Extensive mutable state (`m_prepare_instr`, offsets, flags) means copy operations are disabled; lifecycle/order must be respected.
- **Study notes:** `Inputs` constructor is the canonical mapping from NIR tex src types to backend operands.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instrfactory.cpp`
- **Purpose:** Central instruction construction from text (`from_string`) and NIR (`from_nir`).
- **Important symbols/config:** ALU group begin/end stateful parsing; dispatch to concrete parsers; load_const expansion with inline-constant shortcuts; jump/undef lowering.
- **Dependencies:** all instruction headers, `sfn_shader.h`, value factory.
- **Integration role:** Front door for IR materialization in tests/debug text import and NIR translation path.
- **Risks:** Stateful `group` pointer requires balanced `ALU_GROUP_BEGIN/END`; unknown tokens fall back to CF parse, then error if unresolved.
- **Study notes:** Good file to learn backend IR vocabulary and parse grammar entrypoints.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instrfactory.h`
- **Purpose:** Declares `InstrFactory` interface and owned `ValueFactory`.
- **Important symbols/config:** methods `from_string`, `from_nir`, private helpers for load/jump/undef.
- **Dependencies:** `sfn_instr.h`, `sfn_valuefactory.h`.
- **Integration role:** Shared utility used during shader import/lowering orchestration.
- **Risks:** Holds mutable `group` parse state; not inherently reentrant/thread-safe per instance.
- **Study notes:** `export_from_string` is declared private but not used in shown implementation.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_liverangeevaluator.cpp`
- **Purpose:** Computes per-register-component live ranges via instruction visitor over scheduled shader IR.
- **Important symbols/config:** `LiveRangeInstrVisitor`, scope stack (`ProgramScope`), `NO_ALU_BLOCK=-1`, read/write recording by instruction type, `finalize()` updates `LiveRangeMap`.
- **Dependencies:** instruction classes, `sfn_liverangeevaluator_helpers.h`, shader debug/log infra.
- **Integration role:** Feeds register allocation (`register_allocation(lrm)` in `sfn_nir.cpp` flow).
- **Risks:** `UNREACHABLE` for unsplit LDS instructions; CF visitor default treats unknown CF as unreachable; subtle line/block accounting impacts RA quality.
- **Study notes:** Understand how `m_line` increments (`end_group()`) and why ALU-local vs global blocks are distinguished.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_liverangeevaluator.h`
- **Purpose:** Minimal interface for live range evaluation pass.
- **Important symbols/config:** `LiveRangeEvaluator::run(Shader&) -> LiveRangeMap`.
- **Dependencies:** `sfn_valuefactory.h` (for `LiveRangeMap` types), `Shader` forward declaration.
- **Integration role:** Clean pass boundary between scheduler and register allocator.
- **Risks:** None in header; behavior complexity is all in helper/visitor implementation.
- **Study notes:** Keep with `.cpp` + helper files for full algorithm.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_liverangeevaluator_helpers.cpp`
- **Purpose:** Implements scope model (`ProgramScope`) and per-component access analysis (`RegisterCompAccess`) used to derive required live range.
- **Important symbols/config:** conditionality tracking (`write_is_conditional`, `conditionality_unresolved`, etc.), IF/ELSE pairing flags, loop-break handling, ALU block locality tracking.
- **Dependencies:** `sfn_liverangeevaluator_helpers.h`, virtual value types, util math macros.
- **Integration role:** Core heuristics for extending ranges across loops/conditionals and read-before-write scenarios.
- **Risks:** Algorithm is intricate; small logic changes can regress RA correctness/perf. Some typos/comments suggest fragile maintenance.
- **Study notes:** Read `update_required_live_range()` and IF/ELSE record functions together; they are the decision core.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_liverangeevaluator_helpers.h`
- **Purpose:** Declares scope and register-access helper structures for live range analysis.
- **Important symbols/config:** `ProgramScopeType`, `ProgramScope` query APIs, `RegisterCompAccess` conditionality state machine, `RegisterAccess` container.
- **Dependencies:** `sfn_valuefactory.h`.
- **Integration role:** Defines abstractions used by evaluator visitor without exposing implementation details to other passes.
- **Risks:** Large implicit invariants (scope nesting, block IDs, bitsets); misuse can silently produce wrong ranges.
- **Study notes:** Useful map of all live-range analysis state variables before diving into `.cpp`.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_memorypool.cpp`
- **Purpose:** Implements backend-local allocation pool (`MemoryPool`) and `Allocate` new/delete hooks.
- **Important symbols/config:** thread-local singleton, optional `std::pmr::monotonic_buffer_resource` vs fallback malloc-list backend, `init_pool()`/`release_pool()`.
- **Dependencies:** `sfn_memorypool.h`, C++ memory resource when available.
- **Integration role:** Provides fast arena-like allocation for IR objects; deallocation is bulk (`release_all`) not per-object.
- **Risks:** `operator delete` is intentionally no-op; memory lifetime must follow pool lifecycle. Fallback uses `aligned_alloc` constraints.
- **Study notes:** Verify all `Allocate` subclasses are scoped to pool lifetime boundaries.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_memorypool.h`
- **Purpose:** Declares memory pool API, `Allocate` base, and STL-compatible custom allocator.
- **Important symbols/config:** `R600_POINTER_TYPE(X)` macro (`X*`), `Allocator<T>` forwarding to `MemoryPool`.
- **Dependencies:** standard headers only.
- **Integration role:** Shared allocation contract across SFN IR containers and objects.
- **Risks:** `deallocate` is no-op by design; accidental long-lived allocations can accumulate until pool release.
- **Study notes:** Pair with call sites of `init_pool/release_pool` to understand ownership epochs.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir.cpp`
- **Purpose:** Main NIR-to-SFN pipeline orchestration: lowering, optimization loops, special passes, shader finalization, scheduling, and RA.
- **Important symbols/config:** `NirLowerInstruction` framework, many local lowering passes (`LowerClipvertexWrite`, `OptIndirectUBOLoads`, `LowerGSArrayInput`), optimization loop `optimize_once`, debug skip env opts (`R600_SFN_SKIP_*`), final RA invocation via `LiveRangeEvaluator`.
- **Dependencies:** broad: NIR APIs, r600 pipe/shader headers, SFN passes (`optimizer`, `scheduler`, `split_address_loads`, `ra`, texture lowerings).
- **Integration role:** Top-level control plane for backend codegen preparation and post-processing.
- **Risks:** Complex pass ordering with stage/chip conditionals; behavior sensitive to debug flags and skip windows; errors can surface far downstream.
- **Study notes:** Trace `r600_lower_and_optimize_nir` then `r600_finalize_and_optimize_shader` then `r600_schedule_shader` for full lifecycle.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir.h`
- **Purpose:** Declares SFN NIR helper interfaces and C/C++ pass entrypoints.
- **Important symbols/config:** `NirLowerInstruction` base class, conversion/finalization APIs, 64-bit split/lower helpers, scheduling/finalization functions.
- **Dependencies:** NIR headers; C++ side includes `sfn_shader.h`.
- **Integration role:** Public contract linking Mesa frontend NIR processing to SFN backend pipeline.
- **Risks:** Mixed C/C++ interface requires careful linkage and include context.
- **Study notes:** This header is the pass catalog; implementations are spread across multiple source files.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_algebraic.py`
- **Purpose:** Codegen script generating `r600_sfn_lower_alu` algebraic rewrite pass tables.
- **Important symbols/config:** `lower_alu` pattern list (notably `inot(compare)` rewrites, compare-over-add rewrites), emits C code via `nir_algebraic.AlgebraicPass`.
- **Dependencies:** Python `nir_algebraic` module (via provided `--import-path`).
- **Integration role:** Maintains target-specific algebraic optimizations tuned for r600 instruction grouping behavior.
- **Risks:** Pattern changes can alter legalizations globally; comments indicate intentional divergence from generic NIR opts.
- **Study notes:** Generated output should be inspected when changing patterns; this is source-of-truth for backend-specific algebraic pass content.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_legalize_image_load_store.cpp`
- **Purpose:** NIR pass that guards image ops against invalid image index/out-of-range coordinates, returning zero/default for invalid reads.
- **Important symbols/config:** pass flag `FLAG_LEGALIZE_DONE`, filter for image intrinsics, conditional cloning/rewrite with `nir_if_phi`, dimension/component range logic.
- **Dependencies:** NIR core headers, `sfn_nir.h`.
- **Integration role:** Safety/legalization pass used for CAYMAN path (per `sfn_nir.cpp`) before backend emission.
- **Risks:** Heavy control-flow insertion; correctness depends on dimension/array handling and coordinate masking math.
- **Study notes:** Key behavior: stores are suppressed when invalid; load-like ops produce zeroed result when invalid.

