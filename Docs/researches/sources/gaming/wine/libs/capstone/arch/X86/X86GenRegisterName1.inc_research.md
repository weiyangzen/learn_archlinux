# Research: sources/gaming/wine/libs/capstone/arch/X86/X86GenRegisterName1.inc

Source group: `group-020024-6c5be2300bd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86GenRegisterName1.inc`
- **Purpose:** Auto-generated register-name resolver used by X86 printer code (`getRegisterName(unsigned RegNo)`).
- **Key symbols/data:**  
  - `AsmStrs[]`: packed NUL-terminated register names in one char blob.  
  - `RegAsmOffset[]`: 1-based register-id to string-offset map.  
  - `CAPSTONE_DIET`: returns `NULL` when enabled.
- **Dependencies:** Included directly into printer C file; relies on caller passing valid internal register IDs.
- **Integration role:** Backing for `printRegName()` in Intel printer path; central to textual register rendering.
- **Risks:** No bounds check on `RegNo` in this function; safety depends on upstream validation. Any enum/table mismatch breaks naming.
- **Study notes:** Generated layout is optimized for size/speed; includes uncommon aliases/high-byte forms (`R10BH`, `HAX`, etc.), so keep upstream register mapping in sync.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86ImmSize.inc`
- **Purpose:** Static immediate-size table entries consumed by `X86_immediate_size()`.
- **Key symbols/data:** Triples `{enc_size, logical_size, internal_opcode}`; sorted by opcode for binary search in `X86Mapping.c`.
- **Dependencies:** Included by `x86_imm_size[]` declaration in mapping layer.
- **Integration role:** Drives immediate printing/typing and detail metadata sizing in instruction printers.
- **Risks:** Requires strict sort/order correctness; wrong entry causes bad operand size, formatting errors, or inaccurate detail metadata.
- **Study notes:** Commented-out entries show intentionally excluded opcode variants (`RELEASE_*`, `_alt` forms), indicating curated behavior differences from raw LLVM tables.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86InstPrinter.h`
- **Purpose:** Public interface for X86 textual printers.
- **Key symbols:**  
  - `X86_Intel_printInst()`  
  - `X86_ATT_printInst()`
- **Dependencies:** `MCInst.h`, `SStream.h`.
- **Integration role:** Connects decoded `MCInst` objects to syntax-specific rendering entry points.
- **Risks:** Minimal; correctness depends on implementation files.
- **Study notes:** Thin contract layer, important for separating backend decode from syntax-specific output.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86InstPrinterCommon.c`
- **Purpose:** Shared helper logic for Intel/AT&T printing of AVX/XOP condition-code and rounding-control suffixes.
- **Key symbols:**  
  - `printSSEAVXCC()` (maps imm5 to mnemonic suffix + `op_addAvxCC`)  
  - `printXOPCC()` (maps 0..7 + `op_addXopCC`)  
  - `printRoundingControl()` (`{rn-sae}` style + `op_addAvxSae/op_addAvxRoundingMode`)
- **Dependencies:** `MCInst`, `SStream`, `X86Mapping` detail-annotation helpers; gated by `!CAPSTONE_X86_REDUCE`.
- **Integration role:** Ensures printed suffix text and structured detail fields stay synchronized.
- **Risks:** Default cases silently accept invalid immediates (emit nothing or fallback), which can hide malformed decode states.
- **Study notes:** `MI->popcode_adjust = Imm + 1` in AVX CC path is a subtle side effect used by downstream printer logic.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86InstPrinterCommon.h`
- **Purpose:** Declarations for shared printer helpers.
- **Key symbols:** `printSSEAVXCC`, `printXOPCC`, `printRoundingControl`.
- **Dependencies:** `MCInst.h`, `SStream.h`.
- **Integration role:** Shared API consumed by syntax-specific printers.
- **Risks:** None beyond implementation mismatch.
- **Study notes:** Straightforward header; compile-time feature gating is in `.c`, not here.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86IntelInstPrinter.c`
- **Purpose:** Main Intel/MASM syntax printer implementation for X86, including operand rendering and detail population.
- **Key symbols/flows:**  
  - Entry: `X86_Intel_printInst()` -> `X86_lockrep()` -> generated `printInstruction()`.  
  - Operand printers: register/immediate/memory families (`printOperand`, `printMemReference`, `printPCRelImm`, `printMemOffset`, `printSrcIdx/printDstIdx`, size-specific wrappers).  
  - Formatting helpers: `printImm()` with MASM-vs-Intel formatting and unsigned/size masking rules.
  - Detail coupling: `set_mem_access()`, `get_op_access()`, extensive writes to `flat_insn->detail->x86`.
- **Dependencies:** `X86Mapping.h`, generated `X86GenAsmWriter1*.inc`, `X86GenRegisterName1.inc`, register enums/info, platform macros.
- **Integration role:** Converts decoded internal opcode/operands into final assembly text and rich operand metadata exposed by Capstone APIs.
- **Risks:**  
  - Heavy shared mutable state (`op_count`, `doing_mem`, `op1_size`, `x86opsize`) is fragile.  
  - Many instruction-specific exceptions (MOV/RET/JMP/etc.) increase regression risk when opcode sets evolve.  
  - Relies on generated tables and `X86_immediate_size()` consistency.
- **Study notes:** This file is the critical bridge where textual correctness and semantic detail correctness can diverge; both must be validated together.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86Lookup16.inc`
- **Purpose:** Large generated lookup data for 16-bit equivalence/remapping logic.
- **Key symbols/data:**  
  - `x86_16_bit_eq_tbl[]`: pairs `{first, second}` representing mapping relations.  
  - `x86_16_bit_eq_lookup[]`: dense/sparse index table (mostly zeros) to accelerate lookup into pair table.
- **Dependencies:** Intended for inclusion by other X86 mapping/decoder sources.
- **Integration role:** Fast translation layer for 16-bit-mode opcode/form equivalence handling.
- **Risks:** Table integrity is everything: bad index or pair ordering can silently remap to wrong instruction forms. File is effectively non-maintainable manually.
- **Study notes:** Duplicate/overlapping pairs in places imply non-bijective mappings and special-case chains; treat as generated artifact, not hand-edited source.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86Mapping.c`
- **Purpose:** Core X86 mapping and metadata engine: register mapping, instruction ID mapping, groups/names, prefix validity, implicit regs, operand access, immediate sizes.
- **Key symbols/areas:**  
  - Mode masks/sizes: `arch_masks`, `regsize_map_32`, `regsize_map_64`.  
  - Name APIs: `X86_reg_name`, `X86_insn_name`, `X86_group_name`.  
  - ID resolution: `find_insn()`, `X86_get_insn_id()`.  
  - Embedded-operand helpers: `X86_insn_reg_intel/att` (+`*_2`) using binary search tables.  
  - Prefix normalization: `X86_lockrep()` (`lock/rep/repe/repne/bnd/notrack/xacquire/xrelease`).  
  - Detail helpers: `op_add*`, `X86_get_op_access`, `X86_reg_access`.  
  - Immediate sizing: `X86_immediate_size()` over `X86ImmSize.inc`.  
  - Register remap: `X86_register_map()` via generated `X86MappingReg.inc`.  
  - Post-fixups: `X86_postprinter()` special corrections (e.g., implicit `rcl ...,1`).
- **Dependencies:** Numerous generated `.inc` files, decoder enums, Capstone core structs, printer logic expectations.
- **Integration role:** Central contract layer between decode internals and public Capstone semantics (names, ids, access, groups, operand details).
- **Risks:**  
  - High coupling across generated tables + manual special cases; drift causes subtle API-level wrongness.  
  - Binary-search tables must stay sorted.  
  - Prefix validity logic mixes mnemonic and opcode nuances (e.g., `MOVSD` ambiguity), easy to break with new opcodes.
- **Study notes:** This is the highest-leverage file for understanding Capstone X86 behavior correctness beyond raw disassembly text.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86Mapping.h`
- **Purpose:** Public/internal header for X86 mapping/printer support APIs.
- **Key symbols:** `insn_map_x86` schema; mapping/name/query APIs; prefix handler; operand/detail helper hooks; immediate-size and register-map functions.
- **Dependencies:** `capstone/capstone.h`, `cs_priv.h`.
- **Integration role:** Defines the interface consumed by decoders and printers across the X86 backend.
- **Risks:** API contract drift if function semantics change without synchronized callers.
- **Study notes:** Good orientation point for subsystem boundaries: mapping, naming, operand metadata, prefix normalization, and post-print fixups are all exposed here.

