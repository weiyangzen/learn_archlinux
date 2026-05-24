### `sources/virtualization-containers/qemu/disas/nanomips.c` (chunk `chunk-5b27ec8b66c3-00003-of-00003`)

**Purpose**
- Defines the late-stage nanoMIPS decode tables and dispatch logic for 16/32/48-bit instruction disassembly.
- Implements recursive table matching (`Disassemble`) and public entrypoint (`print_insn_nanomips`) that reads instruction words, formats raw words, and prints mnemonic text.

**Important symbols / configuration**
- Table hierarchy roots:
  - `MAJOR` selects between `P32` and `P16`.
  - `P32` and `P16` expand into many nested pools (`Pool`) for ISA families.
- Table entry structure usage:
  - `type`: `pool`, `instruction`, `branch_instruction`, `call_instruction`, `return_instruction`, `reserved_block`.
  - `mask` + `value`: opcode match logic.
  - `condition`: optional predicate for ambiguous encodings.
  - `disassembly`: formatter callback.
  - `instructions_size`: `16`, `32`, `48`.
- Feature gating flags visible in entries:
  - `CP1_`, `CP2_`, `CP0_`, `MIPS64_`, `DSP_`, `XMMS_`, `EVA_`, `XNP_`, `EJTAG_`, `MCU_`, `VZ_`, etc.
- Key functions:
  - `Disassemble(...)`: recursive matcher; returns size or negative error code.
  - `nanomips_dis(...)`: wraps dispatch with `sigsetjmp` runtime-fault protection.
  - `read_u16(...)`: target memory read + endian swap.
  - `print_insn_nanomips(...)`: binutils-style disassembler entrypoint.

**Dependencies**
- GLib: `g_strdup`, `g_autofree`.
- BFD/binutils disassembler interfaces: `bfd_vma`, `disassemble_info`, callback hooks (`read_memory_func`, `memory_error_func`, `fprintf_func`).
- Host/target-endian macros and helpers: `BFD_ENDIAN_BIG`, `HOST_BIG_ENDIAN`, `bswap16s`.
- Runtime guard primitives: `sigsetjmp`, `unlikely`.

**Integration role**
- This chunk is the decode backbone for many opcode classes:
  - FP/CP1 arithmetic, conversions, compares (`POOL32F*`).
  - Integer shifts/bitfield ops and special MIPS64 ops (`P_SHIFT`, `POOL32S*`).
  - Load/store addressing forms (`GP`, `U12`, `S9`, EVA, LL/SC families).
  - Branch/call/jump compressed and full-size variants (`P_BAL`, `P_J`, `P_BR*`, `P16_BR`).
- `print_insn_nanomips` is the glue point expected by disassembler frameworks.

**Risks / issues spotted**
- Likely 48-bit read bug in `print_insn_nanomips`:
  - In 48-bit path, third halfword is read into `words[1]` again (`memaddr + 4`) instead of `words[2]`.
  - Consequences: wrong opcode assembly for 48-bit decode, incorrect raw-word printout, possible decode failures/mis-disassembly.
- Recursive first-match decode is order-sensitive; any table reordering can silently alter decoded mnemonics.
- Large use of `reserved_block` means coverage gaps are encoded as “reserved instruction”; easy to misinterpret missing implementation vs true ISA reservation.
- Error reporting is string-based with negative codes; callers may ignore semantic difference between “reserved” and “failed to disassemble”.

**Study notes**
- Mentally model decoding as a trie: each `pool` narrows mask/value space until a terminal formatter callback.
- For debugging wrong mnemonic output, inspect:
  1. word fetch/endianness (`read_u16`),
  2. top-level route (`MAJOR` → `P32`/`P16`),
  3. first matching pool order,
  4. optional `condition` callback behavior.
- If validating ISA coverage, focus on dense families (`POOL32F*`, `POOL32S*`, `P_LS_*`) and compare reserved slots against spec.
