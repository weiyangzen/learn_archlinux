# Research: sources/virtualization-containers/qemu/target/arm/debug_helper.c

Source group: `group-036680-f75a0a643f30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/arm/cpu.c`
- **Purpose:** Core ARM CPU implementation for QEMU object lifecycle, reset semantics, feature finalization, interrupt wiring, state dump/disassembly metadata, and accelerator-specific behavior.
- **Important symbols/configuration:** `arm_cpu_reset_hold()`, `arm_cpu_realizefn()`, `arm_cpu_post_init()`, `arm_cpu_propagate_feature_implications()`, `arm_emulate_firmware_reset()`, `arm_cpu_set_irq()`, `arm_cpu_dump_state()`, `arm_register_*_hook()`, cpreg migration tolerance helpers, QOM properties (`has_el2`, `has_el3`, `vfp`, `neon`, `cntfrq`, `cfgend`, etc.).
- **Dependencies:** Tight coupling to `cpu.h` state layout, cpreg tables (`cpregs.h`), translators/TCG ops, KVM/HVF/WHPX backends, timers, GIC/NVIC, QOM/qdev property system, and machine address-space setup.
- **Integration role:** Acts as the central glue between CPU model definitions and runtime execution; installs class ops (`set_pc/get_pc`, gdb, disassembler, sysemu/tcg hooks), allocates/registers timers, initializes address spaces, and reconciles guest-visible ID registers with selected properties/accelerator.
- **Risks:** Very high feature-combination complexity; many mutually constrained toggles (AArch64/EL2/EL3/GCIE/MTE/VFP/Neon/MPU), accelerator-specific unsupported mixes rejected at realize time, migration tolerance edge cases, and reset-path correctness relies on many conditional branches.
- **Study notes:** Follow flow in order: `instance_init -> post_init -> realize -> qemu_init_vcpu -> cpu_reset`; correlate each property change with ID register mutation; verify `end_reset_fields` boundary assumptions when reasoning about reset persistence.

## FILE: `sources/virtualization-containers/qemu/target/arm/cpu.h`
- **Purpose:** Master ARM target header defining architectural state (`CPUARMState`), CPU object (`ARMCPU`), feature bits, register/bitfield constants, helper APIs, TB flag encodings, and public hooks used across ARM target files.
- **Important symbols/configuration:** `CPUARMState` (A32/A64 core state, cp15/sysregs, v7M, VFP/SVE/SME, exception metadata), `ARMCPU` fields (properties, timers, cpreg arrays, ISA IDs), feature enum `arm_features`, ID register macros (`GET_IDREG`, `FIELD_DP*_IDREG`), CPSR/PSTATE helpers, TB flag definitions, security/EL helpers.
- **Dependencies:** Includes QEMU core CPU interfaces, gdbstub interfaces, MMU/security/timer headers, and GIC types; many inline helpers are consumed by translators, helpers, debug, migration, and accelerator code.
- **Integration role:** Contract surface for nearly all ARM target modules; layout and macros define how reset, migration, translation flags, debug access, and property finalization manipulate state.
- **Risks:** Structural changes are high-impact because migration/state serialization and many `offsetof`/raw cpreg accesses depend on layout; overlapping architecture bit definitions can cause subtle misuse if EL/profile/ISA guards are wrong.
- **Study notes:** Keep a mental split of “reset-cleared” vs “persistent” fields at `end_reset_fields`; track feature bits in `env->features` plus ID registers together, since logic uses both.

## FILE: `sources/virtualization-containers/qemu/target/arm/cpu32-stubs.c`
- **Purpose:** Stub implementations for AArch64-only functions in 32-bit-only build paths.
- **Important symbols/configuration:** `aarch64_cpu_*` finalize/gdb registration/read-write functions all call `g_assert_not_reached()`.
- **Dependencies:** Linked when AArch64 implementation units are absent; satisfies symbol requirements from shared ARM code.
- **Integration role:** Enforces compile/link completeness while making accidental runtime use fail fast.
- **Risks:** Any unexpected control flow into these stubs indicates a config or dispatch bug and will hard-abort.
- **Study notes:** Useful as a guardrail map of functions expected to be provided by `cpu64` paths.

## FILE: `sources/virtualization-containers/qemu/target/arm/cpu64.c`
- **Purpose:** AArch64-specific CPU modeling: ID register/sysreg index mapping, SVE/SME/PAUTH/LPA2 property finalization, and concrete CPU type init (`cortex-a53`, `cortex-a57`, `max`, `host`).
- **Important symbols/configuration:** `id_register_sysreg[]`, `get_sysreg_idx()`, `aarch64_cpu_sve_finalize()`, `aarch64_cpu_sme_finalize()`, `aarch64_cpu_pauth_finalize()`, `aarch64_add_*_properties()`, `aarch64_*_initfn()`, host accel probing and KVM migration tolerance registration.
- **Dependencies:** Uses `cpu.h` ID register macros, accelerator backends (`kvm_arm`, `hvf_arm`, `whpx_arm`), qdev property framework, and `cpu-features` helpers.
- **Integration role:** Supplies AArch64-specific policy and model defaults consumed by generic `cpu.c` realize/reset paths; especially important for validating user-provided vector-length/property combinations before runtime.
- **Risks:** Property interaction matrix is strict and error-prone (vector-length maps, mandatory implied lengths, pauth algorithm exclusivity, host capability limits); wrong ID field edits can expose unsupported guest features.
- **Study notes:** For troubleshooting `-cpu` errors, start from finalize functions; they encode most validation logic and user-facing error hints.

## FILE: `sources/virtualization-containers/qemu/target/arm/debug_helper.c`
- **Purpose:** Defines architectural debug/system debug cpregs and trap behavior, plus watchpoint/breakpoint register write handlers.
- **Important symbols/configuration:** Access-control helpers (`access_tda`, `access_tdra`, `access_tdosa`, `access_tdcc`), register side-effect writers (`oslar_write`, `osdlr_write`, `dbgbcr_write`, `dbgwvr_write`), static cpreg descriptor tables, and `define_debug_regs()`.
- **Dependencies:** Relies on cpreg framework (`ARMCPRegInfo`, `define_arm_cp_regs`), EL/security helpers, ID-feature checks, and TCG watchpoint/breakpoint update APIs.
- **Integration role:** Bridges architectural debug register model into cpreg subsystem; ensures trap routing to EL2/EL3 follows MDCR/HCR state and keeps TCG debug resources in sync with cpreg writes.
- **Risks:** Trap-condition logic is subtle (EL, FEAT_FGT, TGE, secure/EL3 nuances); mis-modeled access semantics can break guest kernel debug init or cause wrong exception routing.
- **Study notes:** Read with ARM ARM trap rules in hand; table-driven cpreg definitions plus per-register `accessfn/writefn` are the key pattern.

## FILE: `sources/virtualization-containers/qemu/target/arm/el2-stubs.c`
- **Purpose:** User-mode stubs for EL2 virtual interrupt update helpers that should be unreachable.
- **Important symbols/configuration:** `arm_cpu_update_virq/vfiq/vinmi/vfnmi/vserr()` all `g_assert_not_reached()`.
- **Dependencies:** Included because some EL2 cpreg plumbing remains visible even in user-mode builds.
- **Integration role:** Placeholder boundary until EL2 register exposure is further cleaned for user-mode.
- **Risks:** Any hit means invalid path from user-mode emulation into EL2 interrupt machinery and terminates execution.
- **Study notes:** Signals an architectural layering debt acknowledged by file comment.

## FILE: `sources/virtualization-containers/qemu/target/arm/gdbstub.c`
- **Purpose:** ARM-side GDB register protocol integration for core regs, VFP/Neon/MVE, dynamic sysregs, and AArch64 delegation.
- **Important symbols/configuration:** `arm_cpu_gdb_read/write_register()`, VFP getters/setters, dynamic sysreg feature generation (`arm_gen_dynamic_sysreg_feature()`), M-profile system/secext feature generators, `arm_cpu_register_gdb_commands()`, `arm_cpu_register_gdb_regs_for_features()`.
- **Dependencies:** Depends on `cpu.h` state access, cpreg tables, gdbstub feature builders, TCG-only M-profile helpers, and AArch64-specific gdb helpers from other units.
- **Integration role:** Adapts runtime CPU feature set to GDB XML/features, including dynamic coprocessor register lists keyed from cpreg metadata.
- **Risks:** Dynamic cpreg exposure must stay consistent with actual access semantics; write support is incomplete for several dynamic register groups (`set` paths return 0/TODO), which can limit debugger mutability.
- **Study notes:** Good entry point for understanding how cpreg metadata becomes debugger-visible ABI; watch AArch32 vs AArch64 dispatch and M-profile conditional registration.

