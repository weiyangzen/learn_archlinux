# Research: sources/gaming/wine/libs/capstone/include/capstone/tricore.h

Source group: `group-020028-e5563ed129d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/capstone/include/capstone/sparc.h`
- **Purpose:** Public Capstone SPARC arch header defining decode-time enums and operand/detail structs (`cs_sparc`) used in `cs_insn.detail`.
- **Important symbols/config:** `sparc_cc` (ICC/FCC condition code space), `sparc_hint` bitflags, `sparc_reg`, `sparc_insn`, `sparc_insn_group`, `cs_sparc_op`, `cs_sparc`.
- **Dependencies:** `platform.h`, C/C++ ABI guards, MSVC warning suppression; explicitly `#undef sparc` to avoid GCC toolchain macro collision.
- **Integration role:** Supplies stable numeric IDs for SPARC regs/instructions/groups and normalized operand model (`REG/IMM/MEM`) for downstream analysis/printing.
- **Risks:** Large enum surfaces are append-sensitive; `base/index` in `sparc_op_mem` are `uint8_t` (assumes register IDs stay byte-sized); alias regs (`O6`,`I6`) depend on enum identity with `SP`/`FP`.
- **Study notes:** CC values are intentionally offset (`+256`, `+16`) to partition ICC/FCC spaces; inspect consumers that decode `hint` as bitmask OR combinations.

## `sources/gaming/wine/libs/capstone/include/capstone/systemz.h`
- **Purpose:** Capstone SystemZ (s390x) public ABI for condition codes, operands, register IDs, instruction IDs, and feature groups.
- **Important symbols/config:** `sysz_cc`, `sysz_op_type` (includes `SYSZ_OP_ACREG = 64`), `sysz_reg`, `sysz_insn`, `sysz_insn_group`, `cs_sysz`.
- **Dependencies:** `platform.h`, C/C++ guards, MSVC warning suppression.
- **Integration role:** Canonical mapping layer from decoder internals to external tooling; exposes large ISA coverage including vector/crypto-era mnemonics and extension groups.
- **Risks:** Extremely large `sysz_insn` enum raises maintenance/merge risk; `sysz_op_mem.base/index` are `uint8_t`; long feature-group list requires strict ID stability for clients relying on group membership.
- **Study notes:** `cs_sysz_op` union is compact and generic; `sysz_op_mem.length` supports BDL-style operands and is a key SystemZ-specific memory nuance.

## `sources/gaming/wine/libs/capstone/include/capstone/tms320c64x.h`
- **Purpose:** Capstone TMS320C64x DSP architecture interface, including operand layout plus DSP-specific execution metadata.
- **Important symbols/config:** `tms320c64x_op_type` (`REGPAIR=64`), memory mode enums (`mem_disp/dir/mod`), `cs_tms320c64x` with `condition`, `funit`, and `parallel` fields; register/instruction/group enums.
- **Dependencies:** `<stdint.h>`, `platform.h`, C/C++ guards, MSVC warning suppression.
- **Integration role:** Extends basic operand model with VLIW/DSP scheduling semantics (functional unit side/crosspath, conditional execution, parallel issue) needed by analyzers/pretty-printers.
- **Risks:** Several fields typed as generic `unsigned int` instead of tighter enums can permit invalid states; enum aliases (`EFR/IFR`) rely on numeric equivalence.
- **Study notes:** Operand capacity is 8 (higher than many backends), matching complex DSP instruction forms; group IDs encode functional-unit classification (`FUNIT_*`).

## `sources/gaming/wine/libs/capstone/include/capstone/tricore.h`
- **Purpose:** TriCore public disassembly ABI with rich instruction/reg/feature enums and operand access metadata.
- **Important symbols/config:** `tricore_op_type` mapped directly to generic `CS_OP_*`; `cs_tricore_op.access`; `cs_tricore.update_flags`; generated enum blocks (`TriCoreGenCSRegEnum.inc`, `TriCoreGenCSInsnEnum.inc`, `TriCoreGenCSFeatureEnum.inc`).
- **Dependencies:** Conditional `<stdint.h>` include for MSVC kernel-mode constraints, `platform.h`, C/C++ guards, MSVC warning suppression.
- **Integration role:** Bridges generated LLVM-style backend data to Capstone’s stable C API; exposes instruction-set feature gating via `tricore_feature`.
- **Risks:** Generated enum sections require regeneration discipline to keep IDs stable; `bool update_flags` assumes consistent `bool` definition from included platform headers; `TRICORE_GRP_INVALID` starts without explicit `=0` but effectively first enumerator.
- **Study notes:** `TRICORE_OP_COUNT` fixed at 8; access flags are unavailable in DIET mode per comments, so consumers must handle missing operand access info.

## `sources/gaming/wine/libs/capstone/include/capstone/wasm.h`
- **Purpose:** WASM backend header defining operand kinds, branch-table payload, and opcode enum keyed to bytecode values.
- **Important symbols/config:** `wasm_op_type`, `cs_wasm_brtable`, `cs_wasm_op` (`size` plus union), `cs_wasm` (`op_count` up to 2), `wasm_insn`, `wasm_insn_group`.
- **Dependencies:** `platform.h`, C/C++ guards, MSVC warning suppression.
- **Integration role:** Provides direct opcode-to-enum mapping for WebAssembly disassembly and lightweight operand decoding for control/memory/immediate forms.
- **Risks:** Visible spelling inconsistencies likely typo hazards in API usage (`WASN_INS_I64_GT_S`, `WASP_INS_I32_TRUNC_S_F32`, `WASM_INS_I32_WARP_I64`, `WASM_GRP_NUMBERIC`); if intentional for ABI compatibility, fixing names could be breaking.
- **Study notes:** Instruction values mirror opcode bytes (e.g., `0x00..0xBF`) then jump to sentinel values (`INVALID=512`); `brtable` packs table metadata instead of embedding variable-length targets here.

## `sources/gaming/wine/libs/capstone/include/capstone/x86.h`
- **Purpose:** Primary Capstone x86/x86_64 API header; defines registers, flags metadata, prefixes, operand/encoding structs, instruction/group enums, and helper macro.
- **Important symbols/config:** `X86_REL_ADDR(insn)`, `x86_reg`, `X86_EFLAGS_*` and `X86_FPU_FLAGS_*` bitmasks, `x86_*_cc` enums, `cs_x86_op`, `cs_x86_encoding`, `cs_x86`.
- **Dependencies:** `platform.h`, C/C++ guards; relies on Capstone core types (`cs_insn`, `cs_ac_type`, `bool`).
- **Integration role:** Central contract for detailed decode output used by emulators, lifters, binary analysis, and syntax printers; includes both semantic (`eflags`, `access`) and encoding offsets.
- **Risks:** Very large enums and bitfields are ABI-sensitive; macro `X86_REL_ADDR` assumes valid `detail` and operand layout; typos in flags names can propagate (`X86_EFLAGS_RESET_0F` looks suspiciously named).
- **Study notes:** `cs_x86` exposes both decoded semantics and raw-encoding loci (`modrm_offset`, `imm_offset`, etc.), enabling patching/instrumentation workflows without re-decoding bytes.

## `sources/gaming/wine/libs/capstone/include/capstone/xcore.h`
- **Purpose:** XCore architecture header for Capstone with register/instruction/group IDs and operand detail structures.
- **Important symbols/config:** `xcore_op_type`, `xcore_reg` (general, pseudo `PC`, internal thread registers), `xcore_op_mem` (`direct` direction marker), `cs_xcore`.
- **Dependencies:** `platform.h`, C/C++ guards, MSVC warning suppression.
- **Integration role:** Defines normalized operand API for XCore while preserving architecture-specific memory direction semantics.
- **Risks:** `xcore_op_mem.base/index` are byte-wide register IDs; `direct` uses signed int sentinel semantics (`+1/-1`) without enum type safety.
- **Study notes:** Operand capacity is 8; instruction list includes control-flow, channel/thread, and DSP-like ops, indicating the backend serves both standard ALU and concurrency-centric XCore primitives.

