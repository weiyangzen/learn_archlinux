# Research: sources/graphics/mesa/src/nouveau/compiler/nak/sm120_instr_latencies.rs

Source group: `group-021660-02da8a29d5d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/compiler/nak/repair_ssa.rs`

- **Purpose:** Reconstructs valid SSA after lowering passes (notably spilling) by rewriting defs/uses and inserting/removing phi nodes.
- **Important symbols/configuration:**  
  - `Function::repair_ssa()` is the entrypoint.  
  - `DefTrackerBlock` tracks CFG preds/succs, per-block SSA def map, and pending phis.  
  - `PhiTracker` stores synthetic phi metadata (`orig`, `dst`, per-predecessor `srcs`).  
  - `get_ssa_or_phi()` is the core resolver; iterative worklist (`BinaryHeap<Reverse<usize>>`) avoids recursion and prefers earlier blocks.  
  - `needs_src` (`BitSet`) marks loop back-edges needing deferred phi source population.  
  - `UnionFind<SSAValue>` removes redundant loop phis and remaps SSA IDs.
- **Dependencies:** `crate::ir::*` (SSA, CFG, phi ops), `crate::union_find::UnionFind`, `compiler::bitset::BitSet`, `rustc_hash`, `RefCell`, `BinaryHeap`.
- **Integration role:** Mid/back-end IR repair pass before final encoding/scheduling; it ensures downstream passes can assume SSA-like use-def consistency and concrete `OpPhiDsts`/`OpPhiSrcs` instructions in blocks.
- **Risks:**  
  - Relies on block index ordering (`p_idx >= b_idx` treated as back-edge); non-canonical block ordering could inflate temporary phis.  
  - `expect("Undefined value")`/`expect("Circular SSA def")` are hard failures if invariants are violated.  
  - Heavy `RefCell` mutation implies runtime borrow-panics if algorithm assumptions break.  
  - Assumes no critical edges when placing `OpPhiSrcs` (single-successor insertion path).
- **Study notes:** Compare implementation to Braun et al. SSA construction; this code splits discovery, back-edge completion, redundancy elimination, then materialization. Track how `num_defs > 1` pruning reduces work.

---

## `sources/graphics/mesa/src/nouveau/compiler/nak/sm120_instr_latencies.rs`

- **Purpose:** Blackwell consumer (SM120) latency/hazard model layered on top of SM100 latency categories, with empirical padding for RTX chips.
- **Important symbols/configuration:**  
  - Category mappers: `op_reg_latency`, `op_pred_latency`, `op_ureg_latency`, `op_upred_latency`.  
  - `SM120Latency::needs_scoreboards()` decides scoreboard requirement from categorized write behavior.  
  - Hazard functions: `raw`, `war`, `waw` compute cycle gaps by register file (`GPR`, `UGPR`, `Pred`, `UPred`, `Bar`) using SM100 tables plus ad-hoc offsets (`+1`, HMMA `+9/+7`, IMMA `+5`).  
  - Distinguishes coupled/decoupled/redirected behavior and uniform vs non-uniform paths.
- **Dependencies:** `crate::ir::*`, `nak_latencies::sm100::*` category enums and lookup functions.
- **Integration role:** Feeds scheduler/dependency logic for SM120 codegen to avoid hazards and choose scoreboarding/delay strategy.
- **Risks:**  
  - Large `match` coverage with many `panic!` fallbacks; newly introduced ops can crash compilation until categorized.  
  - Consumer latency behavior is patched by constants rather than first-principles modeling; may drift across SKUs/driver revisions.  
  - Some comments indicate incomplete modeling (`imadwide`, redirected cases), so edge cases may be underfit.
- **Study notes:** Start from `needs_scoreboards` and trace one RAW path per reg file; then validate category choice consistency between read/write sides for the same op families.

---

## `sources/graphics/mesa/src/nouveau/compiler/nak/sm20.rs`

- **Purpose:** Full shader-model backend for SM20–SM31-era NVIDIA ISA: legality checks, per-op encoding, register limits, and shader emission.
- **Important symbols/configuration:**  
  - `ShaderModel20` implements `ShaderModel` (reg counts, latency hooks, legalization dispatch, shader encoding path).  
  - `SM20Encoder` is bitfield writer over 64-bit instruction pairs (`inst: [u32;2]`) with many helpers (`set_opcode`, src/dst/pred setters, immediate packing).  
  - `SM20Op` trait (`legalize`, `encode`) implemented for a large op set; `sm20_op_match!` dispatches `Op` variants.  
  - Form helpers (`encode_form_a/b/...`) encode common instruction layouts and operand forms (reg/imm/cbuf).  
  - `encode_sm20_shader` and Kepler path bridge (`encode_sm30_shader`, `KeplerInstructionEncoder`) connect encoding with scheduling format differences.
- **Dependencies:** IR types, legalizer helpers, `sm30_instr_latencies` (for SM30+ scheduling/latency helpers), `bitview`, `FxHashMap`.
- **Integration role:** Core codegen backend translating normalized NAK IR into machine words for Fermi/early-Kepler targets; tightly coupled with prior legalization and later scheduling metadata.
- **Risks:**  
  - Heavy use of `assert!`/`panic!` for unsupported forms and invariants; malformed legalization or new op variants fail hard.  
  - Many ISA-specific special cases (immediate restrictions, modifier interactions, unsupported atomics) are easy to regress.  
  - Control-flow offsets and predicate/register encoding are bit-precise; off-by-one errors are high impact and hard to detect.
- **Study notes:** Read in layers: `ShaderModel` contract, encoder primitives, op legalization patterns, then per-family encode implementations (FP/INT/TEX/MEM/CTRL). Compare similar ops to identify implicit encoding conventions.

---

## `sources/graphics/mesa/src/nouveau/compiler/nak/sm30_instr_latencies.rs`

- **Purpose:** Kepler-era latency estimates and schedule-instruction generation, including 7-instruction scheduling block packing.
- **Important symbols/configuration:**  
  - `instr_latency`, `instr_exec_latency`, `latency_upper_bound` provide heuristic timing.  
  - `calc_instr_sched` maps deps and special ops (`TexDepBar`, `Sync`, previous `ASt`) into encoded 8-bit scheduler entries.  
  - `KeplerInstructionEncoder` trait abstracts per-SM instruction opcode differences while sharing scheduling flow.  
  - `encode_kepler_shader` computes label IPs including inserted schedule instructions, chunks instructions into groups of 7, pads tail with `nop`, writes schedule word then instructions.
- **Dependencies:** `bitview`, `FxHashMap`, IR (`Instr`, `InstrDeps`, `Op`, `Shader`).
- **Integration role:** Shared scheduling/encoding scaffold used by both SM20/30 and SM32 backends; central for correct branch targets and delay encoding.
- **Risks:**  
  - Latencies are heuristic/incomplete (`TODO` for dual issue and functional unit tracking).  
  - Schedule block address math is subtle; label computation must stay aligned with emitted schedule words.  
  - Filler `nop` assumption (“never executed”) depends on control-flow correctness.
- **Study notes:** Validate label/IP math first, then inspect `calc_instr_sched` bit semantics comments against real emitted binaries.

---

## `sources/graphics/mesa/src/nouveau/compiler/nak/sm32.rs`

- **Purpose:** Shader-model backend for SM32–SM49 (KeplerB+ style encoding), with legalized IR-to-binary translation and shared Kepler scheduler integration.
- **Important symbols/configuration:**  
  - `ShaderModel32` implements `ShaderModel` (255 GPRs, latency hooks via `sm30_instr_latencies`, encoding entrypoint).  
  - `SM32Encoder` encapsulates bit-level instruction encoding (opcode/functional unit split, pred/reg handling, immediate/cbuf forms, relative branch offsets).  
  - `SM32Op` trait per operation plus `sm32_op_match!` dispatcher.  
  - `encode_form_immreg` centralizes form selection (`RIR/RCR/RRC/RRR`) and high-bit form selectors.  
  - Reuses `encode_kepler_shader` through `KeplerInstructionEncoder` implementation (`prepare_sched_instr` differs from SM20).
- **Dependencies:** IR, legalizer utilities (including `PadValue`), shared Kepler latency/scheduling module, `bitview`, `FxHashMap`.
- **Integration role:** Primary assembler/legalizer target for mid-generation NVIDIA hardware; parallel to `sm20.rs` but with different opcode map/field layout and broader instruction forms.
- **Risks:**  
  - Extensive architecture-specific asserts/panics for unsupported encodings and operand combos.  
  - Form-selection logic and bit placement are dense; one mismatch can silently misencode instructions.  
  - Some paths intentionally incomplete or TODO-marked (dual issue, memory-order semantics, additional opcodes).  
  - Atomic and texture edge modes are constrained; unsupported runtime combinations can trap or fail compile-time.
- **Study notes:** Focus on differences vs `sm20.rs`: opcode packing model, register width (8-bit fields), `encode_form_immreg` behavior, and scheduling-instruction field window (`2..58` vs SM20’s subset).

