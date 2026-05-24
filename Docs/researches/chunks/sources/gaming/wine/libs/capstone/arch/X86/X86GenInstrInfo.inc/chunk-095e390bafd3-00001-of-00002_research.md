## `sources/gaming/wine/libs/capstone/arch/X86/X86GenInstrInfo.inc` (chunk `095e390bafd3-00001-of-00002`)

- **Purpose**
  - Auto-generated TableGen include that defines the X86 instruction enum IDs when `GET_INSTRINFO_ENUM` is set.
  - This chunk is primarily the large `enum { ... }` mapping symbolic op names (e.g., `X86_ADD64rr`) to stable integer IDs.

- **Important symbols/config**
  - Macro gate: `#ifdef GET_INSTRINFO_ENUM` + `#undef GET_INSTRINFO_ENUM`.
  - Explicit numeric assignments start at `X86_AAA = 146`, indicating IDs are part of a larger global numbering scheme.
  - Naming encodes operand/encoding variants:
    - Operand forms: `rr`, `rm`, `mr`, `ri`, `mi`, `rri`, `rmi`, etc.
    - Width/ISA markers: `8/16/32/64`, `Y`, `Z128/Z256/Z`, AVX-512 mask forms (`k`, `kz`), plus `_REV`, `_alt`, `_Int`, `_NOREX`, `_NT`.

- **Dependencies**
  - Depends on LLVM TableGen generation pipeline (not hand-maintained source).
  - Consumed by code that includes this `.inc` with the appropriate macro defined.
  - Coupled to other generated X86 tables (descriptors/decoder metadata) that must agree on enum ordering.

- **Integration role**
  - Provides canonical instruction IDs used across decode/disassembly internals (lookup tables, instruction metadata, formatting/output layers).
  - Acts as the glue key between mnemonic-like names and table-driven runtime behavior.

- **Risks**
  - Manual edits are unsafe and will be overwritten.
  - Any enum reorder/regeneration mismatch can break table alignment in other generated arrays.
  - Numeric-ID assumptions in downstream code/tests are brittle across regeneration.
  - This is a partial chunk; descriptor sections are not visible here, so behavior cannot be inferred from enums alone.

- **Study notes**
  - Treat this file as generated data, not logic.
  - For understanding semantics, cross-reference matching descriptor tables and decoder tables in the other generated sections/chunk.
  - Use naming patterns to quickly classify instruction families and operand encodings before diving into decoder internals.
