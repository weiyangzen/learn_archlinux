# Research: sources/virtualization-containers/qemu/include/disas/capstone.h

Source group: `group-036366-c539b54992c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/disas/capstone.h`

**Purpose**
Compatibility wrapper for Capstone usage in QEMU disassembly code. It centralizes Capstone include behavior and provides fallback constants when Capstone is not built.

**Important symbols / configuration**
- `#ifdef CONFIG_CAPSTONE`: toggles real Capstone integration vs stub mode.
- `CAPSTONE_AARCH64_COMPAT_HEADER`, `CAPSTONE_SYSTEMZ_COMPAT_HEADER`: compatibility defines set before including `<capstone.h>`.
- Stub definitions when Capstone is disabled:
  - Arch IDs: `CS_ARCH_*` all set to `-1`.
  - Mode flags: `CS_MODE_*` all set to `0`.

**Dependencies**
- Compile-time dependency on external Capstone headers only when `CONFIG_CAPSTONE` is enabled.
- Otherwise no external dependency; relies on local macro substitutes.

**Integration role**
- Lets backend/disassembler code compile with uniform references to `CS_ARCH_*`/`CS_MODE_*` without scattering `#ifdef CONFIG_CAPSTONE` around callsites.
- Works with `dis-asm.h` Capstone fields (`cap_arch`, `cap_mode`, etc.) and Capstone helper APIs gated there.

**Risks**
- Stub values are intentionally non-functional; accidental runtime use in non-Capstone builds can silently disable Capstone paths rather than hard-fail.
- Macro drift risk if newer Capstone introduces constants not mirrored here and code assumes availability.

**Study notes**
- Treat this as a build-compatibility shim, not feature logic.
- When debugging missing disassembly features, check `CONFIG_CAPSTONE` first.

---

## `sources/virtualization-containers/qemu/include/disas/dis-asm.h`

**Purpose**
QEMU-localized disassembler interface derived from GNU binutils-style `disassemble_info`/BFD types. It defines cross-architecture disassembly metadata, callbacks, helpers, and printer entry points.

**Important symbols / configuration**
- Core typedefs: `bfd_vma`, `bfd_byte`, `asymbol`, `bfd_boolean`.
- Architecture/model enums and macros:
  - `enum bfd_architecture` plus many `bfd_mach_*` constants.
  - `enum bfd_endian`, `enum bfd_flavour`.
- Decoder result metadata:
  - `enum dis_insn_type`, fields like `insn_info_valid`, `target`, `target2`.
- Central struct: `disassemble_info`
  - Output callbacks: `fprintf_func`, `print_address_func`, `print_insn`.
  - Memory callbacks: `read_memory_func`, `memory_error_func`.
  - Target identity: `arch`, `mach`, `endian`, `flavour`.
  - Display controls: `bytes_per_line`, `bytes_per_chunk`, `display_endian`.
  - Capstone options: `cap_arch`, `cap_mode`, `cap_insn_unit`, `cap_insn_split`.
  - Plugin-oriented control: `show_opcodes`.
- Capstone API hooks:
  - Real declarations under `CONFIG_CAPSTONE`: `cap_disas_target/host/monitor/plugin`.
  - Fallback macros returning `false` when disabled.
- Endian helpers mapping to QEMU byte-swap loads:
  - `bfd_getl64/l32/l16`, `bfd_getb32/b16`.

**Dependencies**
- Includes `qemu/bswap.h` for endian load primitives (`ldq_le_p`, etc.).
- Uses C stdio types (`FILE`) and format attributes (`G_GNUC_PRINTF`) assumed from broader build includes.
- Interfaces with many architecture-specific `print_insn_*` implementations elsewhere.

**Integration role**
- This is the contract between generic disassembly callers (monitor, debug, plugins) and arch-specific decoders/printers.
- Encapsulates how bytes are fetched, formatted, and annotated across targets.
- Bridges both classic disassemblers (`print_insn_*`) and optional Capstone-backed paths.

**Risks**
- Large legacy enum/macro surface: easy to misconfigure `arch`/`mach` combinations and get wrong decode behavior.
- Callback-driven design means incorrect `read_memory_func`/address mapping can produce misleading disassembly without compile-time errors.
- `show_opcodes` and display fields can create output inconsistencies across frontends if not initialized uniformly.
- Capstone option fields exist regardless of build mode; callers may set them even when Capstone helpers are stubbed out.

**Study notes**
- Start understanding flow from `disassemble_info` initialization and callback wiring.
- For any target issue, verify `arch`, `mach`, and endianness first, then memory callback correctness.
- Capstone and non-Capstone paths coexist; trace which `print_insn`/`cap_disas_*` path is actually selected.

---

## `sources/virtualization-containers/qemu/include/disas/disas.h`

**Purpose**
Top-level public disassembly API for QEMU debug/monitor/plugin usage, plus symbol lookup plumbing.

**Important symbols / configuration**
- `CONFIG_TCG`-gated APIs:
  - `disas(FILE *out, const void *code, size_t size)`
  - `target_disas(FILE *out, CPUState *cpu, const DisasContextBase *db)`
- Always-available monitor entry:
  - `monitor_disas(Monitor *mon, CPUState *cpu, uint64_t pc, int nb_insn, bool is_physical)`
- `CONFIG_PLUGIN`-gated API:
  - `plugin_disas(...)` returning allocated disassembly text (`char *`).
- Symbol APIs/types:
  - `lookup_symbol(uint64_t orig_addr)` returns `""` if unknown.
  - `struct syminfo` linked list with callback `lookup_symbol_t`, symbol tables (`elf32`/`elf64`), string table.
  - Global `extern struct syminfo *syminfos`.

**Dependencies**
- Depends on QEMU core types (`CPUState`, `DisasContextBase`, `Monitor`) declared elsewhere.
- Symbol table structs (`elf32_sym`, `elf64_sym`) are forward-declared and populated from other modules (comment mentions `elfload.c`).

**Integration role**
- Declares the entry points higher-level components call to perform disassembly in different contexts:
  - raw host code (`disas`),
  - target CPU context (`target_disas`),
  - monitor command path (`monitor_disas`),
  - plugin consumption (`plugin_disas`).
- `syminfos`/`lookup_symbol` provide symbol resolution enrichment for disassembly output.

**Risks**
- Conditional APIs (`CONFIG_TCG`, `CONFIG_PLUGIN`) can create feature-availability differences across builds.
- Global `syminfos` list is simplistic per comment; potential lifecycle/thread-safety concerns are not addressed here.
- `plugin_disas` ownership/lifetime conventions for returned `char *` are not documented in this header.

**Study notes**
- Follow call graph from monitor/plugin command handlers into these APIs.
- Inspect `elfload.c` and symbol lookup implementation to understand symbol resolution quality and limitations.
- Verify memory ownership contract for `plugin_disas` before using in new code.

