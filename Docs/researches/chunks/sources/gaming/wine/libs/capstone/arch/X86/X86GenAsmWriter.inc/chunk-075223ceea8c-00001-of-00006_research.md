## CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86GenAsmWriter.inc` (bytes 0–262144)

- **Purpose**
  - Auto-generated X86 assembly printer fragment (TableGen output) for Capstone/LLVM MC layer.
  - Provides mnemonic/template string storage plus opcode-to-print metadata used by `printInstruction(MCInst *MI, SStream *O)`.

- **Key symbols and data structures**
  - `printInstruction(MCInst *MI, SStream *O)`: entry point for instruction text emission.
  - `#ifndef CAPSTONE_DIET` guarded `AsmStrs[]`: compact char blob of mnemonics/templates separated by `0`, with tabs (`9`) and operand text fragments embedded.
  - `OpInfo0[]` (`uint32_t`): large opcode-indexed table mapping instruction enums (comments like `// ADD32rr`) to packed print info values.
  - Early `OpInfo0` entries for pseudo/meta ops (`PHI`, `INLINEASM`, `DBG_VALUE`, patchable/XRay markers) and then real ISA ops (integer, SSE/AVX/AVX512, system, x87, MMX, etc.).

- **Configuration behavior**
  - `CAPSTONE_DIET` excludes large asm string table to reduce footprint.
  - File header explicitly says generated; manual edits are not durable.

- **Dependencies**
  - Relies on Capstone/LLVM MC types (`MCInst`, `SStream`) and instruction enum ordering generated elsewhere (must match this table exactly).
  - Tied to TableGen pipeline and X86 backend instruction definitions.

- **Integration role**
  - Sits in disassembly output stage: decode result (`MCInst` opcode + operands) -> lookup template/flags in generated tables -> write AT&T-style textual assembly.
  - Supports broad ISA coverage, including legacy x87/MMX and modern AVX-512 forms with mask/SAE template variants.

- **Risks / maintenance concerns**
  - **High coupling risk**: enum order or instruction-definition drift will corrupt output if this file isn’t regenerated in lockstep.
  - **Readability/debuggability**: packed integers in `OpInfo0` are opaque without generator logic.
  - **Binary size/memory**: very large static tables; diet mode exists partly to mitigate this.
  - **Patch risk**: manual edits likely lost on regeneration and may break offset assumptions in string references.

- **Study notes**
  - Treat this file as a generated artifact; inspect TableGen sources/generator code to understand bitfield layout of `OpInfo0` values.
  - For debugging wrong mnemonics, verify:
    1. opcode enum alignment,
    2. `AsmStrs` offset correctness,
    3. regeneration consistency after backend changes.
  - This chunk is partial (ends mid-`OpInfo0` around `VFMADD...` entries), so helper tables/functions that may follow are not visible here.
