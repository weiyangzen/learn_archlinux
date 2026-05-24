# Research: sources/graphics/mesa/src/freedreno/isa/ir3-common.xml

Source group: `group-020937-95002312248f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/freedreno/isa/encode.c`
- Purpose: Runtime assembler from `ir3_instruction` IR to 64-bit machine words using generated encoder logic (`encode.h`).
- Important symbols/configuration: `encode_state` (holds `gen`, `compiler`, current `instr`), `__instruction_case()` opcode remap shim, source/dest extract helpers (`extract_SRC1_R`, `extract_cat5_DESC_MODE`, `extract_cat6_SRC`, etc.), `isa_assemble()`.
- Dependencies: `ir3` compiler data structures, instruction/opcode definitions (`instr-a3xx.h`), util helpers (`util/log.h`, `util/u_math.h`), generated encoder API from `isaspec`.
- Integration role: Bridges high-level IR3 instruction objects to binary encoding expected by GPU; used when final shader variant binary is produced.
- Risks: Heavy reliance on flag invariants (`assert`s), many legacy/hardware-generation special cases, and temporary opcode remaps can drift from XML spec if not kept synchronized.
- Study notes: Start with `isa_assemble()` flow, then map each `extract_*` helper to corresponding XML field mappings in category files.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-cat0.xml`
- Purpose: Cat0 control-flow/system instruction encodings (branch/jump/call/predication/nop/end/etc.).
- Important symbols/configuration: Base `#instruction-cat0`, branch variants (`br`, `bany`, `ball`, `brao`, `braa`, `brac`, `brax`), predication instructions (`predt/predf/prede`), lifecycle markers (`eolm/eogm/eostsc`), generation-gated `getlast`.
- Dependencies: Shared register/enums/expressions from `ir3-common.xml`; maps to `ir3_instruction` fields (`cat0.immed`, `inv1`, `inv2`, flags).
- Integration role: Defines control-flow encoding/decoding logic used by generated assembler/disassembler.
- Risks: TODOs around immediate width by generation and incomplete coverage (“TODO rest of cat0”) indicate possible edge behavior gaps.
- Study notes: Pay attention to predication doc block; it explains execution-mask semantics critical for correct control-flow reasoning.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-cat1.xml`
- Purpose: Cat1 move/convert/address-register instructions plus newer multi-move ops.
- Important symbols/configuration: `#cat1-dst` (supports relative destination), mov/cov/mova specializations, `movs` broadcast forms, relative source forms (`mov-relgpr`, `mov-relconst`), multi-register ops (`swz`, `gat`, `sct`), `movmsk`.
- Dependencies: Shared types/register encodings from `ir3-common.xml`; encode helpers such as `extract_reg_uim`.
- Integration role: Central for type conversion and address-register setup, including mova hazard forms (`mova-r-*`) used by backend scheduling/legalization.
- Risks: Many override/assert combinations; wrong `SRC_TYPE`/`DST_TYPE` or `SRC_R` semantics can silently encode wrong instruction flavor.
- Study notes: Track the `mov` family decision path from `encode.c::__instruction_case()` into these bitset variants.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-cat2.xml`
- Purpose: Cat2 one/two-source ALU integer/float/bitwise/comparison operations.
- Important symbols/configuration: Base `#instruction-cat2`, `SRC1_R/SRC2_R` nop-slot reuse, conditional variants (`#instruction-cat2-2src-cond`), extensive opcode table (`add/min/max/mul/cmp/shift/...`), input interpolation ops (`bary.f`, `flat.b`).
- Dependencies: `#multisrc` and common helpers in `ir3-common.xml`; encode maps use `extract_SRC1_R`, `extract_SRC2_R`, condition fields.
- Integration role: Core arithmetic encoding layer for a large fraction of shader ALU instructions.
- Risks: NOP encoding overload (`REPEAT==0` + R bits) is subtle; mistakes here can alter timing/hazards rather than visible opcode text.
- Study notes: Understand `DST_CONV` and `FULL` interaction with `#dest-half` to reason about precision conversions.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-cat3.xml`
- Purpose: Cat3 three-source ALU encodings, including standard MAD/SEL/SAD plus special DP/WMM forms.
- Important symbols/configuration: `#cat3-src` variants (gpr/const/relative/flut/alt-immed), base vs alt instruction families (`#instruction-cat3` vs `#instruction-cat3-alt`), DP ops (`dp2acc`, `dp4acc`), WMM ops (`wmm`, `wmm.accu`), shift/logic composite ops (`shrm/shlm/shrg/shlg/andg`).
- Dependencies: Common register helpers and `encode.c` cat3 source-case logic (`__cat3_src_case`).
- Integration role: Encodes complex fused operations and newer packed-dot/matrix-like instructions.
- Risks: Immediate-vs-const encoding differs by opcode/gen; selecting wrong variant can produce valid but semantically different binaries.
- Study notes: Correlate `IMMED_ENCODING`, `FULL`, and `DST_CONV` fields with opcode family and generation constraints.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-cat4.xml`
- Purpose: Cat4 SFU/EFU instruction encodings (reciprocal, rsq, log/exp, trig, sqrt, half variants).
- Important symbols/configuration: Single-source template `#instruction-cat4`, opcode table (`rcp`, `rsq`, `log2`, `exp2`, `sin`, `cos`, `sqrt`, `hrsq`, `hlog2`, `hexp2`).
- Dependencies: Uses `#multisrc` and common precision conversion logic (`DST_CONV`, `FULL`, `#dest-half`).
- Integration role: Covers special-function unit operations not expressed as generic ALU.
- Risks: Half/high precision opcode distinctions are partly reverse-engineered notes; easy place for generation-specific mismatches.
- Study notes: Compare opcode high bits for half variants; comments suggest non-uniform SFU opcode patterns.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-cat5.xml`
- Purpose: Cat5 texture/sampling/image-processing/subgroup texture-class instruction encodings.
- Important symbols/configuration: Base `#instruction-cat5`, s2en/bindless descriptor mode machinery (`#cat5-s2en-bindless-desc-mode`, related expr helpers), many texture opcodes (`sam*`, `gather4*`, `get*`, `img_bindless*`), subgroup ops (`brcst.active`, `quad_shuffle.*`).
- Dependencies: `encode.c` helpers `extract_cat5_SRC/FULL/DESC_MODE`; common enums (`#type`, `#wrmask`), GPU generation conditionals.
- Integration role: Critical for binding model transitions (direct, uniform/nonuniform, bindless, a1-based addressing) and texture instruction binary correctness.
- Risks: Descriptor-mode matrix is complex and generation-sensitive (notably a1 handling differences between gen6/gen7); high regression risk if flags mapping changes.
- Study notes: Build a small truth table for `IR3_INSTR_S2EN`, `IR3_INSTR_B`, `IR3_INSTR_A1EN`, `IR3_INSTR_NONUNIF` to understand `DESC_MODE`.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-cat6.xml`
- Purpose: Cat6 memory/atomic/load-store instructions across legacy (a3xx+) and newer bindless-capable (a6xx+) encodings.
- Important symbols/configuration: Large family of base templates (`ldg/stg/ldib/stib/atomic.*`, local/private/const/shared ops), generation-split duplicate instruction names (`ldg.a`, `stg.a` with different layouts), source mode enum (`#cat6-src-mode`), typed/untyped and size fields, bindless `BASE`/`MODE`.
- Dependencies: `encode.c` helpers `extract_cat6_DESC_MODE`, `extract_cat6_SRC`, `__const_dst_case`; common type/register primitives.
- Integration role: Encodes all buffer/image/global/local/private memory traffic and atomics, making it one of the highest-impact ISA specs.
- Risks: Very high complexity and many gen-dependent bit layouts; duplicate opcode names with `<gen>` filters require strict generation handling to avoid ambiguous encoding selection.
- Study notes: Study in two passes: pre-a6xx path (`#instruction-cat6-a3xx*`) and a6xx+ path (`#instruction-cat6-a6xx*`), then compare equivalent ops (`ldib`/`stib`/atomics).

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-cat7.xml`
- Purpose: Cat7 barrier/cache/sleep/control instructions plus `alias` instruction family.
- Important symbols/configuration: Barrier base (`bar`, `fence` with `.g/.l/.r/.w`), cache ops (`dccln`, `dcinv`, `dcflu`, `icinv`, `ccinv`), sync ops (`lock`, `unlock`), `sleep` duration enum, `alias` with scope/type/source-mode fields.
- Dependencies: Common register/type helpers; `extract_reg_uim` for alias immediates.
- Integration role: Handles memory ordering/cache coherence/control-plane instructions and alias-table programming used by some advanced shader paths.
- Risks: Some semantics are marked uncertain (“presumably”, TODOs), so behavior assumptions may need hardware validation.
- Study notes: `alias` docs are dense but important; they explain how immediate/const indirection can reduce register pressure and instruction count.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-common.xml`
- Purpose: Shared building blocks for all category specs: register encodings, source encodings, common expressions, and enums.
- Important symbols/configuration: `#reg-gpr/#reg-const/#reg-relative-*`, `#multisrc` hierarchy, nop encoding helpers (`#cat2-cat3-nop-*`), precision helper (`#dest-half`), global enums (`#type`, `#cond`, `#swiz`, `#wrmask`, `#flut`).
- Dependencies: Used by all `ir3-cat*.xml` via import chain from `ir3.xml`.
- Integration role: Single point of truth for common field semantics; drift here affects all categories.
- Risks: Typos or semantic changes in shared expressions cause broad cross-category regressions.
- Study notes: Learn this file first; category files mostly specialize these primitives.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3-disasm.c`
- Purpose: CLI tool to disassemble raw IR3 binaries/hex words via generated decoder.
- Important symbols/configuration: Options `-g` (GPU name), `-c` (chip id), `-x` (single hex instruction), default GPU fallback (`chip=7` => `gpu_id=700`), pre-instruction callback prints index and raw dwords.
- Dependencies: `freedreno_dev_info` lookup APIs, `ir3_isa_disasm()` and `isa_decode_options`, `os_read_file`.
- Integration role: Developer/debug utility for validating encoder/decoder behavior and inspecting shader binaries.
- Risks: If GPU ID is omitted, default decode target may misinterpret generation-specific opcodes.
- Study notes: Useful quick test loop: encode instruction stream, then run `ir3-disasm -g ...` and compare round-trip disassembly.

### FILE: `sources/graphics/mesa/src/freedreno/isa/ir3.xml`
- Purpose: Top-level ISA spec that imports common + category XMLs and defines root instruction bitset.
- Important symbols/configuration: Root `#instruction` (`size=64`, `gen min=300`), shared root `<encode>` mappings for dst/src/repeat/flags/opcode selection, import ordering of all category files.
- Dependencies: Consumed by `isaspec` generators for both decode (`ir3-isa.c/.h`) and encode (`encode.h`).
- Integration role: Canonical schema entrypoint used by build system for codegen.
- Risks: Root field mappings are globally inherited; incorrect defaults propagate silently into many leaf encodings.
- Study notes: When debugging mismatch, verify root map first, then category override/leaf patterns.

### FILE: `sources/graphics/mesa/src/freedreno/isa/isa.h`
- Purpose: Minimal public header for assembler entrypoint.
- Important symbols/configuration: Declaration `void *isa_assemble(struct ir3_shader_variant *v);`.
- Dependencies: `compiler/isaspec/isaspec.h` and `ir3_shader_variant` forward declaration.
- Integration role: Interface boundary between IR3 compiler code and ISA encoder implementation.
- Risks: Returns raw pointer to allocated instruction stream; ownership/lifetime expectations are implicit and should be tracked at call sites.
- Study notes: Pair with `encode.c::isa_assemble` and caller code in shader variant compilation path.

### FILE: `sources/graphics/mesa/src/freedreno/isa/meson.build`
- Purpose: Build orchestration for ISA code generation, encode/decode static libs, and `ir3-disasm` tool.
- Important symbols/configuration: `custom_target` for decoder (`prog_isaspec_decode` -> `ir3-isa.c/h`) and encoder (`prog_isaspec_encode` -> `encode.h`), dependency list `isa_depend_files`, static libs `_libir3decode` and `libir3encode`.
- Dependencies: Meson variables/tools (`isaspec_py_deps`, `libisaspec`, `idep_*` dependencies), generated sources.
- Integration role: Connects XML spec changes to generated C/H outputs and links them into tooling/compiler components.
- Risks: If `isa_depend_files` misses a relevant input, incremental builds can become stale; generated header/source coupling is critical.
- Study notes: This file defines the end-to-end pipeline: XML spec -> generated encode/decode code -> linked libraries/tools.

