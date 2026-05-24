# Research: sources/graphics/mesa/src/nouveau/compiler/nak/ir.rs

Source group: `group-021658-77bfefb9c1f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/nouveau/compiler/nak/ir.rs](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/compiler/nak/ir.rs)
- **Purpose**
  - Central IR definition for NAK (Nouveau backend): value model, instruction model, CFG-level containers, shader metadata, SM abstraction, and display/folding utilities.
  - Acts as the contract layer between front-end lowering/building, optimization/legalization passes, scheduling, and final machine encoding.

- **Important symbols and configuration**
  - `RegFile`, `RegRef`, `SrcRef`/`Src`, `Dst`, `PredRef`/`Pred`: core operand/value system with uniform vs per-lane semantics and rich modifier handling.
  - `SrcType`, `DstType`, `SrcsAsSlice`, `DstsAsSlice`, `DisplayOp`, `Foldable`: traits that normalize how ops expose operands, formatting, and constant folding behavior.
  - Large `Op` enum + many `Op*` structs: typed opcode catalog spanning ALU, texture/surface, memory, control-flow, sync, geometry, and virtual/compiler-only ops.
  - `Instr`, `InstrDeps`: per-instruction predicate + dependency metadata (delay, yield, read/write/wait barriers, reuse mask); key constant: `MIN_INSTR_DELAY`.
  - `BasicBlock`, `Function`, `Shader`: IR hierarchy with CFG integration, phi helpers, traversal/mapping helpers, and shader-wide info gathering.
  - `ShaderModel` trait and `ShaderModelInfo` dispatcher (`sm20`/`sm32`/`sm50`/`sm70`): latency/legalization/encoding behavior is architecture-specific.
  - Occupancy helpers: `gpr_limit_from_local_size`, `max_warps_per_sm`.
  - Stage/IO metadata: `ShaderInfo`, `ShaderStageInfo`, `VtgIoInfo`, `FragmentIoInfo`, tessellation enums, `can_isbe_space_sharing_be_enabled`.

- **Dependencies**
  - External crates: `bitview` (bitfield ops), `nak_ir_proc` (derive/macros), `nak_bindings` (HW constants/bindings).
  - Internal compiler infra: `CFG`, `ForwardDataflow`, `SmallVec`, `VecPair`, `AsSlice`.
  - Backend model modules: `legalize`, `sm20/sm32/sm50/sm70`, `sph`, `ssa_value`, `builder`.

- **Integration role**
  - Defines the canonical intermediate representation all NAK passes manipulate.
  - Encodes invariants used by legalizer/scheduler/encoder (operand types, uniformity, latency/scoreboard behavior).
  - Provides textual form (`Display`) used for debugging, testing, and pass validation.
  - Houses partial semantic evaluators (`Foldable`) used by constant-folding style optimizations/tests.

- **Risks and sharp edges**
  - Many `assert!`/`panic!` paths enforce strict invariants; malformed IR will fail hard rather than degrade gracefully.
  - Architecture-conditional semantics are dense (`sm` checks across latency/folding/legalization); regression risk when adding new SM generations/opcodes.
  - Manual opcode classification tables (`is_virtual`, `has_fixed_latency`, `ftz`, `can_eliminate`) are long and easy to desynchronize from new ops.
  - Kepler-specific surface/addressing ops (`SuClamp`, `SuBfm`, `SuEau`, `IMadSp`) are intricate bitfield logic with high maintenance risk.
  - Phi design is intentional but nonstandard (`OpPhiSrcs`/`OpPhiDsts` split by CFG edge), so generic SSA pass assumptions can be wrong.

- **Study notes**
  - Read with three lenses: value model (`Src`/`Dst`), opcode taxonomy (`Op` + per-op structs), and pipeline hooks (`ShaderModel`, `Shader::gather_info`).
  - For pass work, prioritize helpers that expose SSA uses/defs (`Instr::for_each_ssa_*`) and block phi accessors.
  - For backend timing/scheduling work, trace `InstrDeps` + `ShaderModel::*latency` + `Op::has_fixed_latency/no_scoreboard`.
  - For correctness around IO/stage behavior, focus on `VtgIoInfo`/`FragmentIoInfo` marking methods and `can_isbe_space_sharing_be_enabled` dataflow logic.

