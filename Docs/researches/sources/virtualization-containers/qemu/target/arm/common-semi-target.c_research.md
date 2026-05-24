# Research: sources/virtualization-containers/qemu/target/arm/common-semi-target.c

Source group: `group-036679-0712455c2360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/arm/Kconfig`
- Purpose: target-level build switches for ARM/AArch64 in QEMU.
- Important symbols/configuration: `ARM`, `AARCH64`; `AARCH64` selects `ARM`; `ARM` selects `ARM_COMPATIBLE_SEMIHOSTING`, `ARM_V7M` (TCG), `DEVICE_TREE`; `AARCH64` selects `PCI` when `KVM`.
- Dependencies: ties target config to TCG/KVM and device-tree/PCI subsystems.
- Integration role: ensures required helper code and platform features are compiled when ARM backends are enabled.
- Risks: comment indicates temporary coupling (`ARM_V7M` selected until helper split), so refactors can break hidden assumptions.
- Study notes: useful entry point for “why is module X built for ARM?” questions.

### `sources/virtualization-containers/qemu/target/arm/arch_dump.c`
- Purpose: emits ARM/AArch64 ELF core-dump notes (`NT_PRSTATUS`, FP/VFP, SVE) and dump metadata.
- Important symbols/configuration: packed Linux-compatible structs (`aarch64_user_regs`, `aarch64_elf_prstatus`, `arm_elf_prstatus`), size guards via `QEMU_BUILD_BUG_ON`, note-size macros, `arm_cpu_write_elf64_note()`, `arm_cpu_write_elf32_note()`, `cpu_get_dump_info()`, `cpu_get_note_size()`.
- Dependencies: `cpu_to_dump{16,32,64}` endian conversion, VFP/SVE register helpers, `DumpState`, `first_cpu`, guest phys block list.
- Integration role: feeds crash tooling by encoding guest CPU register state and architecture info into ELF notes.
- Risks: strict ABI layout means any struct drift or wrong endian/swizzle logic corrupts debuggability; `phys_base` is heuristic and may need manual crash-tool override.
- Study notes: SVE offset/size helpers (`sve_*_offset`, `sve_size_vq`) are key to understanding variable-length vector note layout.

### `sources/virtualization-containers/qemu/target/arm/arm-powerctl.c`
- Purpose: PSCI-style CPU power control helpers (CPU on/off/reset) for ARM SMP guests.
- Important symbols/configuration: `arm_get_cpu_by_id()`, `arm_set_cpu_on()`, `arm_set_cpu_on_and_reset()`, `arm_set_cpu_off()`, `arm_reset_cpu()`, async workers via `async_run_on_cpu`.
- Dependencies: CPU iteration/affinity (`arm_cpu_mp_affinity`), BQL (`assert(bql_locked())`), TCG hflags rebuild, PSCI power-state enums, firmware reset emulation.
- Integration role: backend used by PSCI/firmware paths to transition vCPU lifecycle safely in target CPU context.
- Risks: race-sensitive state machine (`PSCI_ON_PENDING`), strict alignment/mode checks; unsupported AArch64->AArch32 secondary boot path is explicitly rejected.
- Study notes: async worker pattern is central; logical checks happen under BQL, architectural state writes happen on target vCPU thread context.

### `sources/virtualization-containers/qemu/target/arm/arm-powerctl.h`
- Purpose: public interface/constants for ARM power control helper module.
- Important symbols/configuration: return code aliases to PSCI (`QEMU_ARM_POWERCTL_*`), APIs for get/on/off/reset/on-and-reset.
- Dependencies: `kvm-consts.h` for PSCI constants, `CPUState`/ARM types from included headers.
- Integration role: contract layer consumed by PSCI and board/firmware integration points.
- Risks: semantic coupling to PSCI return definitions; changing alias mapping affects guest-visible behavior.
- Study notes: comments document expected failure modes per API and are useful for validating callers.

### `sources/virtualization-containers/qemu/target/arm/arm-qmp-cmds.c`
- Purpose: ARM-specific QMP query handlers for GIC capabilities and CPU model introspection/expansion.
- Important symbols/configuration: `qmp_query_gic_capabilities()`, `qmp_query_cpu_model_expansion()`, `cpu_model_advertised_features[]`, `qmp_query_cpu_definitions()`.
- Dependencies: QOM object model, QAPI visitors/QDict, KVM probe path (`arm_gic_cap_kvm_probe`), machine `cpu_type`.
- Integration role: exposes management-plane discovery for orchestration tools (`query-*` commands).
- Risks: feature application order is manually curated and dependency-sensitive; KVM gating is conservative and may reject models that “might” work.
- Study notes: expansion flow is “construct object -> set subset of props -> finalize features -> read back props”.

### `sources/virtualization-containers/qemu/target/arm/common-semi-target.c`
- Purpose: ARM target-specific glue for common semihosting argument/return and mode behavior.
- Important symbols/configuration: `common_semi_arg`, `common_semi_set_ret`, `common_semi_stack_bottom`, `common_semi_has_synccache`, `is_64bit_semihosting`.
- Dependencies: CPU state accessors and `is_a64()` checks.
- Integration role: bridges generic semihosting code to AArch32/AArch64 register conventions.
- Risks: minimal logic; main risk is incorrect mode detection causing wrong register usage.
- Study notes: concise reference for ABI mapping (`xN` vs `rN`, stack pointer register differences).

### `sources/virtualization-containers/qemu/target/arm/cortex-regs.c`
- Purpose: defines Cortex-A72/A57/A53 implementation-defined system registers.
- Important symbols/configuration: `l2ctlr_read()` and `cortex_a72_a57_a53_cp_reginfo[]`; many regs exposed as `ARM_CP_CONST` or write-ignore.
- Dependencies: cpreg framework (`define_arm_cp_regs`), `ARMCPU.core_count`.
- Integration role: CPU-model-specific sysreg behavior for guest software compatibility.
- Risks: cluster/core-count encoding is lossy (saturates at 4 cores), acceptable but potentially misleading to software expecting exact topology.
- Study notes: good example of “mostly RAZ/WI/CONST” modeling for implementation-defined registers.

### `sources/virtualization-containers/qemu/target/arm/cpregs-gcs.c`
- Purpose: defines FEAT_GCS system registers and pseudo-instruction cpreg entries with access checks.
- Important symbols/configuration: access hooks (`access_gcs*`, `access_gcspushm/x/popcx`), write sanitizer (`gcspr_write`), `gcs_reginfo[]`, `define_gcs_cpregs()`.
- Dependencies: EL/security checks (`SCR_GCSEN`, `GCSCR_*`, `PSTATE_EXLOCK`), fine-grained trap metadata (`fgt`), cpreg special types (`ARM_CP_GCS*`).
- Integration role: plugs Guarded Control Stack state/instruction traps into generic cpreg decode path.
- Risks: security/EL gating is subtle; suspicious mapping in snippet (`GCSPR_EL3` uses `gcspr_el[2]` offset) warrants verification.
- Study notes: shows how new architectural instructions can be modeled as “special cpregs” rather than normal registers.

### `sources/virtualization-containers/qemu/target/arm/cpregs-omap-stub.c`
- Purpose: stub for builds where OMAP cpregs are unavailable.
- Important symbols/configuration: `define_omap_cp_regs()` hard-fails via `g_assert_not_reached()`.
- Dependencies: selected by build/link configuration.
- Integration role: defensive placeholder to catch invalid call paths early.
- Risks: any runtime path invoking this in non-OMAP build aborts immediately.
- Study notes: indicates OMAP support is optional and split by compilation unit selection.

### `sources/virtualization-containers/qemu/target/arm/cpregs-omap.c`
- Purpose: implements OMAP/TI-specific CP15 register behaviors.
- Important symbols/configuration: custom writes (`omap_ticonfig_write`, `omap_threadid_write`, `omap_wfi_write`, `omap_cachemaint_write`), `omap_cp_reginfo[]`.
- Dependencies: CP15 state fields (`c15_*`), interrupt halt signaling, cpreg override/NOP/no-raw modes.
- Integration role: model-specific legacy register semantics for OMAP guest compatibility.
- Risks: implementation-defined behavior and TODOs (peripheral remap) can leave partial emulation gaps.
- Study notes: `TICONFIG` alters reported CPUID, a key compatibility quirk.

### `sources/virtualization-containers/qemu/target/arm/cpregs-pmu.c`
- Purpose: full PMU register model, event accounting, overflow/IRQ handling, and cpreg definitions across v7/v8/PMUv3 revisions.
- Important symbols/configuration: `pm_events[]`, `pmu_init()`, `pmu_counter_enabled()`, `{pmccntr,pmevcntr}_op_start/finish`, timer callback, many `pm*_*` accessors/writers, `define_pm_cpregs()`.
- Dependencies: virtual clock/icount, GIC/PPI + IRQ line, EL trap controls (`MDCR_*`, `PMUSERENR`), cpreg framework, feature probes (`cpu_isar_feature`).
- Integration role: drives guest profiling registers and PMU interrupts with architecture-accurate trap/filter behavior.
- Risks: highly stateful; ordering bugs around op_start/op_finish or migration raw-write paths can skew counts/overflow timing.
- Study notes: key mental model is “guest-visible counter = underlying event count minus delta baseline”.

### `sources/virtualization-containers/qemu/target/arm/cpregs.h`
- Purpose: central cpreg framework API/types/macros used by all ARM system-register definitions.
- Important symbols/configuration: `ARM_CP_*` type flags, `CPState`, `CPSecureState`, `CPAccessRights`, `CPAccessResult`, `ARMCPRegInfo`, encoding helpers (`ENCODE_CP_REG`, `ENCODE_AA64_CP_REG`, KVM conversion), FGT bit enums/macros.
- Dependencies: KVM encoding constants, CPU state layout, registerfields macros.
- Integration role: foundation layer for registration, access control, migration raw access, trap behavior, and virtualization redirection metadata.
- Risks: broad shared contract; wrong flag/encoding can silently mis-model trapping, migration, or visibility across EL/security states.
- Study notes: understand `ARMCPRegInfo` fields first; most target/arm cpreg files are declarative tables over this schema.

### `sources/virtualization-containers/qemu/target/arm/cpu-features.h`
- Purpose: feature-decoding utility header for ARM ID registers and derived capability predicates.
- Important symbols/configuration: large `FIELD(...)` bit definitions, `isar_feature_*` inline predicates (aa32/aa64/any), `cpu_isar_feature(name,cpu)` macro, helpers like `make_ccsidr()`.
- Dependencies: `ARMISARegisters` layout (`cpu.h`, `cpu-sysregs.h`), registerfields extraction macros.
- Integration role: canonical feature gating used by translation, cpreg definition, migration, and QMP exposure paths.
- Risks: header-only inlines are pervasive; semantic changes affect many subsystems and are hard to audit.
- Study notes: naming convention (`aa32`, `aa64`, `any`) is essential to avoid wrong-state feature checks.

### `sources/virtualization-containers/qemu/target/arm/cpu-irq.c`
- Purpose: ARM interrupt delivery/masking logic, including virtual IRQ/FIQ/NMI paths and TCG interrupt execution.
- Important symbols/configuration: `arm_excp_unmasked()`, `arm_cpu_exec_interrupt()`, `arm_cpu_update_{virq,vfiq,vinmi,vfnmi,vserr}()`.
- Dependencies: DAIF/PSTATE/SCTLR/HCR/HCRX/SCR rules, exception routing helpers, TCG `do_interrupt` callback.
- Integration role: converts pending interrupt lines and virtualization control bits into actual exception injection.
- Risks: architecture corner cases (NMI superpriority, EL redirection, secure/NS behavior) are complex; regressions here are high-impact.
- Study notes: code separates “is pending line asserted?” from “is architecturally unmasked now?”, which helps debugging delivery issues.

### `sources/virtualization-containers/qemu/target/arm/cpu-param.h`
- Purpose: compile-time target memory/page-size parameters for ARM user/system emulation.
- Important symbols/configuration: `TARGET_VIRT_ADDR_SPACE_BITS` (`52` for AArch64 else `32`), `TARGET_PAGE_BITS_VARY`, `TARGET_PAGE_BITS`, `TARGET_PAGE_BITS_LEGACY`.
- Dependencies: `TARGET_AARCH64`, `CONFIG_USER_ONLY`, `CONFIG_LINUX`.
- Integration role: feeds generic target memory/MMU assumptions used across TCG and user-mode.
- Risks: misconfiguration breaks address-space or page-size assumptions globally.
- Study notes: highlights user-mode Linux AArch64 support for variable page sizes.

### `sources/virtualization-containers/qemu/target/arm/cpu-qom.h`
- Purpose: ARM CPU QOM type declarations and constants.
- Important symbols/configuration: `TYPE_ARM_CPU`, `OBJECT_DECLARE_CPU_TYPE`, `ARM_CPU_TYPE_SUFFIX`, inbound GPIO IRQ indices (`ARM_CPU_IRQ`..`ARM_CPU_VFNMI`), M-profile bank enums.
- Dependencies: QOM core CPU type system.
- Integration role: shared type/line-number contract for machine wiring and ARM CPU object creation.
- Risks: enum/index changes can break board wiring and interrupt line mapping.
- Study notes: quick reference for interrupt GPIO numbering when tracing board->CPU signal paths.

### `sources/virtualization-containers/qemu/target/arm/cpu-sysregs.h`
- Purpose: defines Arm ID sysreg encoding helpers and enums generated from `cpu-sysregs.h.inc`.
- Important symbols/configuration: `ENCODE_ID_REG`, `ARMIDRegisterIdx`, `ARMSysRegs`, `id_register_sysreg[]`, `get_sysreg_idx()`.
- Dependencies: shared CP_REG encoding constants and generated include list.
- Integration role: provides stable indices/encodings for ID register tables and lookups.
- Risks: enum ordering must stay aligned with generated include and lookup tables.
- Study notes: two enum passes over the same `.inc` file are used to keep indices and encoded constants synchronized.

### `sources/virtualization-containers/qemu/target/arm/cpu-sysregs.h.inc`
- Purpose: single-source list of ID/sysreg definitions consumed by macro expansion.
- Important symbols/configuration: `DEF(NAME, OP0, OP1, CRN, CRM, OP2)` entries for AA64/AA32 ID registers plus key cache/feature registers (`CLIDR_EL1`, `CTR_EL0`, `DCZID_EL0`).
- Dependencies: included by `cpu-sysregs.h` with different `DEF` macro definitions.
- Integration role: declarative registry that drives generated enums/constants without duplicating register lists.
- Risks: edits affect multiple generated constructs at once; ordering changes can break index stability.
- Study notes: treat this as authoritative ID register catalog for this subsystem.

