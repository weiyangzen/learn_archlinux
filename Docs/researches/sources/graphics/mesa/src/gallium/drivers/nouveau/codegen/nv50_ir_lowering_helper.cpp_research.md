# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_helper.cpp

Source group: `group-021077-5e47b617f887`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_helper.cpp`
- **Purpose:** Implements `LoweringHelper` instruction rewrites for IR ops that NV50/NVC0 backends cannot encode directly (mostly 64-bit integer/float and awkward conversion cases).
- **Important symbols/configuration:** `LoweringHelper::visit` dispatches to `handleABS/CVT/MAXMIN/MOV/NEG/SAT/SLCT/handleLogOp`; heavy use of `BuildUtil` (`mkSplit`, `mkMerge`, `mkCmp`, `mkOp*`, `loadImm`); subops like `NV50_IR_SUBOP_MINMAX_HIGH/LOW`.
- **Dependencies:** `nv50_ir.h`, `nv50_ir_build_util.h`, core IR enums (`OP_*`, `TYPE_*`, `CondCode`, file classes).
- **Integration role:** A reusable legalization helper pass component that normalizes unsupported forms into lower-level operations before final codegen.
- **Risks:** Correctness depends on subtle signedness/width behavior (`S64` sign extension, float-to-small-int conversion staging, split/merge lane ordering). Multiple places depend on flag/predicate semantics and could regress with IR flag handling changes.
- **Study notes:** Track each transformation as “before/after pattern”; especially `handleCVT` (many hardware constraints encoded there) and `handleMAXMIN` (hi/lo + carry/flags coupling).

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_helper.h`
- **Purpose:** Declares `LoweringHelper` pass API and per-op handlers.
- **Important symbols/configuration:** `class LoweringHelper : public Pass`, private `visit(Instruction*)`, embedded `BuildUtil bld`, public handlers mirroring `.cpp`.
- **Dependencies:** `nv50_ir.h`, `nv50_ir_build_util.h`; pass framework and IR class hierarchy.
- **Integration role:** Interface boundary used by lowering/legalization stages that need these generic rewrites.
- **Risks:** Header exposes fine-grained handlers as public; callers can bypass dispatch discipline if used inconsistently.
- **Study notes:** Small but useful map of which op families this helper covers.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_nv50.cpp`
- **Purpose:** NV50-specific legalization/lowering across three phases: pre-SSA (`NV50LoweringPreSSA`), SSA (`NV50LegalizeSSA`), post-RA (`NV50LegalizePostRA`).
- **Important symbols/configuration:**  
  - `expandIntegerMUL` emulates unsupported integer multiply forms (including signed/high parts).  
  - Surface info layout macros `NV50_SU_INFO_*`.  
  - `runLegalizePass` routes by `CG_STAGE_PRE_SSA / SSA / POST_RA`.  
  - Complex handlers: texture ops (`TEX/TXB/TXL/TXD/TXQ/TXLQ`), memory/surface (`LOAD/STORE/ATOM/SULDP/SUSTP/SUREDP/SUQ/BUFQ`), sysvals (`RDSV`), control flow emulation (`PRERET`, `CONT/PRECONT`), barriers.
- **Dependencies:** Target API (`nv50_ir_target_nv50.h`), IR builder utilities, program driver IO metadata (`auxCBSlot`, `suInfoBase`, `msInfoBase`, etc.), CFG/block utilities.
- **Integration role:** Central NV50 backend normalization layer converting generic IR into hardware-legal forms before scheduling/register allocation/final emission.
- **Risks:**  
  - Many chipset/program-type conditionals (compute/geometry/fragment) with divergent behavior paths.  
  - Manual CFG rewrites (quad divergence, atomic lock loops, PRERET emulation) are brittle if dominance/SSA assumptions change.  
  - Surface format pack/unpack and tiled address math are high-complexity and easy to break on format/tiling corner cases.
- **Study notes:** Read in pass order (pre-SSA → SSA → post-RA). Build a matrix by op class (texture, memory, control, arithmetic) and note where each op is first transformed.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_nvc0.cpp`
- **Purpose:** NVC0-family lowering/legalization for multiple architectures (Fermi/Kepler/Maxwell/Volta-era differences), including pre-SSA lowering (`NVC0LoweringPass`), SSA legalization (`NVC0LegalizeSSA`), and post-RA fixups (`NVC0LegalizePostRA`).
- **Important symbols/configuration:**  
  - `NVC0LegalizeSSA`: integer `DIV/MOD` lowered to builtins; fp64 `RCP/RSQ` handling; 64-bit shifts/sets/bit-reverse rewrites; FTZ policy for F32 ops.  
  - `NVC0LegalizePostRA`: immediate-zero replacement with fixed regs, 64-bit post-RA splitting, join/continue normalization, texture barrier insertion/culling (`OP_TEXBAR`) using CFG path analysis.  
  - `NVC0LoweringPass`: large opcode lowering surface/texture/sysval/memory handling, bindless/indirect handle packing, OOB hardening for buffers/UBOs, per-chipset surface address generation.  
  - `TargetNVC0::runLegalizePass` stage dispatch.
- **Dependencies:** `nv50_ir_target_nvc0.h`, `nv50_ir_lowering_nvc0.h`, driver IO constant-buffer layouts, CFG/graph utilities, builtin call ABI assumptions.
- **Integration role:** Main architecture-adaptation layer for NVC0+ codegen; bridges high-level IR semantics and per-chipset instruction encoding/resource model.
- **Risks:**  
  - Very high branching by chipset (`< GK104`, `>= GK104`, `>= GM107`, etc.) and feature mode (bindless, array, MS, shadow).  
  - Texture barrier algorithm is nontrivial and depends on dominance/path-cost assumptions; bugs can become latent hazards.  
  - Surface op lowering includes multiple backend-specific address/predicate paths; mismatch can cause faults or silent wrong reads/writes.
- **Study notes:** Best studied by subsystem: (1) texture arg layout rewrites, (2) surface ops by chipset path, (3) memory OOB hardening, (4) post-RA hazard/barrier logic.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_nvc0.h`
- **Purpose:** Declares NVC0 lowering/legalization classes and NVC0 surface-info layout constants.
- **Important symbols/configuration:**  
  - `NVC0_SU_INFO_*` offsets/stride define c[] metadata contract for surface lowering.  
  - Class APIs: `NVC0LegalizeSSA`, `NVC0LegalizePostRA`, `NVC0LoweringPass` with key handler methods exposed/protected for pass flow.
- **Dependencies:** `nv50_ir.h`, `nv50_ir_build_util.h`, STL containers used in post-RA helper signatures (`std::list`, `std::unordered_set` via included headers upstream).
- **Integration role:** Structural definition for the large `.cpp` implementation and chipset-specific lowering entry points.
- **Risks:** Constant offsets are ABI-like with driver-provided CB layouts; drift between compiler and driver metadata would break lowering correctness.
- **Study notes:** Use this header as an index to navigate the `.cpp`: methods are grouped by SSA/post-RA/pre-SSA responsibilities.

