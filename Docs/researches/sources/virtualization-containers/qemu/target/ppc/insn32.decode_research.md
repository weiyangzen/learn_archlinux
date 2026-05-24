# Research: sources/virtualization-containers/qemu/target/ppc/insn32.decode

Source group: `group-036745-3bd8ffa6a3e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/ppc/insn32.decode`

**Purpose**
- Declarative decode table for non-prefixed 32-bit Power ISA instructions in opcode space 0.
- Defines operand formats (`@...`), reusable field extractors (`%...`), and instruction-to-format mappings used by QEMU’s decodetree pipeline.

**Important symbols / configuration**
- Core operand schemas: `@D`, `@DS`, `@DQ_*`, `@X`, `@XO`, `@VA/@VX/@XX*`, `@Z22/@Z23`, `@MD`, etc.
- Field transforms (`!function=`) encode ISA quirks: `times_2`, `times_4`, `times_16`, `dw_compose_ea`.
- Split/paired register encodings for VSX/TSX (`%x_*`, `%xx_*`, `%rt_tsxp`, `%x_dw`).
- Decode conflict groups (`{ ... }`, `[ ... ]`) for overlapping opcodes and ISA-version-dependent forms (example: `SLVD` vs `CNTLZDM`, `MFFS*` subgroup).
- Large coverage domains: fixed-point, FP, DFP, Altivec/VSX, GER/matrix, MMU/TLB, barrier/control, PPE-only extensions.

**Dependencies**
- Depends on QEMU decodetree grammar and codegen conventions (`&` argument sets, `@` formats, `%` extractors).
- Consumes helper/extractor functions and structs in PPC target code (translator + helpers).
- Tightly coupled with runtime helper implementations (e.g., many mnemonics map to `int_helper.c` functions).

**Integration role**
- Front door for PPC instruction decode before translation/TCG lowering.
- Normalizes bitfields into canonical operands so translator can dispatch to semantic helpers.
- Encodes architectural legality/reservation behavior by marking alternative forms and reserved layouts.

**Risks**
- High overlap density increases risk of accidental decode shadowing when adding new ISA forms.
- Subtle register-pair extraction rules (`times_2`, split-bit xt/xa/xb/xc) are error-prone.
- Mixed architecture scope (generic PPC, POWER, PPE-only) can cause feature-gating mistakes.
- Reserved/undefined forms rely on exact bit masks; small edits can silently change behavior.

**Study notes**
- Read this file as: format primitives first, then instruction blocks by domain.
- Track which mnemonics use unusual formats (`Z22/Z23`, `XX3_at`, `X_DW`) before touching helpers.
- When debugging decode issues, check grouped alternatives and fixed-bit constraints first.

---

## FILE: `sources/virtualization-containers/qemu/target/ppc/insn64.decode`

**Purpose**
- Decode table for prefixed 64-bit Power ISA instructions (prefix + suffix, opcode spaces 0/1).
- Adds prefixed load/store/immediate/VSX/GER operations and prefixed NOP validation rules.

**Important symbols / configuration**
- Prefixed formats: `@PLS_D`, `@8LS_D*`, `@8RR_D*`, `@8RR_XX4*`, `@MMIRR_XX3`.
- Cross-word immediate assembly (`%pls_si`, `%8rr_si`) and TSX register packing (`%rt_tsxp`, `%8rr_xt`).
- `@PNOP` plus explicit `INVALID` suffix set to enforce ISA restrictions on prefixed NOP combinations.
- Prefixed GER mask handling via `pmsk/xmsk/ymsk` and `MMIRR_XX3(_NO_P)` variants.

**Dependencies**
- Same decodetree machinery as `insn32.decode`.
- Relies on shared GER mask field layout (`GER_MSK`) and helper-side interpretation.
- Integrates with VSX/GER helper implementations in PPC helper sources.

**Integration role**
- Extends decode pipeline for ISA 3.x prefixed forms, preserving compatibility with existing 32-bit suffix decode.
- Bridges new prefixed encodings into existing semantic operations (e.g., prefixed versions of loads/VSX/GER).

**Risks**
- Prefix/suffix pairing correctness is critical; wrong pairing can decode to valid-but-wrong instruction.
- PNOP invalid-suffix list is policy-heavy and easy to regress when adding branch/control forms.
- GER prefixed mask extraction differs by opcode family (`NO_P` cases), easy to mis-handle.

**Study notes**
- Verify prefixed instructions by checking both lines (prefix and suffix) together.
- Treat PNOP block as a legality filter, not just a mnemonic mapping.
- Compare prefixed vs non-prefixed GER forms to understand mask source differences.

---

## FILE: `sources/virtualization-containers/qemu/target/ppc/int_helper.c`

**Purpose**
- Implements runtime semantics for many PPC integer/vector/VSX/BCD/crypto helper operations used by translated code.
- Handles arithmetic corner cases, status flag updates, vector lane behavior, saturating arithmetic, and complex ISA-specific operations.

**Important symbols / configuration**
- Flag/overflow logic: `helper_update_ov_legacy`, CA/OV/SO updates in divide/shift helpers.
- 64-bit-gated helpers under `#if defined(TARGET_PPC64)` (`DIVDE*`, `CMPEQB`, `DARN*`, etc.).
- Endianness-sensitive vector behavior via `HOST_BIG_ENDIAN` branches and macros (`VECTOR_FOR_INORDER_I`, `ELEM_ADDR`, extraction/insert helpers).
- GER support pipeline: `ger_rank*`, `xviger`, helpers `helper_XVI*GER*`.
- Large macro-generated helper families (`VARITH*`, `VPK`, `VUPK`, `XXGENPCV`, `VMUL`, `VSTRI`, etc.).
- BCD subsystem: sign/digit parsing, conversions (`bcdcf*`, `bcdct*`), arithmetic (`helper_bcdadd/sub`), trunc/shift/round semantics.

**Dependencies**
- PPC CPU/env internals (`cpu.h`, `internal.h`, `helper_regs.h`), softfloat, host bit utilities, crypto primitives (`aes`, `clmul`), guest RNG.
- Int128/div helpers (`divu128/divs128/divu256/divs256`) and QEMU utility macros (`extract`, `ctz`, `ctpop`, rotations).

**Integration role**
- Called from TCG-generated helper invocations after decode+translate.
- Acts as semantic truth source for instructions too complex or stateful for pure inline TCG ops.
- Encodes architectural undefined/invalid behaviors and CR/XER/VSCR side effects.

**Risks**
- Macro-heavy generation can hide subtle per-instruction differences and make review difficult.
- Endianness forks and in-place vector transforms are common bug surfaces.
- Several helpers intentionally return “undefined behavior” placeholders; mismatch with ISA expectations can break guests.
- BCD logic is intricate and stateful (sign nibbles, validity, overflow flags), high regression risk.

**Study notes**
- For a given mnemonic, trace decode form -> translator call -> helper function signature.
- Validate side effects (CR fields, `env->ca/ov/so`, `vscr_sat`) separately from value computation.
- Focus tests on edge inputs: divide-by-zero, min/-1 signed overflow, NaNs, mask extremes, invalid BCD digits.

---

## FILE: `sources/virtualization-containers/qemu/target/ppc/internal.h`

**Purpose**
- Central PPC target internal header: decode extractors, mask helpers, MMU/TLB interfaces, and shared utility definitions.
- Provides low-level bitfield extraction and packing primitives used across translator/helper code.

**Important symbols / configuration**
- Endianness helpers: `ppc_env_is_little_endian`, `ppc_data_endian_env`.
- Generic mask builders via `FUNC_MASK`: `MASK`, `mask_u32`, `mask_u64` with wraparound semantics.
- Decode extractor macros/functions: `opc*`, `rA/rB/rD`, `SIMM/UIMM`, branch fields, VSX/DFP special fields (`xT/xA/...`, `DCMX_XV`, etc.).
- System integration prototypes: opcode creation, GDB init, MMU translation hooks, exception/tlb handlers.
- GER mask field definitions: `FIELD(GER_MSK, ...)` and `ger_pack_masks()`.

**Dependencies**
- QEMU core headers (`registerfields.h`, memop, tb cpu state, MMU/exec interfaces).
- Compile-time feature split `CONFIG_USER_ONLY` changes available APIs.
- Used by translator, helper code, and target runtime subsystems.

**Integration role**
- Shared contract layer connecting decode tables, translator logic, and helper semantics.
- Ensures consistent bit extraction/pattern interpretation between decoder and execution helpers.
- Provides architecture-specific utility APIs for memory translation and exception handling paths.

**Risks**
- Any extractor or mask semantic change can have broad decode/execution impact.
- `start > end` behavior in mask functions is deliberate; easy to misuse if assumptions are wrong.
- Dual-mode (`user` vs `system`) prototypes can cause build/runtime divergence if call sites are not gated.

**Study notes**
- Treat this file as the canonical source for opcode field meaning in translator/helper code.
- When adding new instruction fields, prefer extending extractor macros here for consistency.
- Cross-check GER mask packing here with decode (`insn32/64.decode`) and helper unpacking (`xviger`).

