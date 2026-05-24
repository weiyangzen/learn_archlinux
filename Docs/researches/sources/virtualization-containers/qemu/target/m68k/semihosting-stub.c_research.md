# Research: sources/virtualization-containers/qemu/target/m68k/semihosting-stub.c

Source group: `group-036730-63cbdd294c2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/m68k/Kconfig`
- **Purpose:** Enables the m68k target in QEMU config.
- **Important symbols/configuration:** `config M68K`; `imply SEMIHOSTING if TCG`.
- **Dependencies:** Kconfig core; TCG build mode.
- **Integration role:** Ensures semihosting support is pulled in for TCG-based m68k builds.
- **Risks:** `imply` is soft; semihosting may still be disabled by other config constraints.
- **Study notes:** Track how this ties to `meson.build` semihosting file selection.

### FILE: `sources/virtualization-containers/qemu/target/m68k/cpu-param.h`
- **Purpose:** Defines target memory/address-space parameters.
- **Important symbols/configuration:** `TARGET_PAGE_BITS 12` (4 KiB), `TARGET_VIRT_ADDR_SPACE_BITS 32`.
- **Dependencies:** QEMU target-page infrastructure.
- **Integration role:** Sets default target page geometry used by TLB/page helpers.
- **Risks:** Comment notes ColdFire can use 8 KiB pages; fixed 4 KiB here means MMU code must handle 8 KiB dynamically where needed.
- **Study notes:** Compare with 68040 `tcr` page-size handling in MMU helpers.

### FILE: `sources/virtualization-containers/qemu/target/m68k/cpu-qom.h`
- **Purpose:** Declares QOM CPU type identity/macros for m68k CPUs.
- **Important symbols/configuration:** `TYPE_M68K_CPU`, `OBJECT_DECLARE_CPU_TYPE(...)`, `M68K_CPU_TYPE_NAME(model)`.
- **Dependencies:** `hw/core/cpu.h` and QOM type system.
- **Integration role:** Shared type glue used by class registration in `cpu.c`.
- **Risks:** Type-name macro composition must stay consistent with `TypeInfo` registrations.
- **Study notes:** Useful entry point for understanding model naming (`m68040-m68k-cpu`, etc).

### FILE: `sources/virtualization-containers/qemu/target/m68k/cpu.c`
- **Purpose:** Core CPU class implementation: model feature composition, reset/realize, TCG ops, migration state, and type registration.
- **Important symbols/configuration:** `m68k_cpu_reset_hold`, `m68k_tcg_ops`, `vmstate_m68k_cpu` (+ subsections), per-model init (`m68020_cpu_initfn`, `cfv4e_cpu_initfn`, etc), `DEFINE_TYPES(m68k_cpus_type_infos)`.
- **Dependencies:** TCG CPU ops, softfloat config, VMState/migration, GDB init, monitor defs, sysemu hooks.
- **Integration role:** Central hub connecting execution engine, debugger, migration, and model-specific ISA feature bits.
- **Risks:** No MTTCG support (`mttcg_supported = false`); reset has TODO for PC-from-vector; model feature composition is hand-built and error-prone; migration subsection gating must match feature logic exactly.
- **Study notes:** Read alongside `cpu.h` feature enum and `translate.c` to map feature bits to decoded instructions.

### FILE: `sources/virtualization-containers/qemu/target/m68k/cpu.h`
- **Purpose:** Primary target header: CPU state layout, exception IDs, SR/MMU/FPU/MAC constants, feature flags, and helper prototypes.
- **Important symbols/configuration:** `CPUM68KState`, `enum m68k_features`, exception constants (`EXCP_*`), TB flags (`TB_FLAGS_*`), MMU register/descriptor macros.
- **Dependencies:** QEMU CPU/common interrupt headers, float types, QOM CPU type declarations.
- **Integration role:** Contract shared by translator, helpers, gdbstub, interrupt/MMU/FPU code.
- **Risks:** Large macro surface; correctness depends on consistent use across files. Some macros rely on caller variable naming conventions (`address`, `next`) and are brittle.
- **Study notes:** Treat as canonical reference for architecture semantics and state persistence boundary (`end_reset_fields`).

### FILE: `sources/virtualization-containers/qemu/target/m68k/fpu_helper.c`
- **Purpose:** Implements m68k/ColdFire floating-point helper operations and FP status/control handling.
- **Important symbols/configuration:** `fpu_rom[]` constants, `cpu_m68k_set_fpcr`, `cpu_m68k_get_fpsr`, precision/rounding restore helpers, many `HELPER(...)` arithmetic/transcendental ops, FMOVEM memory formats.
- **Dependencies:** Softfloat API, helper-proto macros, TCG load/store helpers.
- **Integration role:** Execution backend for translated FPU instructions and FPSR/FPCR architectural behavior.
- **Risks:** Precision/rounding-mode transitions are subtle; host/target exception-bit mapping must remain exact; aliasing-style bit reinterpretation is delicate.
- **Study notes:** Cross-check with reset-time float behavior setup in `cpu.c` and register exposure in `helper.c`/gdb XML features.

### FILE: `sources/virtualization-containers/qemu/target/m68k/gdbstub.c`
- **Purpose:** Base GDB register read/write handlers for integer core state.
- **Important symbols/configuration:** `m68k_cpu_gdb_read_register`, `m68k_cpu_gdb_write_register` handling D0-D7, A0-A7, SR/CCR, PC.
- **Dependencies:** `gdbstub/helpers.h`, CCR/SR helpers in target code.
- **Integration role:** Core register protocol endpoint; FPU registers are delegated elsewhere via XML coprocessor registration.
- **Risks:** Register numbering contract must stay aligned with gdb XML/features.
- **Study notes:** Pair with `m68k_cpu_init_gdb` in `helper.c` for full debug register model.

### FILE: `sources/virtualization-containers/qemu/target/m68k/helper.c`
- **Purpose:** Mixed helper layer for control-register ops, MMU translation/TLB fill/debug dump, interrupt signaling, stack switching, CCR/MAC logic, and GDB FPU coprocessor hookup.
- **Important symbols/configuration:** `m68k_cpu_init_gdb`, `m68k_movec_to/from`, `get_physical_address`, `m68k_cpu_tlb_fill`, `m68k_set_irq_level`, `cpu_m68k_set_sr`, `cpu_m68k_get_ccr`, MAC helpers.
- **Dependencies:** CPU TLB/memory APIs, gdbstub registration, softfloat, monitor print/log APIs.
- **Integration role:** Connects architectural state and privileged operations to QEMU memory/interrupt subsystems.
- **Risks:** Multiple TODO/unimplemented control registers use `cpu_abort`; MMU table access failures currently downgraded to generic translation failure; behavior complexity high for 68040 descriptors/TTRs.
- **Study notes:** Best file for understanding 68040 MMU emulation data path and supervisor/user behavior.

### FILE: `sources/virtualization-containers/qemu/target/m68k/helper.h`
- **Purpose:** Declares TCG helper interfaces and signatures used by generated/translated code.
- **Important symbols/configuration:** `DEF_HELPER_*` entries for arithmetic, FPU, CAS2, bitfield, CHK/CHK2, MMU ops, exception helpers; helper call flags (`TCG_CALL_NO_*`).
- **Dependencies:** QEMU TCG helper declaration macros and target types.
- **Integration role:** ABI boundary between translator-emitted helper calls and C helper implementations.
- **Risks:** Flag mismatches (side-effect annotations) can cause optimizer or correctness issues.
- **Study notes:** Use as an index to map translated instruction classes to helper implementation files.

### FILE: `sources/virtualization-containers/qemu/target/m68k/m68k-semi.c`
- **Purpose:** Implements m68k/ColdFire semihosting syscall dispatch and argument/result marshalling.
- **Important symbols/configuration:** `HOSTED_*` syscall numbers, `do_m68k_semihosting`, callbacks `m68k_semi_u32_cb`/`m68k_semi_u64_cb`, `GET_ARG` macros.
- **Dependencies:** semihosting syscall framework, gdb syscall errno mapping, guest memory access helpers, machine RAM metadata.
- **Integration role:** Provides host-service bridge for guest binaries in semihosting mode.
- **Risks:** `HOSTED_INIT_SIM` has explicit FIXME for non-zero RAM base; ABI cannot report some guest memory-write failures except logging.
- **Study notes:** Check where `EXCP_SEMIHOSTING` is raised (interrupt path in `op_helper.c`).

### FILE: `sources/virtualization-containers/qemu/target/m68k/meson.build`
- **Purpose:** Build graph for m68k target sources in user/system/common-system variants.
- **Important symbols/configuration:** `m68k_ss`, `m68k_user_ss`, `m68k_system_ss`, conditional semihosting source selection (`m68k-semi.c` vs `semihosting-stub.c`).
- **Dependencies:** Meson source-set framework and `CONFIG_SEMIHOSTING`.
- **Integration role:** Controls which components exist in each build flavor.
- **Risks:** Misclassification between user/system sets can cause missing symbols or duplicate linkage.
- **Study notes:** Confirms gdbstub is included in both user and system via separate source sets.

### FILE: `sources/virtualization-containers/qemu/target/m68k/monitor.c`
- **Purpose:** Implements HMP `info tlb` handler for m68k.
- **Important symbols/configuration:** `hmp_info_tlb`, `dump_mmu`.
- **Dependencies:** monitor APIs and MMU dump helper.
- **Integration role:** Operator/debug visibility for MMU/TLB state.
- **Risks:** Limited output when no CPU is active; relies on `dump_mmu` correctness.
- **Study notes:** Thin wrapper; real logic is in `helper.c`.

### FILE: `sources/virtualization-containers/qemu/target/m68k/op_helper.c`
- **Purpose:** Execution-time helpers for exceptions/interrupt frames, RTE, division variants, CAS2 (serial/atomic), bitfield memory ops, and CHK-family semantics.
- **Important symbols/configuration:** `m68k_interrupt_all`/`cf_interrupt_all`, `raise_exception_format2`, `div*` helpers, `do_cas2l`, `bf_*` helpers, `chk/chk2/cmp2`.
- **Dependencies:** memory load/store helpers, semihosting trigger path, plugin callbacks, MMU index helpers.
- **Integration role:** Implements instruction behaviors too complex or stateful for direct TCG IR emission.
- **Risks:** Exception-frame construction is architecture-variant and fragile; CAS2 parallel path assumes specific alignment/layout or forces serialization; many behaviors encode empirically observed 68040 quirks.
- **Study notes:** Key file for precise trap/stack-frame compatibility and plugin exception/interrupt event hooks.

### FILE: `sources/virtualization-containers/qemu/target/m68k/qregs.h.inc`
- **Purpose:** Declares named 32-bit register exposures via `DEFO32` macros.
- **Important symbols/configuration:** `PC`, `SR`, `CC_*`, `MACSR`, `MAC_MASK`.
- **Dependencies:** Consumer of `DEFO32` macro expansion context.
- **Integration role:** Feeds register metadata/introspection tooling within QEMU’s target register framework.
- **Risks:** Minimal set; omission/mismatch can reduce observability for tooling.
- **Study notes:** Useful quick map of core scalar state that external register views care about.

### FILE: `sources/virtualization-containers/qemu/target/m68k/semihosting-stub.c`
- **Purpose:** Non-semihosting fallback stub.
- **Important symbols/configuration:** `do_m68k_semihosting` -> `g_assert_not_reached()`.
- **Dependencies:** selected by Meson when `CONFIG_SEMIHOSTING` is false.
- **Integration role:** Satisfies symbol linkage while making accidental semihosting execution fail fast.
- **Risks:** Any unexpected semihosting trap becomes fatal assertion.
- **Study notes:** Confirms semihosting path is compile-time gated, not runtime-soft-disabled.

