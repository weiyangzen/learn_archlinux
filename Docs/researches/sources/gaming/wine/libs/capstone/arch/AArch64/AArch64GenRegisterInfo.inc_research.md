# Research: sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenRegisterInfo.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenRegisterInfo.inc`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenRegisterInfo.inc/chunk-9c87a5e2614b-00001-of-00002_research.md` |
| 2 | 262144-301020 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenRegisterInfo.inc/chunk-9c87a5e2614b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9c87a5e2614b-00001-of-00002`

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

### Chunk 2: `chunk-9c87a5e2614b-00002-of-00002`

## CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenRegisterInfo.inc` (chunk `00002/00002`)

- **Purpose**
  - This tail chunk defines large static register-class data used by Capstone’s AArch64 backend: per-class member lists (`MCPhysReg[]`), bitset encodings (`uint8_t ...Bits[]`), and the final `AArch64MCRegisterClasses[]` dispatch table.
  - It is metadata, not algorithmic logic: the runtime uses it to answer “which physical regs belong to class X?” and related subregister-constrained class queries.

- **Important symbols / configuration**
  - Repeating pattern:
    - `static const MCPhysReg <ClassName>[] = { ... };`
    - `static const uint8_t <ClassName>Bits[] = { ... };`
  - Final registry:
    - `static const MCRegisterClass AArch64MCRegisterClasses[] = { ... };`
    - Each entry is `{ regs_array, bitset_array, sizeof(bitset_array) }`.
  - Preprocessor boundary shown:
    - Ends under `#endif // GET_REGINFO_MC_DESC`, indicating this section is compiled only for MC descriptor emission.
  - Notable class families visible in this chunk:
    - `GPR64x8Class...` variants with many constraint combinations (`x8sub_*`, intersections with `GPR64noip`, `tcGPR64`, `rtcGPR64`, `GPR64arg`, matrix-index subsets).
    - SME/ZA-related classes: `MPR`, `MPR8`, `MPR16`, `MPR32`, `MPR64`, `MPR128`.
    - Vector/scalar composite classes (`QQ`, `QQQ`, `QQQQ`, `ZPR2/3/4`, and mixed `_with_*sub_*` forms).

- **Dependencies**
  - Depends on prior definitions of:
    - `MCPhysReg`, `MCRegisterClass`.
    - Register enumerants/macros like `AArch64_X*`, `AArch64_ZA`, `AArch64_ZAH*`, `AArch64_ZAB*`.
  - Depends on generated consistency across the file: class arrays and `Bits` arrays must match names and ordering used in `AArch64MCRegisterClasses`.

- **Integration role**
  - Serves as a generated lookup backbone for AArch64 register-class semantics inside Capstone (via LLVM-derived MC layer structures).
  - The final table order is critical: consumers that index register classes by generated IDs rely on this exact sequence.

- **Risks**
  - High fragility to manual edits: name/order mismatches between arrays and table entries can silently corrupt class resolution.
  - Large combinatorial class set (`GPR64x8Class...`) increases maintenance and review difficulty.
  - Bitset correctness is opaque in raw hex; regressions are hard to detect without regeneration/tests.

- **Study notes**
  - Treat this file as generated artifact; investigate the upstream TableGen `.td` sources for real intent.
  - For debugging class membership, map from class name in `AArch64MCRegisterClasses` to its paired `MCPhysReg[]` and `Bits[]`.
  - Because this is chunk `2/2`, behavioral meaning of many class names likely depends on definitions and comments in chunk `1/2`.
