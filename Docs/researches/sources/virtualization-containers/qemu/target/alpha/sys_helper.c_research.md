# Research: sources/virtualization-containers/qemu/target/alpha/sys_helper.c

Source group: `group-036678-9cb4e79a77fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/alpha/Kconfig`
- **Purpose:** Declares `config ALPHA` target switch for QEMU build configuration.
- **Important symbols/config:** `ALPHA` boolean only; no defaults/deps defined here.
- **Dependencies:** Consumed by top-level QEMU Kconfig/meson selection logic.
- **Integration role:** Feature gate enabling Alpha target subtree compilation.
- **Risks / study notes:** Minimal file; real enablement constraints are likely elsewhere.

## `sources/virtualization-containers/qemu/target/alpha/clk_helper.c`
- **Purpose:** Implements Alpha RPCC/PCC clock helper (`helper_load_pcc`).
- **Important symbols/config:** `CONFIG_USER_ONLY` split; `env->pcc_ofs`; `QEMU_CLOCK_VIRTUAL`; `cpu_get_host_ticks`.
- **Dependencies:** QEMU timer API, helper ABI, `CPUAlphaState`.
- **Integration role:** Backend for translated `RPCC` behavior in `translate.c`.
- **Risks / study notes:** System mode fakes 250MHz by `ns >> 2`; user mode uses host ticks and ignores `pcc_ofs`, so cross-mode timing semantics differ.

## `sources/virtualization-containers/qemu/target/alpha/cpu-param.h`
- **Purpose:** Defines Alpha target page/VA-space parameters.
- **Important symbols/config:** `TARGET_PAGE_BITS_VARY` (user mode), fixed `TARGET_PAGE_BITS 13` (system), `TARGET_VIRT_ADDR_SPACE_BITS`.
- **Dependencies:** Compile-time `CONFIG_USER_ONLY`.
- **Integration role:** Affects MMU, TLB, address checks across target code.
- **Risks / study notes:** User-mode allows non-hardware page sizes for compatibility; guest assumptions about fixed page size can break.

## `sources/virtualization-containers/qemu/target/alpha/cpu-qom.h`
- **Purpose:** QOM type declarations for Alpha CPUs.
- **Important symbols/config:** `TYPE_ALPHA_CPU`, `OBJECT_DECLARE_CPU_TYPE`, `ALPHA_CPU_TYPE_NAME(model)`.
- **Dependencies:** QOM core (`hw/core/cpu.h`).
- **Integration role:** Shared type identity used by CPU model registration and lookup in `cpu.c`.
- **Risks / study notes:** Naming macro convention is central to alias/model resolution.

## `sources/virtualization-containers/qemu/target/alpha/cpu.c`
- **Purpose:** Alpha CPU class/model setup and TCG/sysemu operation wiring.
- **Important symbols/config:** `alpha_tcg_ops`, `alpha_sysemu_ops`, model aliases (`21064`, `21264a`, etc.), per-model init (`ev4/ev5/ev6/...`), `alpha_cpu_realizefn`.
- **Dependencies:** QOM, TCG CPU ops, translation-block API, softfloat config helpers, reset/vCPU init paths.
- **Integration role:** Central lifecycle + model feature initialization (`implver`, `amask`, flags, FP defaults), and dispatch hooks used by execution, debug, migration, translation.
- **Risks / study notes:** File explicitly marks FP behavior TODO mismatches vs Alpha spec (NaN propagation, FTZ timing); these are correctness hotspots for FP-sensitive guests.

## `sources/virtualization-containers/qemu/target/alpha/cpu.h`
- **Purpose:** Core Alpha architecture state/types/constants/API declarations.
- **Important symbols/config:** `CPUAlphaState`, feature/exception enums, FPCR/SWCR bit definitions, MMU indices, `ENV_FLAG_*`, register IDs, helper prototypes.
- **Dependencies:** QEMU CPU base types, interrupt interfaces, float status.
- **Integration role:** Contract header used by all Alpha target source files.
- **Risks / study notes:** Many semantics encoded in bitfields/flags; mistakes in `flags` byte-level handling or FPCR/SWCR mapping can cause subtle mode/exception bugs.

## `sources/virtualization-containers/qemu/target/alpha/fpu_helper.c`
- **Purpose:** IEEE FP helpers: arithmetic, conversion, comparisons, exception mapping/raising.
- **Important symbols/config:** `soft_to_fpcr_exc`, `helper_fp_exc_raise(_s)`, `helper_ieee_input*`, `do_cvttq`, S/T format conversion helpers.
- **Dependencies:** Softfloat (`float32/64_*` ops, exception flags), Alpha exception path (`arith_excp`), CPU FP state.
- **Integration role:** Called from translated FP instructions (`translate.c`) via helper ABI.
- **Risks / study notes:** Exception behavior differs by user/system mode; conversion edge cases (`invalid_cvti`, overflow mapping to `FPCR_IOV|FPCR_INE`) are critical for ABI correctness.

## `sources/virtualization-containers/qemu/target/alpha/gdbstub.c`
- **Purpose:** GDB register read/write mapping for Alpha target.
- **Important symbols/config:** Register index map `0..66`, special handling for zero register, FP regs, FPCR, PC, `unique`.
- **Dependencies:** gdbstub helper functions (`gdb_get_reg64`, `ldq_le_p`), CPU accessor helpers.
- **Integration role:** Enables debugger visibility/control of architectural state.
- **Risks / study notes:** Register numbering must match GDB XML/expectations (`alpha-core.xml`); mismatches break debugging tools.

## `sources/virtualization-containers/qemu/target/alpha/helper.c`
- **Purpose:** Mixed core helpers: FPCR load/store semantics, GR access, MMU translation (system), interrupt/exception dispatch, state dump.
- **Important symbols/config:** `cpu_alpha_store_fpcr`, `alpha_cpu_tlb_fill`, `get_physical_address`, `alpha_cpu_do_interrupt`, `alpha_cpu_exec_interrupt`, `dynamic_excp`, `arith_excp`.
- **Dependencies:** TLB/memory APIs, logging, plugin callbacks, page protection constants, user/system split.
- **Integration role:** Runtime exception/MMU backbone between translated code and emulation core.
- **Risks / study notes:** Complex OSF/1 PAL/MMU behavior emulation; KSEG rules, permission bits, and interrupt priority logic are high-regression areas.

## `sources/virtualization-containers/qemu/target/alpha/helper.h`
- **Purpose:** Declares TCG helper prototypes/flags used by translated Alpha instructions.
- **Important symbols/config:** `DEF_HELPER*` entries for arithmetic, FP, MMU/system, conversion, exceptions.
- **Dependencies:** TCG helper generation infra.
- **Integration role:** Interface glue between `translate.c` codegen and C helper implementations.
- **Risks / study notes:** Signature/flag drift versus implementations causes hard-to-diagnose runtime issues; keep synchronized with helper C files.

## `sources/virtualization-containers/qemu/target/alpha/int_helper.c`
- **Purpose:** Integer/multimedia helper implementations (zap/pack/unpack/min/max/perr/overflow checks).
- **Important symbols/config:** `helper_zap(not)`, `helper_cmpbe0/cmpbge`, vector-like byte/word ops, `helper_check_overflow`.
- **Dependencies:** Host utils + Alpha arithmetic exception path.
- **Integration role:** Supports instructions that are awkward/non-trivial in direct TCG sequences.
- **Risks / study notes:** Bit-manipulation logic is dense; good candidates for property tests against ISA reference behavior.

## `sources/virtualization-containers/qemu/target/alpha/machine.c`
- **Purpose:** Migration (VMState) serialization for Alpha CPU state.
- **Important symbols/config:** `vmstate_alpha_cpu`, `vmstate_env`, custom `vmstate_fpcr` getter/setter.
- **Dependencies:** QEMU migration/vmstate APIs, FPCR conversion helpers.
- **Integration role:** Live migration and snapshot persistence of Alpha architectural state.
- **Risks / study notes:** FPCR uses custom marshaling (architectural view vs internal expanded state); versioning mismatch would break migration compatibility.

## `sources/virtualization-containers/qemu/target/alpha/mem_helper.c`
- **Purpose:** Unaligned access and transaction-failure helper paths.
- **Important symbols/config:** `do_unaligned_access`, `alpha_cpu_record_sigbus` (user), `alpha_cpu_do_unaligned_access` + `alpha_cpu_do_transaction_failed` (system).
- **Dependencies:** CPU restore-state path, instruction fetch for trap metadata, MMU access enums.
- **Integration role:** Supplies trap arguments/exceptions for memory faults and machine checks.
- **Risks / study notes:** Correct trap metadata extraction (opcode/regno) is important for guest handler behavior.

## `sources/virtualization-containers/qemu/target/alpha/meson.build`
- **Purpose:** Build graph for Alpha target sources by mode.
- **Important symbols/config:** `alpha_ss`, `alpha_user_ss`, `alpha_common_system_ss`, target mappings.
- **Dependencies:** Meson source sets, top-level target aggregation.
- **Integration role:** Selects which files build for user-only vs system emulation.
- **Risks / study notes:** Misclassification (user/system/common) causes link errors or mode-specific regressions.

## `sources/virtualization-containers/qemu/target/alpha/sys_helper.c`
- **Purpose:** System/PAL instruction helpers (TLB ops, halt/reset/shutdown, timers, CPU ID).
- **Important symbols/config:** `helper_tbia/tbis/halt/get_vmtime/get_walltime/set_alarm/whami`.
- **Dependencies:** TLB APIs, runstate/system control APIs, timer subsystem.
- **Integration role:** Backing helpers for privileged instructions decoded in translator.
- **Risks / study notes:** Guest-triggered shutdown/reset semantics are powerful; timer alarm behavior relies on external alarm timer wiring in CPU object.

## `sources/virtualization-containers/qemu/target/alpha/translate.c`
- **Purpose:** Alpha instruction decoder + TCG generator.
- **Important symbols/config:** `DisasContext`, register mappings, `translate_one`, PAL call handling, helper dispatch, TB control (`DISAS_*`), mode gates (`REQUIRE_*` macros).
- **Dependencies:** TCG ops, translator framework, helper ABI (`helper.h`), CPU state flags, memory ops.
- **Integration role:** Main execution frontend converting Alpha instructions into executable TCG IR.
- **Risks / study notes:** Largest correctness surface (decode, privilege checks, FP qualifiers, PAL behavior, atomic paths). Also contains many special-case optimizations that can hide semantic bugs.

## `sources/virtualization-containers/qemu/target/alpha/vax_helper.c`
- **Purpose:** VAX-format FP conversion/arithmetic helpers used by Alpha VAX FP instructions.
- **Important symbols/config:** F/G format encode/decode, dirty-zero handling, `helper_addf/addg/...`, `helper_cvt*`.
- **Dependencies:** Softfloat, Alpha exception helpers (`dynamic_excp`).
- **Integration role:** Implements legacy VAX FP instruction subset used through `translate.c`.
- **Risks / study notes:** File explicitly states IEEE-based emulation is architecturally wrong for true VAX arithmetic; fidelity limitations are known and documented.

