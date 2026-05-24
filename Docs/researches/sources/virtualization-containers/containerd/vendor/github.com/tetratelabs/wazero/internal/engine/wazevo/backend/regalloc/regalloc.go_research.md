# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/regalloc/regalloc.go

Source group: `group-028998-0715aa7b24fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `api.go` — ISA-Abstraction Contract for Register Allocation
- **Purpose:** Defines the generic interfaces (`Function`, `Block`, `Instr`) that decouple allocator logic from ISA/backend details.
- **Important symbols/config:**
  - `Function[I,B]`: CFG traversal (postorder/reverse postorder), dominance/loop queries, block param access, and all code-rewrite hooks (`SwapBefore`, `Store/Register*`, `ReloadRegister*`, `InsertMoveBefore`).
  - `Block[I]`: ordered block/instruction iteration APIs plus CFG metadata (`Preds`, `Succs`, `Entry`, `LoopHeader`) and insertion anchor points (`FirstInstr`, `LastInstrForInsertion`).
  - `Instr`: dataflow API (`Defs`, `Uses`), assigned-phys-reg rewrite hooks (`AssignUse`, `AssignDef`), and instruction classification (`IsCopy`, `IsCall`, `IsIndirectCall`, `IsReturn`).
- **Dependencies:** Only `fmt.Stringer` and local `VReg` type; generics constrain allocator to comparable block/instr handles.
- **Integration role:** This is the boundary contract every machine backend must satisfy for allocator passes in `regalloc.go`.
- **Risks/constraints:**
  - Iterator correctness is critical; comments require skipping post-lowering insertions during iteration.
  - `AssignDef` assumes single allocatable def; multi-def allocatable instructions are unsupported by contract.
  - `LastInstrForInsertion` semantics assume critical edges already split.
- **Study notes:** Start here to understand required backend capabilities before reading allocator internals.

## `reg.go` — Virtual/Physical Register Encoding
- **Purpose:** Implements `VReg`/`RealReg`/`RegType` model and bit-packing helpers used across allocator state.
- **Important symbols/config:**
  - `type VReg uint64`: high bits encode `RealReg` and `RegType`; low 32 bits are `VRegID`.
  - `FromRealReg`, `SetRealReg`, `SetRegType`, `ID`, `Valid`, `IsRealReg`.
  - Reserved ID space: `vRegIDReservedForRealNum = 128`; physical regs are represented as pre-colored `VReg`s.
  - `RegTypeOf(ssa.Type)` maps SSA scalar/vector types to allocator register classes (`Int`, `Float`).
- **Dependencies:** `ssa.Type` from wazevo SSA package; `fmt` for stringers/panics.
- **Integration role:** Canonical representation consumed by interfaces and allocator logic; underpins pre-coloring and type-aware allocation.
- **Risks/constraints:**
  - Bit-field layout is implicit in masks/shifts; fragile if changed inconsistently.
  - `FromRealReg` panics if register index exceeds reserved pre-colored ID range.
  - `RegTypeOf` panics on unsupported SSA types.
- **Study notes:** Keep a quick map of bit layout and reserved-ID rules; many allocator invariants depend on them.

## `regalloc.go` — Core Allocation Pipeline (Liveness + Linear-Scan-like Allocation + Edge Fixups + Spill Scheduling)
- **Purpose:** Main algorithm implementation for generic register allocation over CFG blocks.
- **Important symbols/config:**
  - `RegisterInfo`: allocatable registers by class, caller/callee-saved sets, real-reg metadata.
  - `Allocator`: reusable per-function allocator with pools (`phiDefInstListPool`, `blockStates`, `vrStates`) and working scratch slices.
  - `DoAllocation`: orchestrates `livenessAnalysis` → `alloc` → `determineCalleeSavedRealRegs`.
  - `vrState` tracks current reg, def site, liveness markers (`lastUse`), spill/LCA info, phi-specific metadata.
  - Program-counter sentinels: `programCounterLiveIn`/`LiveOut` for boundary liveness modeling.
- **Dependencies:** `wazevoapi` pools and logging flag, CFG/rewriter interfaces from `api.go`, register primitives from `reg.go`, set structures from `regset.go`.
- **Integration role:** Central engine invoked by machine backend after lowering; mutates instruction stream through interface hooks and reports clobbered callee-saved regs.
- **Risks/constraints:**
  - Hard assumption of max 64 physical registers in multiple loops/set types.
  - `vrState.spilled` is intentionally overloaded as temporary boolean during liveness pass; easy to misuse.
  - Merge reconciliation relies on predecessor state heuristics and temporary regs; complex edge cases around phi/register placement.
  - Several panic paths mark backend/lowering invariant violations (e.g., missing def block/LCA, unvisited predecessor assumptions, multi-def non-real values).
  - Spill placement depends on dominator/LCA correctness from backend-provided graph queries.
- **Study notes:**
  - Read in execution order: `DoAllocation`, then `livenessAnalysis`, `allocBlock`, `fixMergeState/reconcileEdge`, `scheduleSpill`.
  - Compare comments referencing Go compiler allocator; many design choices mirror that implementation.

## `regset.go` — Register Set Utilities and In-Use Mapping
- **Purpose:** Lightweight data structures for register membership and reg→vreg occupancy tracking.
- **Important symbols/config:**
  - `RegSet uint64`: bitset ops `has`, `add`, `Range`, debug `format`.
  - `regInUseSet [64]*vrState`: mutable occupancy table with `add/get/remove/has/range_/reset`.
- **Dependencies:** `RegisterInfo` only for debug formatting names; generic types tie occupancy directly to allocator state types.
- **Integration role:** Fundamental performance-critical primitives used throughout allocation, caller-save release, block-state snapshots, and merge repair.
- **Risks/constraints:**
  - Silent no-op for `add` when `r >= 64`; invalid register indices can fail quietly.
  - Fixed-size 64-register model must match backend `RealReg` numbering assumptions.
- **Study notes:** Understanding `RegSet` vs `regInUseSet` distinction helps decode allocator logic: one is membership bits, the other tracks owning virtual value.

