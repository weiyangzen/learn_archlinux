# Research: sources/virtualization-containers/qemu/disas/disas-internal.h

Source group: `group-036155-3fa742f26755`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/disas/alpha.c`
- **Purpose:** Binutils-derived Alpha AXP disassembler implementation plus full opcode/operand metadata tables.
- **Important symbols/config:** `struct alpha_opcode`, `struct alpha_operand`, `alpha_opcodes[]`, `alpha_operands[]`, CPU feature flags (`AXP_OPCODE_*`), operand flags (`AXP_OPERAND_*`), and custom operand handlers (`insert_*`/`extract_*`) for fake/validated fields.
- **Dependencies:** `disas/dis-asm.h` callback surface (`read_memory_func`, `fprintf_func`, `print_address_func`), `bfd_getl32`, `bfd_*` machine/flavour enums.
- **Integration role:** `print_insn_alpha()` is the legacy non-Capstone path for Alpha decode; it does opcode match + operand validation + rendering.
- **Risks:** Table-order dependence (first match wins), very large static opcode table is hard to review, and one-time static `opcode_index` initialization is unsynchronized.
- **Study notes:** Decode is two-pass per candidate (validate fake operands first, then print real operands). Relative operands print as `memaddr + 4 + displacement`.

## `sources/virtualization-containers/qemu/disas/capstone.c`
- **Purpose:** Unified wrapper around Capstone for host, target, monitor, and plugin disassembly output.
- **Important symbols/config:** `cap_disas_start`, `cap_disas_target`, `cap_disas_host`, `cap_disas_monitor`, `cap_disas_plugin`; TLS `cap_insn`; `CS_OPT_SKIPDATA`; S390x custom skip callback.
- **Dependencies:** Capstone API (`cs_open`, `cs_option`, `cs_disasm_iter`, `cs_malloc`, `cs_close`) and `disassemble_info` callbacks.
- **Integration role:** Preferred path when `info->cap_arch >= 0`; all frontends call these helpers before legacy per-arch `print_insn`.
- **Risks:** No handle caching (re-open/close every call), plugin path does not check `read_memory_func` result, and disagreement warnings indicate frontend/backend decode drift.
- **Study notes:** Formatting is controlled by `cap_insn_unit` and `cap_insn_split`; target/monitor flows preserve fractional instruction bytes across buffer refills.

## `sources/virtualization-containers/qemu/disas/disas-common.c`
- **Purpose:** Shared initialization/utilities for all disassembly modes.
- **Important symbols/config:** Global `syminfos`, `disas_initialize_debug`, `disas_initialize_debug_target`, `disas_gstring_printf`, `lookup_symbol`.
- **Dependencies:** `CPUState` class hook `disas_set_info`, GLib `GString`, `disassemble_info` callback fields.
- **Integration role:** Centralizes baseline `CPUDebug` setup and common callback defaults (memory error, symbol probe, address printing).
- **Risks:** Global `syminfos` is simple linked-list global state; no synchronization shown.
- **Study notes:** `disas_gstring_printf` intentionally abuses `FILE *` as a `GString *` transport used by monitor/plugin call paths.

## `sources/virtualization-containers/qemu/disas/disas-host.c`
- **Purpose:** Host-side disassembly entrypoint for raw host code buffers.
- **Important symbols/config:** `host_read_memory`, `host_print_address`, `initialize_debug_host`, `disas`.
- **Dependencies:** Compile-time host arch macros choose Capstone (`cap_arch/cap_mode`) or legacy printers (`print_insn_*`).
- **Integration role:** Implements the `disas(FILE*, code, size)` flow used for debugging host-generated code.
- **Risks:** Arch-selection is macro-heavy and easy to regress when adding platforms; fallback quality depends on legacy printer availability.
- **Study notes:** Uses Capstone first when configured, then falls back to `print_insn_od_host` if no arch-specific printer was set.

## `sources/virtualization-containers/qemu/disas/disas-internal.h`
- **Purpose:** Internal disassembly glue declarations shared across disas modules.
- **Important symbols/config:** `CPUDebug` struct (`disassemble_info` + `CPUState *`), init helpers, generic octal-dump printers.
- **Dependencies:** `disas/dis-asm.h` types and external `CPUState` declaration context from includers.
- **Integration role:** Unifies per-mode modules (`host`, `target`, `monitor`) around one context type.
- **Risks:** Header assumes includer order provides `CPUState`; coupling is implicit.
- **Study notes:** Minimal but central; changes here ripple through all disassembly frontends.

## `sources/virtualization-containers/qemu/disas/disas-mon.c`
- **Purpose:** Monitor command disassembly for virtual or physical target memory.
- **Important symbols/config:** `virtual_read_memory`, `physical_read_memory`, `monitor_disas`.
- **Dependencies:** `cpu_memory_rw_debug`, `address_space_read`, monitor output APIs, `disas_initialize_debug_target`.
- **Integration role:** User-facing monitor disassembly path; routes through Capstone monitor mode when available.
- **Risks:** Physical vs virtual mode correctness depends on caller choice; read failures are surfaced but partial decode behavior is mode-dependent.
- **Study notes:** Collects output in `GString`, then emits once via `monitor_puts`.

## `sources/virtualization-containers/qemu/disas/disas-target.c`
- **Purpose:** Target-side disassembly from translator-provided instruction stream.
- **Important symbols/config:** `translator_read_memory`, `target_disas`, `plugin_disas` (`CONFIG_PLUGIN`).
- **Dependencies:** Translator API (`translator_st`, `translator_st_len`), CPU debug init, optional Capstone path.
- **Integration role:** Bridges TCG translation context (`DisasContextBase`) to human-readable target assembly.
- **Risks:** Decode-size mismatches trigger explicit warnings; plugin mode assumes single-instruction intent and returns empty string when unsupported.
- **Study notes:** `plugin_disas` suppresses address printing and returns heap-owned C string from `GString`.

## `sources/virtualization-containers/qemu/disas/hexagon.c`
- **Purpose:** Hexagon packet-aware disassembler wrapper.
- **Important symbols/config:** `print_insn_hexagon`, `PACKET_BUFFER_LEN`, `PACKET_WORDS_MAX`, `is_packet_end`, `disassemble_hexagon`.
- **Dependencies:** Hexagon CPU defs via `info->target_info`, target helpers in `target/hexagon/cpu_bits.h`, `read_memory_func`.
- **Integration role:** Legacy per-arch printer for Hexagon where packet boundaries matter.
- **Risks:** If packet end isn’t found in max words, emits `<invalid>` and advances max packet size; first-read failure return differs from many other printers.
- **Study notes:** Reads word-by-word until packet terminator, then disassembles whole packet into a temporary `GString`.

## `sources/virtualization-containers/qemu/disas/hppa.c`
- **Purpose:** Full PA-RISC disassembler (large binutils-derived implementation) including opcode database and operand DSL interpreter.
- **Important symbols/config:** `pa_opcodes[]`, `struct pa_opcode`, many extract/reassemble helpers, condition/completer name tables, `print_insn_hppa`.
- **Dependencies:** `disas/dis-asm.h`, big-endian word fetch (`bfd_getb32`), `disassemble_info` callbacks.
- **Integration role:** Legacy decode backend for HPPA when selected by arch setup.
- **Risks:** Very high complexity and maintenance burden; decode correctness depends on strict opcode ordering and dense operand-character grammar.
- **Study notes:** The operand-encoding legend near the opcode table is essential; `print_insn_hppa` is effectively an interpreter for that legend over matched opcode entries.

