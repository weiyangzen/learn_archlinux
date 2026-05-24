# Research: sources/virtualization-containers/qemu/disas/mips.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/disas/mips.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/disas/mips.c/chunk-803362d2024a-00001-of-00002_research.md` |
| 2 | 262144-274602 | `Docs/researches/chunks/sources/virtualization-containers/qemu/disas/mips.c/chunk-803362d2024a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-803362d2024a-00001-of-00002`

### `sources/virtualization-containers/qemu/disas/mips.c` (chunk 1/2)

**Purpose**
- Implements MIPS disassembly tables and logic used by QEMU’s binutils-style disassembler path.
- Defines instruction metadata, ISA/CPU membership flags, register naming schemes, and the core decode/print pipeline for 32-bit instruction words.
- This chunk is a partial file view and ends mid-function (`print_mips16_insn_arg`) inside `#if 0` code.

**Important symbols and configuration**
- Core instruction model:
  - `struct mips_opcode { name, args, match, mask, pinfo, pinfo2, membership }`
  - `mips_builtin_opcodes[]` (very large opcode table: base MIPS + R6 + MSA + DSP + MT + vendor-specific + aliases/macros).
- Decode/format constants:
  - `OP_MASK_*`, `OP_SH_*` bitfield macros for all instruction layouts.
  - Operand mini-language in `args` strings (including `+` extension sequences).
- Semantics flags:
  - `INSN_*` / `INSN2_*` describe read/write hazards, branch-delay behavior, traps, FP usage, aliasing.
  - ISA/ASE/chip masks (`INSN_ISA*`, `INSN_DSP*`, `INSN_MSA`, etc.) and convenience macros (`I32R6`, `D33`, `MSA`, …).
- Architecture/name selection:
  - `mips_abi_choices[]`, `mips_arch_choices[]`
  - `set_default_mips_dis_options`, `parse_mips_dis_options`
  - Option keys: `gpr-names`, `fpr-names`, `cp0-names`, `hwr-names`, `reg-names`.
- Runtime entry points:
  - `print_insn_big_mips`, `print_insn_little_mips` -> `_print_insn_mips` -> `print_insn_mips` -> `print_insn_args`.

**Dependencies**
- Headers: `qemu/osdep.h`, `qemu/bitops.h`, `disas/dis-asm.h`.
- Uses `disassemble_info` callbacks (`read_memory_func`, `fprintf_func`, `print_address_func`, `memory_error_func`).
- Uses endianness helpers (`bfd_getb32`, `bfd_getl32`) and bit extraction helper (`sextract32`).

**Integration role**
- Acts as the MIPS backend of QEMU’s generic disassembly framework.
- Converts raw instruction words into symbolic assembly while populating `disassemble_info` classification fields (`insn_type`, `target`, `branch_delay_insns`, etc.), which downstream tools/UI rely on.

**Risks / maintenance hotspots**
- `OPCODE_IS_MEMBER` is currently forced to always true (`#else (1 != 0)`), effectively bypassing ISA/CPU filtering safeguards.
- Global mutable/static state (`mips_*` option globals, static hash init in `print_insn_mips`) is not obviously thread-safe/reentrant.
- Opcode order is correctness-critical (explicitly documented); accidental reordering can break decode/alias resolution.
- Extremely large hand-maintained table increases drift/typo risk; several overlapping encodings rely on precise precedence and special-case checks.
- Mixed legacy/dead code (`#if 0` mips16 path) may confuse readers and hide divergence from active behavior.

**Study notes**
- Start with `print_insn_mips` + `print_insn_args`; they are the active decode/format core.
- Keep the operand-format comment block handy; it defines the domain-specific grammar used throughout the opcode table.
- Pay attention to branch-special cases in `print_insn_mips` (`bovc/bnvc`, `bgezc/bltzc/...`) that enforce operand constraints beyond mask/match.
- CP0 pretty-printing depends on `mips_cp0sel_names*` lookup; unknown `(reg,sel)` falls back to numeric `"$%d,%d"`.
- This chunk includes a substantial portion of data tables; remaining behavior/function tail is in chunk 2.

### Chunk 2: `chunk-803362d2024a-00002-of-00002`

## `sources/virtualization-containers/qemu/disas/mips.c` (chunk `262144-274602`)

### Purpose
This chunk is the operand-formatting core for MIPS16/MIPS16e disassembly, plus the function that prints supported MIPS disassembler `-M` options.  
It decodes modifier-driven operands (especially immediates/PC-relative targets), prints register lists for save/restore-style encodings, and annotates instruction metadata (`insn_type`, `data_size`, `target`, delay-slot info).

### Important symbols and configuration
- Immediate/modifier decode path keyed by `type` characters: `< > [ ] 4 5 H W D j 6 8 V C U k K p q A B E a l L m M`.
- Decode controls:
  - `use_extend`, `extend`, `extbits`, `extu`, `signedp`, `shift`, `pcrel`, `branch`.
  - Bitfield macros like `MIPS16OP_SH_*`, `MIPS16OP_MASK_*`.
- Disassembly metadata updates:
  - `info->insn_type` (`dis_dref`, `dis_condbranch`, `dis_branch`, `dis_jsr`).
  - `info->data_size`, `info->target`, `info->branch_delay_insns`.
- Address handling:
  - PC-relative base calculation varies by branch/non-branch and extend usage.
  - GDB flavor special-case keeps odd target bit for some branches/jumps.
- Save/restore decoding (`m`/`M`):
  - Uses masks for args/statics/`$ra`/`$s*`, computes frame size, prints compact ranges.

### Dependencies
- `disassemble_info` callback API:
  - `fprintf_func`, `print_address_func`, `read_memory_func`.
- BFD types/helpers:
  - `bfd_vma`, `bfd_byte`, `BFD_ENDIAN_BIG`, `bfd_getb16`, `bfd_getl16`, `bfd_target_unknown_flavour`.
- Tables/constants:
  - `mips_gpr_names`, `mips_abi_choices`, `mips_arch_choices`.
  - `MIPS16_ALL_ARGS`, `MIPS16_ALL_STATICS`, `ARRAY_SIZE`.

### Integration role
- This code is on the hot path for textual disassembly output and symbolic target resolution.
- It also supplies semantic hints (branch/load/reference classification) consumed by disassembler frontends and tooling behavior.
- `print_mips_disassembler_options()` exposes user-facing configuration contract for register naming and architecture-specific naming modes.

### Risks and caveats
- Explicit `FIXME` ambiguity:
  - Some encodings assumed as loads (`lw`) though they may be `addiu`/`la`.
- Delay-slot base-address heuristic is documented as unreliable (may inspect data as if instruction).
- `abort()` on unknown modifiers is fail-fast but harsh for malformed/new encodings.
- Sign/extend/shift interactions are subtle; small mistakes can silently corrupt printed immediates/targets.

### Study notes
- Build a modifier-to-semantics table from this switch; it is the key mental model.
- Trace `use_extend` vs non-extend paths separately.
- Verify PC-relative target math for three paths: branch, extended non-branch, and delay-slot heuristic path.
- Cross-check metadata side effects (`insn_type`, `data_size`) since they affect downstream analysis behavior.
