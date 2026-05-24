# Research: sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnName.inc

Source group: `group-020025-bd04967f629a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnName.inc`

- **Purpose**
  - Auto-generated mnemonic name table for X86 instruction IDs (`X86_INS_*`), used to convert internal instruction enum values into printable names.
- **Important symbols/config**
  - Plain string entries like `"add"` paired by comment with enum (`// X86_INS_ADD`).
  - Includes legacy, SSE/AVX/AVX-512, system, crypto, and prefix-like tokens (`lock`, `rep`, `data16`, `rex64`), so this table is broad, not just “normal” ALU ops.
- **Dependencies**
  - Implicitly depends on stable ordering/alignment with the `X86_INS_*` enum definition and consumers such as `X86_insn_name`.
  - Generated artifacts likely come from Capstone’s instruction database/generator pipeline.
- **Integration role**
  - Core lookup source for API-facing instruction-name queries and instruction printing flows.
- **Risks**
  - **Order-coupling risk:** if enum order changes without regenerating this file, names become incorrect.
  - **Generation drift risk:** manual edits can be overwritten or diverge from upstream generated data.
  - **Coverage/version risk:** missing new instructions if generator inputs are outdated.
- **Study notes**
  - Treat as generated data, not hand-maintained logic.
  - When debugging wrong mnemonics, verify enum ordering and regeneration first.

---

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingReg.inc`

- **Purpose**
  - Auto-generated mapping between internal X86 register tokens (`X86_*`) and public Capstone register IDs (`X86_REG_*`).
- **Important symbols/config**
  - Pair format: `{ X86_<internal>, X86_REG_<public> }`.
  - Several entries map to `0` (e.g., `X86_BPH`, `X86_DF`, `X86_HAX`, `X86_R8BH`), indicating internal-only/pseudo/unsupported public register IDs.
  - Covers GPR widths, segment/control/debug regs, FPU/MMX, mask regs, XMM/YMM/ZMM banks.
- **Dependencies**
  - Depends on both internal register enum space and public `X86_REG_*` enum consistency.
  - Used by register name/access APIs via mapping helpers in X86 mapping layer.
- **Integration role**
  - Translation bridge from decoder-internal register references to stable API-visible register identifiers.
- **Risks**
  - **Silent null-mapping risk:** `0` entries need correct handling by callers; otherwise missing/invalid register reporting.
  - **Enum drift risk:** mismatch between internal/public enum evolution can misreport registers.
- **Study notes**
  - `0` mappings are meaningful data, not accidental gaps.
  - Regeneration/update required when register sets expand (new ISA features).

---

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86Module.c`

- **Purpose**
  - X86 architecture module bootstrap/options for Capstone handle setup.
- **Important symbols/config**
  - `X86_global_init(cs_struct *ud)`:
    - Allocates `MCRegisterInfo`, calls `X86_init`.
    - Sets default syntax/printer to Intel (`X86_Intel_printInst`, `CS_OPT_SYNTAX_INTEL`).
    - Wires function pointers: disassembler, reg/insn/group naming, post-printer, optional `reg_access`.
    - Selects `regsize_map_64` vs `regsize_map_32` based on mode.
  - `X86_option(cs_struct *handle, cs_opt_type type, size_t value)`:
    - `CS_OPT_MODE`: updates mode and reg size map.
    - `CS_OPT_SYNTAX`: Intel/MASM/AT&T handling with compile-time gates:
      - `CAPSTONE_DIET`
      - `CAPSTONE_X86_ATT_DISABLE`
    - Returns explicit errors (`CS_ERR_OPTION`, `CS_ERR_X86_ATT`, `CS_ERR_DIET`) for invalid/unsupported requests.
- **Dependencies**
  - Includes core/private Capstone headers and X86-specific disassembler/printer/mapping headers.
  - Relies on function implementations in `X86Disassembler`, `X86InstPrinter`, `X86Mapping`.
- **Integration role**
  - Central registration point binding generic `cs_struct` engine hooks to X86-specific behavior.
- **Risks**
  - **Memory lifecycle risk:** allocates `MCRegisterInfo`; cleanup responsibility must exist elsewhere.
  - **Mode-map coupling risk:** only 32/64 regsize maps selected; behavior for other mode combinations depends on broader framework assumptions.
  - **Build-config behavior variance:** syntax availability changes with compile flags.
- **Study notes**
  - Good entry point for understanding how Capstone plugs an architecture into generic APIs.
  - Option-path error handling is explicit and worth mirroring for new architecture modules.

---

### FILE: `sources/gaming/wine/libs/capstone/arch/X86/X86Module.h`

- **Purpose**
  - Public internal header declaring X86 module init/option entry points.
- **Important symbols/config**
  - Include guard `CS_X86_MODULE_H`.
  - Declares:
    - `cs_err X86_global_init(cs_struct *ud);`
    - `cs_err X86_option(cs_struct *handle, cs_opt_type type, size_t value);`
- **Dependencies**
  - Includes `../../utils.h` for shared types (`cs_err`, `cs_struct`, option enums/types).
- **Integration role**
  - Interface contract consumed by architecture registration/dispatcher code.
- **Risks**
  - Minimal; mostly ABI/signature consistency risk if declarations and implementation diverge.
- **Study notes**
  - Thin declaration layer; real behavior is entirely in `X86Module.c`.

