# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/regalloc/regalloc.go

Source group: `group-034003-2f8dec890836`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/regalloc/api.go`
- **Purpose:** Defines the ISA-agnostic contract for register allocation (`Function`, `Block`, `Instr`) so allocation logic can run over different machine backends.
- **Important symbols/config:**
  - `Function[I,B]`: CFG traversal, dominator/loop queries, block param access, and code-rewrite hooks (`ReloadRegisterBefore`, `StoreRegisterAfter`, `SwapBefore`, etc.).
  - `Block[I]`: block/instruction iteration APIs, CFG degree, loop metadata, insertion points (`FirstInstr`, `LastInstrForInsertion`).
  - `Instr`: def/use interface plus mutation (`AssignUse`, `AssignDef`) and instruction-class tests (`IsCopy`, `IsCall`, `IsIndirectCall`, `IsReturn`).
- **Dependencies:** Only `fmt.Stringer`; otherwise pure abstraction layer.
- **Integration role:** This is the boundary between generic allocator logic and concrete backend lowering/emission.
- **Risks/assumptions:**
  - Correctness depends on backend honoring iterator semantics (must skip post-lowering inserts where specified).
  - Merge-edge insertion logic assumes critical edges are already split.
  - No compile-time enforcement of many invariants (e.g., instruction mutation validity).
- **Study notes:** Start by mapping each rewrite callback here to the exact call sites in `regalloc.go` to understand when spills/reloads/moves are emitted.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/regalloc/reg.go`
- **Purpose:** Encodes virtual/physical register identities and register classes.
- **Important symbols/config:**
  - `VReg uint64` bit-packed fields:
    - low 32 bits: `VRegID`
    - bits 32..39: `RealReg`
    - bits 40..47: `RegType`
  - `FromRealReg`, `SetRealReg`, `SetRegType`, `ID`, `Valid`.
  - `RealRegInvalid=0`; reserved vreg range for real regs up to `vRegIDReservedForRealNum=128`.
  - `RegType` enum (`Int`, `Float`) and `RegTypeOf(ssa.Type)`.
- **Dependencies:** `fmt` plus `ssa.Type` mapping from `wazevo/ssa`.
- **Integration role:** Canonical value representation used throughout allocator state, instruction def/use rewriting, and ABI-precolored registers.
- **Risks/assumptions:**
  - Hardcoded bit masks/layout are compact but brittle if fields expand.
  - Panics on invalid real reg or unsupported SSA type.
  - `String()` for non-real regs prints `v%d?`, signaling unresolved allocation state; useful but easy to misread in logs.
- **Study notes:** Verify all producers set `RegType` early; `Valid()` requires both non-invalid ID and non-invalid type.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/regalloc/regalloc.go`
- **Purpose:** Full allocator pipeline: liveness, per-block linear-scan-like assignment, merge reconciliation, and spill placement.
- **Important symbols/config:**
  - `RegisterInfo`: allocatable registers per `RegType`, caller/callee-saved sets, reg naming/type callbacks.
  - `Allocator`: reusable allocator with pooled state (`wazevoapi` pools), `allocatableSet`, per-vreg/per-block state.
  - `vrState`: tracks assigned real reg, def site, liveness markers, phi metadata, spill/LCA info, desired location.
  - `desiredLoc`: compact encoding for “stack vs specific real reg”.
  - Main phases:
    - `DoAllocation` -> `livenessAnalysis` -> `alloc` -> `determineCalleeSavedRealRegs`
    - `alloc` -> per-block `finalizeStartReg` + `allocBlock`, then `fixMergeState`, then `scheduleSpills`.
- **Dependencies:** `wazevoapi` pools/logging, CFG/dominator/loop info from `Function` interface, `RegSet` utilities.
- **Integration role:** Central backend pass that mutates machine instructions and reports clobbered callee-saved regs.
- **Risks/assumptions:**
  - Many invariant panics (e.g., predecessor availability, spill placement prerequisites) indicate strong backend/lowering preconditions.
  - Uses `vrState.spilled` as temporary boolean during liveness propagation, then later as real spill marker; dual-use is subtle.
  - Multiple loops assume register index range `0..63`.
  - Merge reconciliation and phi desired-location logic are complex; edge cases around predecessor selection and swaps are high-risk.
- **Study notes:** Best reading path: `DoAllocation` -> `livenessAnalysis` -> `allocBlock` -> `fixMergeState` -> `scheduleSpill`; trace one phi and one non-phi vreg across these phases.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/backend/regalloc/regset.go`
- **Purpose:** Lightweight register-set primitives and live register occupancy map.
- **Important symbols/config:**
  - `RegSet uint64`: bitset operations (`add`, `has`, `Range`), debug `format`.
  - `regInUseSet [64]*vrState`: direct real-reg -> current vreg binding (`add/get/remove/has/range_`).
- **Dependencies:** `fmt`, `strings`, and allocator types.
- **Integration role:** Core data structures for fast “which regs are free/in use” checks in allocation and merge-fix stages.
- **Risks/assumptions:**
  - Hard limit of 64 registers; `RegSet.add` silently ignores `r>=64`.
  - `regInUseSet.get/remove` index directly; safety relies on callers never passing out-of-range `RealReg`.
- **Study notes:** Keep in mind difference between `RegSet` (membership only) and `regInUseSet` (membership + owning vreg state), since both are used together in allocation decisions.

