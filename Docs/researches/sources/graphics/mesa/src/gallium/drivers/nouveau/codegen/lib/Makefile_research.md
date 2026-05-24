# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/Makefile

Source group: `group-021080-4971f6ec19ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/Makefile`
- **Purpose:** Builds generated header blobs (`*.asm.h`) from architecture-specific assembly sources (`*.asm`) for Nouveau codegen builtins.
- **Important symbols/configuration:** `ENVYAS ?= envyas`; explicit targets for `gf100`, `gk104`, `gk110`, `gm107`; per-target `-m...`/`-V...` flags select ISA/variant.
- **Dependencies:** Requires `envyas` assembler and matching ISA support; depends on each `*.asm` source file.
- **Integration role:** This is the source-of-truth generation step that turns handwritten microcode into C arrays consumed by driver code.
- **Risks:** Generated headers can drift from sources if not rebuilt; per-target flags are subtle (e.g., `gk104` uses `-mgf100 -Vgk104`), so wrong flags can silently mis-encode instructions.
- **Study notes:** Track exact flag combinations and verify rebuild flow in Mesa/Nouveau build system to understand when regeneration is triggered.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/gf100.asm`
- **Purpose:** Defines GF100 builtin routines for integer division and placeholder fp64 helpers.
- **Important symbols/configuration:** `gf100_div_u32`, `gf100_div_s32`, `gf100_rcp_f64`, `gf100_rsq_f64`; sections `#gf100_builtin_code` and `#gf100_builtin_offsets`.
- **Dependencies:** Assembled by `envyas` with GF100 target; offset table references labels directly.
- **Integration role:** Provides callable microcode snippets; offsets table is the ABI for locating routines inside packed code.
- **Risks:** `rcp_f64` and `rsq_f64` are `nop; ret` stubs (feature gap); divide-by-zero/`INT_MIN` behavior is not guarded here and relies on external expectations.
- **Study notes:** The U32/S32 division uses UNR-based reciprocal refinement plus correction steps; signed path wraps unsigned core with sign preprocessing/postprocessing.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/gf100.asm.h`
- **Purpose:** Generated machine-code image of GF100 builtins plus routine offsets.
- **Important symbols/configuration:** `gf100_builtin_code[]`, `gf100_builtin_offsets[]`; annotated offsets (`0x0000`, `0x00b0`, `0x0180`, `0x0188`) match asm labels.
- **Dependencies:** Must be regenerated from `gf100.asm` by `envyas`.
- **Integration role:** C-consumable artifact used at runtime instead of parsing assembly.
- **Risks:** Manual edits are unsafe; mismatch with `.asm` breaks offset assumptions and routine dispatch.
- **Study notes:** Use this file only for binary verification/debug; algorithm comprehension should come from the `.asm` source.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/gk104.asm`
- **Purpose:** Defines GK104 builtin microcode: integer division, extensive format-conversion texture/surface load helpers, fp64 reciprocal/rsqrt, and trap handler logic.
- **Important symbols/configuration:** Exported offsets for `gk104_div_u32`, `gk104_div_s32`, `gk104_rcp_f64`, `gk104_rsq_f64`; heavy use of `sched`, predicates (`$p0-$p3`), and special regs (`$trapstat`, `$warperr`, `$physid`, etc.); includes `R11G11B10_FLOAT TODO`.
- **Dependencies:** Assembled with `-mgf100 -Vgk104`; relies on hardware instructions for surface loads (`suldgb`), cache control (`cctl`), trap/RTT flow.
- **Integration role:** Acts as architecture-specific runtime helper library beyond math, including data format unpack paths and debugging/trap capture.
- **Risks:** Very high complexity; TODO path indicates incomplete/placeholder behavior; trap handler assumes local/shared memory layout and can conflict with resumability constraints noted in comments.
- **Study notes:** Separate study into blocks: DIV, per-format SULDP converters, RCP/RSQ NR loops, trap pipeline. Label-to-offset mapping only exports 4 entrypoints even though file embeds more routines.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/gk104.asm.h`
- **Purpose:** Generated GK104 binary blob and exported routine offsets.
- **Important symbols/configuration:** `gk104_builtin_code[]` is large and contains additional unlabeled blocks (format/trap helpers) between labeled routines; `gk104_builtin_offsets[]` exposes 4 public entry offsets.
- **Dependencies:** Generated from `gk104.asm` by `envyas`.
- **Integration role:** Runtime payload loaded by Nouveau for GK104-class helper execution.
- **Risks:** Hard to audit manually due to size/opacity; if offsets or label packing change, consumers can call wrong code.
- **Study notes:** Use comment anchors in this header to correlate binary regions with asm labels; treat non-exported regions as internal layout that still affects offset stability.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/gk110.asm`
- **Purpose:** Defines GK110 builtin microcode for integer division and full fp64 `rcp`/`rsq` (Newton-Raphson based).
- **Important symbols/configuration:** `gk110_div_u32`, `gk110_div_s32`, `gk110_rcp_f64`, `gk110_rsq_f64`; uses `sched` plus explicit predicate typing (`set b32 $p...` in many places).
- **Dependencies:** Assembled with GK110 target; depends on hardware support for `rcp`, `rsqrt64h`, FMA, and bitfield ops.
- **Integration role:** Architecture-specific math helper library with explicit special-case handling for NaN/Inf/denorm/zero and exponent recovery.
- **Risks:** Numerical-corner logic is intricate; small predicate/control-flow mistakes can cause silent precision/correctness issues near denorm/overflow boundaries.
- **Study notes:** RCP/RSQ structure is cleanly staged (classify → normalize → seed → NR iterations → recover exponent), useful as reference implementation compared with other chips.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/gk110.asm.h`
- **Purpose:** Generated GK110 machine-code arrays and offsets.
- **Important symbols/configuration:** `gk110_builtin_code[]`, `gk110_builtin_offsets[]` with entries at `0x0000`, `0x00f0`, `0x0218`, `0x0468`.
- **Dependencies:** Regenerated from `gk110.asm`.
- **Integration role:** Binary artifact consumed by C-side driver code for GK110 helper routines.
- **Risks:** Same sync risk as all generated headers; binary review is difficult without assembler/source cross-reference.
- **Study notes:** Compare offsets and block sizes against comments in `gk110.asm` when validating instruction-count or regression changes.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/gm107.asm`
- **Purpose:** Defines GM107 (Maxwell-era syntax) builtin microcode for integer division and fp64 `rcp`/`rsq`.
- **Important symbols/configuration:** `gm107_div_u32`, `gm107_div_s32`, `gm107_rcp_f64`, `gm107_rsq_f64`; pervasive structured `sched (...)` control, `mufu rcp/rsq64h`, `dfma`, `dmul`.
- **Dependencies:** Assembled with GM107 target; depends on Maxwell instruction forms (`lop32i`, `f2f`, `bfe`, etc.).
- **Integration role:** Same logical helper set as GK110 but retargeted to different ISA encoding/scheduling model.
- **Risks:** Scheduling annotations are dense and easy to break; correctness depends on both math logic and hazard/latency choreography.
- **Study notes:** Best read as GK110 algorithm ported to Maxwell ISA idioms; compare step-by-step with GK110 to separate semantic logic from encoding changes.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/lib/gm107.asm.h`
- **Purpose:** Generated GM107 binary microcode arrays with exported entry offsets.
- **Important symbols/configuration:** `gm107_builtin_code[]`, `gm107_builtin_offsets[]` (`0x0000`, `0x0120`, `0x0280`, `0x0560`).
- **Dependencies:** Produced from `gm107.asm` through `envyas`.
- **Integration role:** Final runtime-embedded representation for GM107 builtins.
- **Risks:** Binary/source divergence risk; dense instruction stream makes manual patching impractical.
- **Study notes:** Offset progression shows larger fp64 blocks on GM107; use as verification artifact, not primary documentation.

