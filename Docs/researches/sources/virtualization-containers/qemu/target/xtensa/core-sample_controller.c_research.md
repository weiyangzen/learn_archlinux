# Research: sources/virtualization-containers/qemu/target/xtensa/core-sample_controller.c

Source group: `group-036773-0e86054b7be5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/Kconfig`
- **Purpose:** Declares Xtensa target config knob and semihosting implication.
- **Important config:** `config XTENSA`; `imply SEMIHOSTING if TCG`.
- **Dependencies:** Kconfig symbols `TCG`, `SEMIHOSTING`.
- **Integration role:** Ensures Xtensa TCG builds can expose semihosting support without hard `select`.
- **Risks:** `imply` is soft; semihosting may still be disabled by other constraints.
- **Study notes:** Check how Xtensa semihosting hooks are wired in `xtensa-semi.c`.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-dc232b.c`
- **Purpose:** Registers Xtensa core model `dc232b`.
- **Important symbols/config:** `XtensaConfig dc232b`, `DEFAULT_SECTIONS`, `REGISTER_CORE(dc232b)`, computed clock `(NANOSECONDS_PER_SECOND / 64) / 1000`.
- **Dependencies:** `cpu.h`, `overlay_tool.h`, generated `core-isa.h`, `xtensa-modules.c.inc`, `gdb-config.c.inc`.
- **Integration role:** Supplies per-core ISA/regmap/options into runtime class registration.
- **Risks:** Heavy reliance on generated overlays; stale/generated mismatch breaks decode/debug behavior.
- **Study notes:** Compare this clock expression with fixed-clock cores to understand expected timer behavior.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-dc233c.c`
- **Purpose:** Registers core model `dc233c`.
- **Important symbols/config:** `.name = "dc233c"`, `.clock_freq_khz = 10000`, `REGISTER_CORE(dc233c)`.
- **Dependencies:** Same generated-overlay pipeline as other core files.
- **Integration role:** Adds one selectable CPU type with its own ISA and gdb register map.
- **Risks:** Regmap/ISA discrepancies can cause gdb register misalignment.
- **Study notes:** Core file follows standard minimal template used by import tooling.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-de212.c`
- **Purpose:** Registers core model `de212`.
- **Important symbols/config:** `.clock_freq_khz = 40000`, `REGISTER_CORE(de212)`.
- **Dependencies:** Generated core descriptors and overlay macros.
- **Integration role:** Provides a nommu-capable default candidate on little-endian builds (see `cpu.h` defaults).
- **Risks:** Wrong overlay macros propagate into many default sections silently.
- **Study notes:** Good reference of baseline core without extra opcode translator chain.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-de233_fpu.c`
- **Purpose:** Registers FPU-enabled core model `de233_fpu`.
- **Important symbols/config:** `.opcode_translators = { &xtensa_core_opcodes, &xtensa_fpu_opcodes, NULL }`, includes `core-matmap.h`.
- **Dependencies:** Core + FPU translator tables and generated overlay artifacts.
- **Integration role:** Extends opcode translation dispatch beyond base core set.
- **Risks:** Translator ordering matters; missing opcode mapping results in unimplemented decode paths.
- **Study notes:** Contrast with `dsp3400` using `xtensa_fpu2000_opcodes`.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-dsp3400.c`
- **Purpose:** Registers DSP/FPU2000-style core model `dsp3400`.
- **Important symbols/config:** `.opcode_translators = { &xtensa_core_opcodes, &xtensa_fpu2000_opcodes, NULL }`.
- **Dependencies:** Generated core files plus FPU2000 translator table.
- **Integration role:** Enables alternate floating-point opcode semantics table.
- **Risks:** Wrong FPU translator selection would cause instruction semantic drift.
- **Study notes:** Useful comparison point for FPU helper paths shared vs core-specific decode tables.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-fsf.c`
- **Purpose:** Registers `fsf` core (big-endian default model in headers).
- **Important symbols/config:** GDB map intentionally stubbed with `XTREG_END`; `.clock_freq_khz = 10000`.
- **Dependencies:** Generated ISA/modules; no populated gdb config.
- **Integration role:** Provides a model with explicit lack of gdb core register support.
- **Risks:** Debugging expectations may fail; gdb register access is intentionally incomplete.
- **Study notes:** Endian-dependent default CPU macros in `cpu.h` point to this model for BE.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-lx106.c`
- **Purpose:** Registers `lx106` core model.
- **Important symbols/config:** Standard `XtensaConfig` template, `.clock_freq_khz = 40000`.
- **Dependencies:** Generated core files and overlay defaults.
- **Integration role:** Adds another selectable concrete Xtensa CPU type.
- **Risks:** Core-specific generated headers define behavior; manual edits here are minimal.
- **Study notes:** Since it follows template exactly, most behavior is in generated `core-*` artifacts.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-sample_controller.c`
- **Purpose:** Registers `sample_controller` core.
- **Important symbols/config:** `.clock_freq_khz = 10000`, standard default sections.
- **Dependencies:** Same generated artifacts pattern.
- **Integration role:** Likely sample/reference core for configuration pipeline.
- **Risks:** Name suggests example usage; may not reflect production-grade feature coverage.
- **Study notes:** Good candidate to inspect when learning overlay import output.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-test_kc705_be.c`
- **Purpose:** Registers test-oriented big-endian-like core `test_kc705_be`.
- **Important symbols/config:** `.clock_freq_khz = 40000`, standard registration macro path.
- **Dependencies:** Generated ISA/regmap/modules.
- **Integration role:** Supports testing/validation of specific configuration set.
- **Risks:** Test cores can diverge from real silicon expectations.
- **Study notes:** Check endian-gated `REGISTER_CORE` macro behavior in `overlay_tool.h`.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-test_mmuhifi_c3.c`
- **Purpose:** Registers test core `test_mmuhifi_c3`.
- **Important symbols/config:** Standard core template, `.clock_freq_khz = 40000`.
- **Dependencies:** Generated files under `core-test_mmuhifi_c3/`.
- **Integration role:** Adds MMU-focused test core variant.
- **Risks:** MMU-heavy configs interact with complex `mmu_helper.c` code paths.
- **Study notes:** Pair with `mmu_helper.c` to validate translation/autorefill behavior.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/cores.list`
- **Purpose:** Build manifest of core source files.
- **Important symbols/config:** One filename per line, consumed by Meson.
- **Dependencies:** `meson.build` reads and splits this list.
- **Integration role:** Central switchboard for which core models get compiled.
- **Risks:** Missing newline/entry silently drops a CPU model from build.
- **Study notes:** `import_core.sh` appends to this file automatically.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/cpu-param.h`
- **Purpose:** Defines target page size and virtual address space bits for Xtensa.
- **Important config:** `TARGET_PAGE_BITS 12`; `TARGET_VIRT_ADDR_SPACE_BITS` is `30` user-only, `32` system.
- **Dependencies:** `CONFIG_USER_ONLY`.
- **Integration role:** Feeds core memory/TCG assumptions globally for this target.
- **Risks:** User/system split affects pointer wrapping and address truncation semantics.
- **Study notes:** Cross-check with `xtensa_cpu_tcg_ops.pointer_wrap` usage.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/cpu-qom.h`
- **Purpose:** QOM type declarations for Xtensa CPU classes.
- **Important symbols/config:** `TYPE_XTENSA_CPU`, `OBJECT_DECLARE_CPU_TYPE`, `XTENSA_CPU_TYPE_NAME(model)`.
- **Dependencies:** QEMU object model (`hw/core/cpu.h`).
- **Integration role:** Provides naming/typing primitives used by registration and lookup.
- **Risks:** Type-name mismatches break `-cpu` model resolution.
- **Study notes:** `xtensa_cpu_class_by_name` in `cpu.c` depends on this naming scheme.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/cpu.c`
- **Purpose:** Core CPU class implementation: reset, realize, TB state keys, TCG hooks, class wiring.
- **Important symbols/config:** `xtensa_get_tb_cpu_state`, `xtensa_cpu_reset_hold`, `xtensa_cpu_realizefn`, `xtensa_tcg_ops`, `xtensa_sysemu_ops`, `type_init`.
- **Dependencies:** CPU/QOM infra, TCG ops, memory subsystem (`!CONFIG_USER_ONLY`), gdb hooks, softfloat init.
- **Integration role:** Main runtime glue between generic QEMU CPU execution and Xtensa-specific state/semantics.
- **Risks:** TB flags packing is subtle (loop/window/debug/cpenable bits); mistakes can cause wrong translation reuse. Reset behavior differs strongly between user/system modes.
- **Study notes:** Track `env->config` lifecycle from class data to init/reset; it drives most behavior.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/cpu.h`
- **Purpose:** Primary Xtensa target ABI/state header: options, registers, config/state structs, APIs, TB flag layout.
- **Important symbols/config:** `XtensaConfig`, `CPUXtensaState`, option enums, SR indices (`PS`, `VECBASE`, etc.), exception causes, helper prototypes, default CPU model macros.
- **Dependencies:** QEMU CPU interfaces, clock, xtensa ISA library types.
- **Integration role:** Shared contract across translator, helpers, MMU, debug, GDB, and core registration files.
- **Risks:** Many constants are architectural truth; small enum/index drift causes widespread silent corruption.
- **Study notes:** Understand inline helpers `xtensa_option_enabled`, `xtensa_get_cintlevel`, `xtensa_get_cring` first; they gate critical behavior everywhere.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/dbg_helper.c`
- **Purpose:** Emulates debug register side effects for instruction/data breakpoints.
- **Important symbols/config:** `HELPER(wsr_ibreakenable)`, `HELPER(wsr_ibreaka)`, `HELPER(wsr_dbreaka)`, `HELPER(wsr_dbreakc)`, `xtensa_debug_check_breakpoint`.
- **Dependencies:** QEMU breakpoint/watchpoint APIs, debug level and register config from `env->config`.
- **Integration role:** Connects guest debug SR writes to host-side watchpoint/breakpoint objects.
- **Risks:** Non-contiguous DBREAK masks are auto-truncated with guest-error log; behavior may surprise firmware expecting strict hardware faults.
- **Study notes:** Check interaction with `xtensa_breakpoint_handler` in `helper.c`.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/exc_helper.c`
- **Purpose:** Exception/interrupt helper routines used by translated code and interrupt handling.
- **Important symbols/config:** `HELPER(exception*)`, `HELPER(debug_exception)`, `HELPER(waiti)`, `xtensa_cpu_do_interrupt`, `xtensa_cpu_exec_interrupt`.
- **Dependencies:** CPU loop exit APIs, BQL locking, interrupt masks/levels from `XtensaConfig`, plugin callbacks.
- **Integration role:** Centralizes PS/EPC/EXCCAUSE/EXCVADDR updates and vector selection semantics.
- **Risks:** Level-1 interrupt path differs from high-priority vectors; subtle EXCM/DEPC behavior can be regression-prone.
- **Study notes:** `relocated_vector()` is key when `XTENSA_OPTION_RELOCATABLE_VECTOR` is enabled.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/fpu_helper.c`
- **Purpose:** Implements Xtensa floating-point helper operations and FCR/FSR state handling.
- **Important symbols/config:** `xtensa_use_first_nan`, `wur_fpu*_fcr/fsr`, arithmetic/conversion/comparison helpers.
- **Dependencies:** `fpu/softfloat.h`, `env->fp_status`, per-core `config->use_first_nan`.
- **Integration role:** Supplies runtime semantics for FPU opcodes emitted by translator tables.
- **Risks:** NaN-propagation rule changes per op/core; wrong rule selection alters architectural corner-case behavior.
- **Study notes:** Distinguish FPU2000 control register mask behavior from generic FPU path.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/gdbstub.c`
- **Purpose:** Xtensa-specific GDB register read/write mapping.
- **Important symbols/config:** register type enum, `xtensa_count_regs`, `xtensa_cpu_gdb_read_register`, `xtensa_cpu_gdb_write_register`.
- **Dependencies:** `XtensaGdbRegmap` generated per core, windowed register sync helpers, gdbstub helper APIs.
- **Integration role:** Bridges guest architectural register model to remote debugging protocol.
- **Risks:** 64-bit Tie register writes use `ldl_p` input path then `make_float64(tmp)`; size handling must align with caller behavior.
- **Study notes:** User-only mode exposes only `num_core_regs`; system mode exposes full reg map.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/helper.c`
- **Purpose:** Core helper infrastructure: core registration, opcode translator lookup, breakpoint dispatch, TLB fault plumbing, runstall.
- **Important symbols/config:** `xtensa_register_core`, `xtensa_finalize_config`, `xtensa_find_opcode_ops`, `xtensa_breakpoint_handler`, `xtensa_cpu_tlb_fill`.
- **Dependencies:** GLib hash tables, xtensa ISA library, TLB and exception helpers.
- **Integration role:** Converts static/generated core descriptions into realized CPU types and runtime decode tables.
- **Risks:** Missing opcode translator entries leave `opcode_ops[i]` null (only DEBUG diagnostic); can surface as runtime unimplemented behavior.
- **Study notes:** Translator hash caching is per-table pointer; useful for understanding startup/runtime cost.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/helper.h`
- **Purpose:** Declares TCG helper signatures used by translator-generated code.
- **Important symbols/config:** `DEF_HELPER_*` declarations for exception, window, MMU, debug, FPU, ER access routines.
- **Dependencies:** TCG helper macro system; `CONFIG_USER_ONLY` conditionals.
- **Integration role:** Contract between generated TCG calls and C helper implementations.
- **Risks:** Prototype mismatch between this header and implementation causes hard-to-debug runtime issues.
- **Study notes:** Use as index to locate semantic implementations across `*_helper.c` files.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/import_core.sh`
- **Purpose:** Imports Xtensa overlay archive and generates QEMU core files/manifests.
- **Important symbols/config:** Inputs `OVERLAY`, `NAME`, optional `FREQ`; emits `core-$NAME/*` and `core-$NAME.c`; appends to `cores.list`.
- **Dependencies:** `tar`, `sed`, `grep`, overlay archive layout (`xtensa/config`, `gdb/xtensa-config.c`, `binutils/xtensa-modules.c`).
- **Integration role:** Tooling path for adding new core models without manual boilerplate.
- **Risks:** Sed-based fixups are brittle to upstream overlay format changes.
- **Study notes:** Script encodes known cleanup patches (static qualifiers, include fixups, decode return fix).

## FILE: `sources/virtualization-containers/qemu/target/xtensa/meson.build`
- **Purpose:** Build wiring for Xtensa target source sets.
- **Important symbols/config:** `xtensa_cores = fs.read('cores.list')`; base set + `xtensa_system_ss`; maps to `target_arch` and `target_system_arch`.
- **Dependencies:** Meson source-set API and `cores.list`.
- **Integration role:** Separates common target code from system-only files (`dbg_helper.c`, `mmu_helper.c`, `monitor.c`, `xtensa-semi.c`).
- **Risks:** Manifest parsing depends on clean newline-separated file list.
- **Study notes:** User-only builds omit `xtensa_system_ss`, matching `#ifndef CONFIG_USER_ONLY` code.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/mmu_helper.c`
- **Purpose:** Implements address translation/protection for MMU, region, and MPU modes plus debug dump/probe helpers.
- **Important symbols/config:** `xtensa_get_physical_addr`, `reset_mmu`, `xtensa_tlb_lookup`, `HELPER(wtlb/rtlb*/ptlb/itlb)`, MPU attribute decoding functions.
- **Dependencies:** TLB APIs, probe/memory APIs, CPU option bits, cache/page protection constants.
- **Integration role:** Core memory-access policy engine used by fetch/load/store and debug translation paths.
- **Risks:** Highly branchy architecture-mode logic (MMU vs MPU vs region vs cacheattr); subtle regressions likely in privilege/cacheattr/way-size handling.
- **Study notes:** Start with `xtensa_get_physical_addr` dispatch, then drill into MMU autorefill and MPU attribute translation tables.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/monitor.c`
- **Purpose:** HMP monitor command backend for TLB/MMU info.
- **Important symbols/config:** `hmp_info_tlb`.
- **Dependencies:** monitor APIs and `dump_mmu`.
- **Integration role:** Exposes internal mapping state for live debugging.
- **Risks:** Only prints for current monitor CPU; output quality depends on MMU mode support.
- **Study notes:** Minimal wrapper; real logic lives in `mmu_helper.c::dump_mmu`.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/op_helper.c`
- **Purpose:** Runtime helpers for timers/counters, atomic/exclusive checks, MEMCTL writes, and ER space accesses.
- **Important symbols/config:** `HELPER(update_ccount/wsr_ccount/update_ccompare)`, `HELPER(check_atomctl/check_exclusive/wsr_memctl)`, `HELPER(rer/wer)`.
- **Dependencies:** virtual clock/timer APIs, MMU translation helper, atomic ops, system memory APIs.
- **Integration role:** Enforces architectural side effects not practical in inline TCG translation.
- **Risks:** Counter/timer scheduling uses wraparound math; small mistakes affect interrupt timing fidelity.
- **Study notes:** `check_atomctl` and `check_exclusive` couple cache mode and exception policy tightly.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/overlay_tool.h`
- **Purpose:** Macro layer translating Xtensa overlay (`XCHAL_*`) definitions into `XtensaConfig` initializers and compatibility defaults.
- **Important symbols/config:** `XTENSA_OPTIONS`, `DEFAULT_SECTIONS`, `REGISTER_CORE`, TLB/MPU/interrupt/vector/memory section macros, numerous fallback `#ifndef` definitions.
- **Dependencies:** Overlay-generated headers (`core-isa.h`, `core-matmap.h`), `cpu.h` constants/types.
- **Integration role:** Central generator shim that lets imported overlay data instantiate complete core configs with minimal manual code.
- **Risks:** Extremely macro-dense; precedence/definition-order mistakes can silently alter architecture model. `REGISTER_CORE` is endian-gated and may no-op on mismatch.
- **Study notes:** This is the key file for understanding how generated per-core data becomes full `XtensaConfig` content.

