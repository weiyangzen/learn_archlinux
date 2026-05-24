## `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (chunk `00007/00009`)

### Purpose
This chunk is a generated decode-lookup region for Capstone’s X86 backend. It maps decoder table slots (`Table2798` … `Table11211`) to internal instruction IDs (hex values with mnemonic comments), not executable logic.

### Important symbols and configuration patterns
- `TableNNNN` blocks are dispatch tables used by the decoder state machine.
- Entries like `0xXXXX /* INSN */` map to concrete instruction forms; `0x0` means “no valid decode in this slot”.
- Operand/form suffixes are systematic and important:
  - `rm/rr/mr/ri/mi/rmi/rri` = operand/addressing form.
  - Width/mode tags: `16/32/64`, `Y`, `Z128`, `Z256`, etc.
  - EVEX mask/merge variants: `k`, `kz`, plus memory-broadcast-like forms (`rmb`, `rmbk`, `rmbkz`).
  - Special tags like `_REV`, `_Int`, `_BAD` indicate alternate/reversed/int-mode/invalid compatibility forms.
- The chunk heavily expands vector families across encoding generations:
  - SSE/SSSE3/SSE4-era ops.
  - AVX/AVX2 (`V*` forms).
  - AVX-512 with mask/zeroing permutations (large table explosion).
- Also includes privileged/system and feature-gated instruction groups (VMX/SMX/XSAVE, SHA/AES, BMI/BMI2, CRC32, MOVDIR*, etc.).

### Dependencies
- Depends on generated instruction-ID enums and decode metadata produced by the X86 TableGen pipeline used by Capstone.
- Consumed by X86 decoder runtime code that walks these tables based on opcode map, prefixes, mode, and ModRM fields.
- Relies on consistent instruction-ID numbering across generated X86 backend artifacts.

### Integration role
This file is the data backbone for byte-stream-to-instruction resolution. In Wine’s bundled Capstone, this determines whether an X86 byte pattern resolves to:
- a valid instruction variant,
- a mode-specific variant (16/32/64),
- or an invalid slot (`0x0`).

### Risks
- Manual edits are high-risk: table index/order integrity is critical.
- A single shifted/mistyped entry can silently misdecode many opcodes.
- Large AVX-512 variant matrices (`k/kz/rmb*`) are especially error-prone for regressions.
- `0x0` placeholders are semantically meaningful; changing them can incorrectly enable unsupported decodes.

### Study notes
- Treat this as generated artifact; investigate generator inputs rather than patching here.
- For debugging decode issues, correlate:
  - table index used by decoder path,
  - selected table slot value,
  - target instruction ID definition.
- Good focus areas in this chunk:
  - transitions from legacy SSE to AVX/AVX-512 expansion,
  - mode-split system instruction tables,
  - repeated masked/broadcast permutations that can hide form-specific bugs.
