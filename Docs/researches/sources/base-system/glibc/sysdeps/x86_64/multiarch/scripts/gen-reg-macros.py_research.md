# Research: sources/base-system/glibc/sysdeps/x86_64/multiarch/scripts/gen-reg-macros.py

Source group: `group-003260-66ef09a8bb21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/scripts/gen-reg-macros.py`

### Purpose
Generates a C header (to stdout) that maps x86_64 GPR names and AVX-512 mask instruction mnemonics across operand widths (8/16/32/64), and provides uniform width-selecting macros (`VGPR*`, `VKINSN*`) for assembly/template code.

### Important symbols / configuration
- `registers`: canonical register families (`rax`..`r15`) with 64/32/16/8-bit names.
- `mask_insns`: base k-mask instruction names (`kmov`, `kortest`, `kor`, etc.), later extended with `"kunpack"`.
- `mask_insns_ext = ["b","w","d","q"]`: suffix mapping for 8/16/32/64-bit instruction forms.
- Generated width macros:
  - Per-register: `#define rax_8 al`, `rax_16 ax`, `rax_32 eax`, `rax_64 rax`, etc.
  - Per-mask-insn: `kmov_8 kmovb`, ..., `kmov_64 kmovq`; plus `kunpack_{8,16,32}`.
- Public API emitted in header:
  - `V{REG}` aliases (e.g., `VRAX -> VGPR(rax)`).
  - `{INSN}` aliases (e.g., `KMOV -> VKINSN(kmov)`).
  - `VGPR_SZ`, `VKINSN_SZ`, `VGPR`, `VKINSN`.
- Width selection:
  - `REG_WIDTH` = `32` under `USE_WIDE_CHAR`, else `VEC_SIZE`.

### Dependencies
- Python stdlib only: `sys`, `os`, `datetime`.
- Assumes downstream C/asm compile context provides `VEC_SIZE`, optionally `USE_WIDE_CHAR`.
- Emits include guard `_REG_MACROS_H`.

### Integration role
This script is a codegen utility in glibc multiarch x86_64 flow, producing deterministic macro glue so vectorized/templated assembly can reference register/instruction names by logical width instead of hardcoding many variants.

### Risks / caveats
- No CLI/options, no validation; behavior is fixed and print-based.
- Relies on correct external definition of `VEC_SIZE`; mismatches can select wrong operand width.
- `USE_WIDE_CHAR -> REG_WIDTH 32` is policy baked into output; incorrect use context could force unintended 32-bit forms.
- Year in copyright block is dynamic (`datetime.today().year`), so outputs vary across years.

### Study notes
- `8 << i` drives width series `8,16,32,64`.
- Register name selection uses `reg[3 - i]`, reversing list order to map width correctly.
- `kunpack` is handled specially: generated only for 8/16/32 via adjacent suffix pairs (`bw`, `wd`, `dq`).


