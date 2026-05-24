# Research: sources/graphics/mesa/src/nouveau/compiler/nak/calc_instr_deps.rs

Source group: `group-021656-17c974e3dcdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/api.rs`
- **Purpose**: Rust/C ABI surface for NAK compiler lifecycle and shader compilation (`nak_compiler_create/destroy`, `nak_compile_shader`, `nak_nir_options`, debug hooks).
- **Important symbols/config**: `DebugFlags` + global `DEBUG: OnceLock<Debug>` from `NAK_DEBUG`; `nir_options(dev)` configures NIR lowering/features by `dev.sm`; `ShaderBin` owns code/asm memory while exposing `nak_shader_bin`; `pass!` macro runs optimization pipeline with optional IR dumps.
- **Dependencies**: `from_nir` conversion, `ir` shader metadata, `sph::encode_header`, Mesa/NIR C bindings (`compiler::bindings`, `nak_bindings`), `unsafe` FFI pointer handling.
- **Integration role**: Entry boundary between Mesa C code and Rust backend; runs post-NIR processing, NAK IR passes, register assignment/scheduling/deps, final encode, and returns binary + metadata.
- **Risks**: Heavy ABI coupling (`repr(C)`, union field population); unsafe raw-pointer assumptions; panic catching can silently return null unless `NAK_DEBUG=panic`; debug env typos only logged.
- **Study notes**: Start from `nak_compile_shader_internal` to see full pass order and where stage-specific info/header emission is attached.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/assign_regs.rs`
- **Purpose**: Main register allocation pass from SSA IR to physical register references across multiple register files, including spilling preparation and copy/coalescing logic.
- **Important symbols/config**: `KillSet`; paired helpers `src_ssa_ref`/`src_set_reg`; `SSAUseMap` (future-use heuristics); `PhiWebs` (union-find phi coalescing); `RegAllocator` (scalar state); `VecRegAllocator` (vector pin/evict + generated `OpParCopy`); `AssignRegsBlock` first/second pass; `Shader::assign_regs`.
- **Dependencies**: IR model, liveness (`SimpleLiveness`), union-find, bitsets, hash maps, debug flags (`spill`, `annotate`).
- **Integration role**: Called in compile pipeline before lowering parallel copies; rewrites instruction src/dst to `RegRef`, inserts required `OpParCopy`, computes `self.info.num_gprs`, and triggers spills when file limits are exceeded.
- **Risks**: Many hard assertions/panics if invariants break; assumes single function; complex eviction/pinning correctness; heuristic choices can affect pressure and generated copy traffic.
- **Study notes**: Follow `assign_regs_instr` cases first, then `first_pass`/`second_pass` CFG bridging; `NAK_DEBUG=annotate,spill` is useful for inspecting generated copies and stress paths.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/builder.rs`
- **Purpose**: Instruction construction DSL for NAK IR with architecture-aware helpers and SSA allocation utilities.
- **Important symbols/config**: `Builder` trait (`push_op`, predication, logic/permute/copy/swap helpers); `SSABuilder` trait (large set of typed arithmetic/logic/compare/address helpers, including 64-bit expansions); wrappers `PredicatedBuilder`, `UniformBuilder`; concrete `InstrBuilder`/`SSAInstrBuilder`.
- **Dependencies**: Core `ir` types (`Instr`, `Op*`, `SSAValueAllocator`, `ShaderModelInfo`, `RegFile`, predicate/source modifiers).
- **Integration role**: Shared construction layer used by lowering/optimization code to emit correct op forms for different SM generations (`sm() >= 70` vs older paths).
- **Risks**: Helper methods encode many architecture-specific assumptions and panics on invalid forms; misuse can create illegal IR combinations (wrong reg files/comps/modifiers).
- **Study notes**: For any opcode family, compare pre-Volta vs Volta+ branches in helper methods; this file is the quickest map of “how to emit canonical NAK IR.”

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/calc_instr_deps.rs`
- **Purpose**: Computes instruction dependency metadata (scoreboard barriers, waits, delays), inserts texture dependency barriers on Kepler, and may insert NOPs to satisfy delay encoding/latency behavior.
- **Important symbols/config**: `RegUse`/`RegUseMap`; `DepGraph` (dep nodes, first wait tracking, active set); `BarAlloc` (6 hardware bars, LRU-like reuse); `TexQueueSimulationState` + bucketed queue model and `OpTexDepBar` insertion; `assign_barriers`; `calc_delays` backward dataflow; debug modes `serial` and `cycles`.
- **Dependencies**: IR, scheduler weight estimator, register trackers, forward/backward dataflow framework, shader-model latency/scoreboard queries.
- **Integration role**: Final backend scheduling-deps phase before encode; mutates `instr.deps`, adds/removes barrier-like ops, and updates static cycle estimate contributions.
- **Risks**: High algorithmic complexity across CFG merges; correctness depends on precise latency models; numerous overflow/assert guards can panic on unexpected model/data; barrier reuse may introduce extra waits.
- **Study notes**: Read `test_texdepbar_basic`/`overflow` first to understand texture queue invariants, then trace `assign_barriers` and `calc_delays` for non-texture hazards.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/const_tracker.rs`
- **Purpose**: Tiny helper for tracking SSA values proven to be trivially rematerializable constants.
- **Important symbols/config**: `ConstTracker { map: FxHashMap<SSAValue, SrcRef> }`; `add_copy` records only scalar SSA copy destinations from unmodified constant-like sources (`Zero/True/False/Imm32` or bound `CBuf::Binding`).
- **Dependencies**: IR source/destination abstractions and hash map.
- **Integration role**: Utility for optimization passes that prefer rematerialization over register retention (reducing long-lived GPR pressure).
- **Risks**: Narrow constant classification by design (no modified srcs, only specific const forms); tracker does no invalidation, so callers must use it in SSA-safe contexts.
- **Study notes**: Use as a local pass-side cache while scanning `OpCopy`; do not treat it as a global value-numbering system.

