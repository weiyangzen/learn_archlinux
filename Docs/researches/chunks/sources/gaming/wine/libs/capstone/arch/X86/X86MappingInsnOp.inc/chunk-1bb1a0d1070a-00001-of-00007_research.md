## `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (chunk `0-262144`, partial)

- **Purpose**
  - Auto-generated data table mapping X86 instruction forms (`X86_*` internal opcodes) to:
    - architectural side effects (mostly `X86_EFLAGS_*`, also `X86_FPU_FLAGS_*`)
    - operand access semantics (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_IGNORE`)
  - This is metadata, not executable logic.

- **Important symbols / structure seen**
  - Entry pattern is consistently:
    - comment with internal form + public instruction id (`X86_INS_*`) + mnemonic
    - first field: flag-effects bitmask
    - second field: operand access array ending with `0`
  - Key symbol families:
    - `X86_EFLAGS_*` (`MODIFY`, `TEST`, `RESET`, `UNDEFINED`)
    - `X86_FPU_FLAGS_*`
    - `CS_AC_*` access tags
  - Many variant suffixes encode decode/form details:
    - size/forms: `16/32/64`, `rm/rr/mr/ri/mi/...`
    - aliases/special forms: `_REV`, `_alt`, `_Int`, `_NOREX`, `_NT`

- **Dependencies**
  - Depends on Capstone X86 enum/bitmask definitions for:
    - instruction ids (`X86_INS_*`)
    - flags bitfields
    - operand access constants
  - As an `.inc`, it is intended to be `#include`d by a parent X86 mapping source file that performs lookup.

- **Integration role**
  - Provides canonical instruction semantic metadata used during/after decode for API outputs (implicit flag behavior, operand read/write behavior, and analysis helpers).
  - Enables uniform handling across a very large instruction surface (scalar, SSE/AVX-ish forms, x87, MMX, system instructions, etc.).

- **Risks / quality concerns**
  - Auto-generated file: manual edits are fragile and likely overwritten by generator runs.
  - Any generator bug propagates broadly (many duplicated patterns).
  - Some entries intentionally use `0` (unknown/none), so downstream code must tolerate incomplete metadata.
  - Variant-heavy entries (`_Int`, `_alt`, `_REV`) can diverge subtly; regressions are hard to spot without differential tests.
  - This chunk ends mid-entry (`X86_RDRAND64r`), so full-table validation cannot be done from this chunk alone.

- **Study notes**
  - Read this file as a declarative mapping database, not algorithmic code.
  - For verification, spot-check by instruction families:
    - arithmetic (`ADD/ADC/SUB/...`) vs expected CF/OF/ZF/SF behavior
    - bit-test/bit-manipulation families (`BT/BTS/BLS*`, `PDEP/PEXT`)
    - control-flow conditionals (`J*`, `CMOV*`) for `TEST_*` masks
    - x87 families for `X86_FPU_FLAGS_*`
  - When researching bugs, compare sibling variants in-place (same mnemonic, different operand forms) before assuming decoder logic is wrong.
