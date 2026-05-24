### `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenRegisterInfo.inc` (chunk `00001/00002`)

**Purpose**
- Auto-generated AArch64 register metadata (LLVM TableGen output vendored into Capstone).
- Provides numeric IDs and machine-readable tables that drive register decoding/aliasing/class membership for AArch64 disassembly support.

**Important symbols/configuration**
- Compile-time section gates:
  - `GET_REGINFO_ENUM`: emits enums.
  - `GET_REGINFO_MC_DESC`: emits dense metadata tables.
- Large enums define:
  - Physical/virtual register IDs (`AArch64_*`, ending at `AArch64_NUM_TARGET_REGS`).
  - Register class IDs (`...RegClassID`).
  - Alternate name indices (`AArch64_NoRegAltName`, `vlist1`, `vreg`).
  - Subregister indices (`AArch64_*sub*`, including composed chains).
- Data tables (partial in this chunk):
  - `AArch64RegDiffLists`, `AArch64SubRegIdxLists`: compact encoded relationships.
  - `AArch64RegDesc`: per-register descriptor entries using offset/index fields.
  - Many class membership arrays + bitsets (`FPR*`, `GPR*`, `ZPR*`, `PPR*`, pair/tuple classes, SVE/SME-related classes).

**Dependencies**
- Depends on LLVM MC-style types/macros (`MCPhysReg`, `MCRegisterDesc`) and integer types (`uint8_t`, `uint16_t`).
- Relies on companion generated tables (names, aliases, class descriptors) not shown in this chunk.
- Generated from upstream AArch64 TableGen definitions; not intended for manual editing.

**Integration role**
- Core lookup layer used by Capstone AArch64 backend to map instruction operands to:
  - Canonical register IDs.
  - Subregister projections.
  - Legal register classes (including scalar, SIMD/NEON, SVE `Z/P`, SME `ZA` composites).
- Numeric stability is important because many other generated/handwritten decoder pieces reference these IDs.

**Risks**
- Manual edits are high-risk and non-persistent (regen will overwrite).
- Any mismatch between this file and other generated AArch64 tables can silently break decoding/printing.
- Dense encoded tables are hard to validate by inspection; errors typically surface as wrong register aliases/classes.
- Chunk is partial; tail of `GET_REGINFO_MC_DESC` remains unseen, so full table consistency can’t be confirmed from this segment alone.

**Study notes**
- Treat this as data, not logic: review generation inputs/scripts first when debugging.
- For debugging operand/register issues, trace in order:
  1. enum register ID
  2. relevant reg class bitset
  3. subreg index list
  4. `AArch64RegDesc` offsets into companion tables.
- The presence of many SVE/SME tuple/subregister combinations indicates modern AArch64 extensions are heavily encoded here and are common sources of edge-case bugs.
