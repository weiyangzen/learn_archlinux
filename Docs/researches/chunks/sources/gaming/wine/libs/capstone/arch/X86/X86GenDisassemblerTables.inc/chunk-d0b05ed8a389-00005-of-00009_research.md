## `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (chunk `d0b05ed8a389-00005-of-00009`)

### Purpose
This chunk is a large, generated lookup slice of X86 disassembler context classes (`IC_*`) indexed by numeric slots. It appears to map prefix/encoding-state combinations to decode contexts used before opcode interpretation.

### Important symbols / configuration patterns
- Core families present:
  - Legacy-like: `IC`, `IC_64BIT`, `IC_64BIT_REXW`, `IC_OPSIZE`, `IC_ADSIZE`, and combined variants.
  - VEX: `IC_VEX`, `IC_VEX_W`, `IC_VEX_L`, plus `*_XS`, `*_XD`, `*_OPSIZE`.
  - EVEX: `IC_EVEX_*` with extended features:
    - vector length: `L`, `L2`
    - masking: `K`, `KZ`
    - broadcast/RC-like flag class: `B`
    - combinations like `IC_EVEX_L2_W_OPSIZE_KZ`, `IC_EVEX_L_W_XD_B`, etc.
- Repetition is highly regular in fixed-size blocks, suggesting bitfield-driven Cartesian expansion over prefix bits (64-bit mode, REX.W, size overrides, SIMD prefix class XS/XD, VEX/EVEX modifiers).

### Dependencies
- Depends on `IC_*` enum/constant definitions declared elsewhere in generated/decoder headers.
- Depends on decode logic that interprets this table by index (index construction logic is not in this chunk).
- As a generated `.inc`, it likely depends on LLVM/Capstone tablegen inputs, not manual source authoring.

### Integration role
- This table is part of the fast-path dispatch in the X86 decoder: index -> context class -> narrower opcode table path.
- It bridges architectural mode/prefix state with the correct opcode semantics domain (legacy vs VEX vs EVEX variants).

### Risks
- Extremely sensitive to index alignment: any off-by-one or mismatched generator version can silently misdecode many instructions.
- Manual edits are unsafe due to dense repetitive structure and implicit index contracts.
- Large static table footprint can affect cache behavior, though it trades memory for decode speed/predictability.

### Study notes
- Best read as generated state-space expansion, not line-by-line logic.
- To understand meaning, pair with:
  1. `IC_*` definitions/comments,
  2. index-bit construction code,
  3. the tablegen source that emits this array.
- The transitions around boundaries (e.g., legacy -> VEX -> EVEX `K/KZ/B`, `L/L2`) are useful landmarks for reconstructing the encoded state dimensions.
