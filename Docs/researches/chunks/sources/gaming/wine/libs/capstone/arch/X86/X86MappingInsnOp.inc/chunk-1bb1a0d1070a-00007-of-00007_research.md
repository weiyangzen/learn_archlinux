### CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (chunk `...00007-of-00007`)

**Purpose**
- This chunk is the tail of Capstone’s X86 instruction-op metadata table: per internal opcode variant, it records:
  - status-flag effects (EFLAGS/FPU flags bitmasks), and
  - per-operand access (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_READ|CS_AC_WRITE`, `CS_AC_IGNORE`).
- It mainly covers late-alphabet instruction families (`V*`, `W*`, `X*`), including AVX/AVX-512 vector math/shuffle/scatter plus legacy/system ops.

**Important symbols/configuration seen**
- Entry shape: `{ <flags_mask_or_0>, { <op0_access>, <op1_access>, ... , 0 } }`.
- Comment triples map variants to canonical instruction:
  - internal form: `X86_VSUBPSZ256rrkz`
  - public id: `X86_INS_VSUBPS`
  - mnemonic: `vsubps`
- Access constants:
  - `CS_AC_WRITE`, `CS_AC_READ`, `CS_AC_READ | CS_AC_WRITE`, `CS_AC_IGNORE`.
- Flag masks:
  - `X86_EFLAGS_*` (e.g., `VTEST*`, `XOR*`, `XADD*`, `XTEST`)
  - `X86_FPU_FLAGS_*` (e.g., `WAIT`, `FXCH`/`XCH_F`)

**Dependencies**
- Depends on enum/index alignment across:
  - internal opcode variants (`X86_<variant>`),
  - public instruction ids (`X86_INS_*`),
  - whichever table/array indexes this metadata by opcode id.
- Consumed by Capstone X86 detail generation (operand access + flag side-effects), so downstream users in Wine tooling rely on this for semantic analysis.

**Integration role**
- Critical semantic layer between decode and consumer-facing metadata.
- Distinguishes variant behavior across AVX-512 suffix patterns (`k` merge-mask, `kz` zero-mask, width/encoding variants, immediates), affecting whether destination is pure write vs read-modify-write.
- Enables higher-level analyses (dataflow, side-effect classification, disasm tooling correctness).

**Notable patterns and risks in this chunk**
- Strong regularity across large AVX-512 families (`VREDUCE*`, `VRNDSCALE*`, `VSCALEF*`, `VSHUFF*`, `VSQRT*`, `VSUB*`, `VXOR*`, `VUNPCK*`), mostly consistent access semantics.
- Expected masked-merge behavior appears in many entries via `CS_AC_READ | CS_AC_WRITE` on destination.
- Some entries are explicit zero-access placeholders (`{ 0 }`), including:
  - `VZEROALL`, `VZEROUPPER` (plausible as no explicit operands),
  - but also specific arithmetic variants like `VSUBPDZrrb`, `VSUBPSZrrb` (+ `k`/`kz`) where neighboring variants carry full metadata; these stand out as potential metadata gaps.
- Scatter variants show mixed write/read modeling on memory-like operand positions; correctness is subtle and easy to regress.
- Because this is dense, repetitive table data, copy/paste or generator drift can silently introduce wrong operand access/flag info.

**Study notes**
- Treat suffixes as semantic hints when auditing:
  - `k` often implies merge (dest read+write), `kz` often pure write.
  - scalar forms (`SD/SS`) frequently include passthrough source reads.
- For confidence checks, compare suspicious zeroed entries against adjacent sibling variants in same family.
- If modifying, verify both operand access and flag masks together; semantic bugs here won’t break decode but will break analysis quality.
