# Research: sources/virtualization-containers/qemu/target/ppc/cpu-models.h

Source group: `group-036742-e5429a52fa72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/qemu/target/ppc/Kconfig](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/Kconfig)
- Purpose: Minimal target feature toggles for PPC build selection.
- Important symbols/configuration: `config PPC` (base bool), `config PPC64` (bool, `select PPC`).
- Dependencies: Kconfig symbol dependency graph only.
- Integration role: Lets PPC64 builds automatically pull PPC-common target code paths.
- Risks: Very small file, but wrong select logic would break target inclusion silently.
- Study notes: This is the root feature gate; follow references to `CONFIG_PPC`/`CONFIG_PPC64` in C preprocessor guards.

## FILE: [sources/virtualization-containers/qemu/target/ppc/arch_dump.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/arch_dump.c)
- Purpose: Emits PPC ELF core-dump notes (`NT_PRSTATUS`, `NT_PRFPREG`, `NT_PPC_VMX`, `NT_PPC_VSX`, `NT_PPC_SPE`) for 32/64-bit targets.
- Important symbols/configuration: `Note`/`NoteFuncArg`, packed note payload structs, `note_func[]` dispatch table, `cpu_get_dump_info`, `cpu_get_note_size`, `ppc*_cpu_write_elf*_note`.
- Dependencies: `cpu.h` register helpers (`cpu_read_xer`, `cpu_fpr_ptr`, `cpu_avr_ptr`, `cpu_vsrl_ptr`, `ppc_get_vscr`), dump endianness converters (`cpu_to_dump*`), machine type lookup, ELF constants.
- Integration role: Architecture-specific backend called by generic dump framework to serialize per-vCPU register state.
- Risks: Layout correctness is fragile (`QEMU_PACKED` + manual padding to Linux `elf_prstatus` layout), endianness/byteswap correctness in VMX path, pointer-sized `reg_t` changes across PPC32/PPC64.
- Study notes: Verify note sizes/namesz/descsz math and endian conversion flow first; this file is a good map of which PPC register banks are considered “core-dump ABI”.

## FILE: [sources/virtualization-containers/qemu/target/ppc/compat.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/compat.c)
- Purpose: Implements POWER logical compatibility modes (PVR/PCR) and user-facing compat properties.
- Important symbols/configuration: `CompatInfo`, ordered `compat_table[]`, `ppc_check_compat`, `ppc_set_compat`, `ppc_set_compat_all`, `ppc_compat_max_vthreads`, property get/set/add helpers.
- Dependencies: KVM (`kvmppc_set_compat`), CPU class fields (`spapr_logical_pvr`, `pcr_supported`, `pcr_mask`), run-on-CPU execution, QOM property/visitor APIs.
- Integration role: Central policy layer for selecting ISA-compat mode on individual/all vCPUs and exposing it as a machine/CPU property.
- Risks: Table order is semantic (oldest→newest); pointer-order comparisons depend on that invariant. KVM failures propagate at runtime. Guest thread-count capping can surprise if compat mode changes.
- Study notes: Read with `cpu_init.h` PCR masks/support and `cpu-models.h` logical PVR constants to understand allowed compat transitions.

## FILE: [sources/virtualization-containers/qemu/target/ppc/cpu-models.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/cpu-models.c)
- Purpose: Registers a very large catalog of PPC CPU QOM types and alias mappings.
- Important symbols/configuration: macro generators `POWERPC_DEF*`, per-model `TypeInfo` registration via `type_init`, `ppc_cpu_aliases[]`, deprecation support (`cc->deprecation_note`).
- Dependencies: `cpu-models.h` constants (PVR/SVR names), QOM type system, compile-time gates (`TARGET_PPC64`, `CONFIG_USER_ONLY`).
- Integration role: Converts user-visible CPU model strings into concrete CPU classes with fixed PVR/SVR identity.
- Risks: Macro-heavy definitions are hard to audit; alias drift or duplicate naming can cause subtle CLI/QMP behavior changes; gated blocks may differ between user/system/PPC64 builds.
- Study notes: Treat as data registry plus macro plumbing; for behavior, trace from registered model to family class init and feature flags.

## FILE: [sources/virtualization-containers/qemu/target/ppc/cpu-models.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/cpu-models.h)
- Purpose: Declares model-alias structure and authoritative numeric constants for PPC PVR/SVR/logical PVR IDs.
- Important symbols/configuration: `PowerPCCPUAlias`, `ppc_cpu_aliases[]` extern, huge enums for `CPU_POWERPC_*`, `CPU_POWERPC_LOGICAL_*`, `POWERPC_SVR_*`.
- Dependencies: Consumed broadly by model registration, compat logic, and CPU identification paths.
- Integration role: Shared constant catalog linking textual model names to architecture identifiers used at runtime.
- Risks: Constant mistakes/duplicates propagate globally; many `#define` aliases obscure one-to-many model identity and can hide regressions.
- Study notes: Distinguish physical PVR IDs from sPAPR logical PVRs; compat code uses logical values, not raw chip PVRs.

## FILE: [sources/virtualization-containers/qemu/target/ppc/cpu-param.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/cpu-param.h)
- Purpose: Defines PPC target address-space width and page-size parameterization knobs.
- Important symbols/configuration: `TARGET_VIRT_ADDR_SPACE_BITS` (32 vs 64 with `TARGET_ABI32` override), `TARGET_PAGE_BITS_VARY` for user-only, fixed `TARGET_PAGE_BITS 12` for system mode.
- Dependencies: Target build macros (`TARGET_PPC64`, `TARGET_ABI32`, `CONFIG_USER_ONLY`).
- Integration role: Global architectural parameters used by memory/MMU core code.
- Risks: Build-mode-sensitive behavior; wrong ABI/page assumptions can break address translation or user-mode emulation edge cases.
- Study notes: Keep this in sync with any PPC user-mode variable-page logic and system-mode assumptions.

## FILE: [sources/virtualization-containers/qemu/target/ppc/cpu-qom.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/cpu-qom.h)
- Purpose: QOM-facing PPC CPU type declarations shared across target code.
- Important symbols/configuration: `TYPE_POWERPC_CPU` (32/64-specific), `OBJECT_DECLARE_CPU_TYPE`, `POWERPC_CPU_TYPE_NAME`, `TYPE_HOST_POWERPC_CPU`, `PPCTimebase` and `VMSTATE_PPC_TIMEBASE_V`.
- Dependencies: QOM/object system, CPU core headers, migration VMState framework (non-user mode).
- Integration role: Canonical type/ABI declarations used by CPU class/object implementation and migration wiring.
- Risks: Type-name mismatches break object lookup; VMState struct/version mismatches risk migration compatibility.
- Study notes: Pair with `cpu.h` (`ArchCPU`, `PowerPCCPUClass`) to map declarations to full object layout.

## FILE: [sources/virtualization-containers/qemu/target/ppc/cpu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/cpu.c)
- Purpose: Core register/state mutators for XER/CR/VSCR/FPSCR and selected privileged debug/control SPR behavior.
- Important symbols/configuration: `cpu_read_xer`/`cpu_write_xer`, `ppc_store_vscr`/`ppc_get_vscr`, `ppc_set_cr`/`ppc_get_cr`, `ppc_store_lpcr`, `ppc_update_ciabr`, `ppc_update_daw*`, `ppc_store_fpscr`.
- Dependencies: `cpu.h` bit definitions/macros, helper register functions (`hreg_store_msr`, `hreg_compute_hflags`), softfloat status control, breakpoint/watchpoint APIs, TCG/KVM mode checks.
- Integration role: Shared low-level state transition helpers used by instruction emulation, debug facilities, interrupt handling, and dump code.
- Risks: Bitfield handling is architecture-version-sensitive (ISA300 vs older), debug watchpoint privilege/mask logic is error-prone, and some behavior is build-mode gated (`CONFIG_USER_ONLY`, `TARGET_PPC64`).
- Study notes: Validate each setter’s side effects (hflags recompute, interrupt checks, fp rounding) rather than only stored values.

## FILE: [sources/virtualization-containers/qemu/target/ppc/cpu.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/cpu.h)
- Purpose: Primary PPC architecture header: CPU state structs, bit definitions, exception/MMU models, instruction feature flags, helpers, and public APIs.
- Important symbols/configuration: `CPUPPCState`/`ArchCPU`/`PowerPCCPUClass`, massive `SPR_*`/`MSR_*`/`FPSCR_*`/`LPCR_*` constants, exception and interrupt enums, instruction capability bitmasks (`PPC_*`, `PPC2_*`), inline helpers (`ppc_interrupts_little_endian`, register accessors).
- Dependencies: Nearly all PPC target modules plus QEMU core CPU/QOM/timer/debug/migration frameworks.
- Integration role: Contract layer for PPC target implementation; most other PPC files include and depend on this ABI.
- Risks: High complexity and overlapping bit semantics across CPU families; macro misuse or wrong field extraction can create subtle architectural bugs; many compile-time conditionals change layout/behavior.
- Study notes: Build a mental map by domains (exceptions, MMU/TLB, registers, features, class/object APIs) before reading implementation files.

## FILE: [sources/virtualization-containers/qemu/target/ppc/cpu_init.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/cpu_init.h)
- Purpose: Predefined feature/mask bundles for POWER9/10/11 CPU-family initialization.
- Important symbols/configuration: `PPC_INSNS_FLAGS_POWER*`, `PPC_INSNS_FLAGS2_POWER*`, `PPC_MSR_MASK_POWER*`, `PPC_PCR_MASK_POWER*`, `PPC_PCR_SUPPORTED_POWER*`, `PPC_LPCR_MASK_POWER*`, `POWERPC_FLAGS_POWER*`.
- Dependencies: Bit/flag constants from `cpu.h` and compat PCR semantics from PPC target logic.
- Integration role: Single source of truth for per-generation feature enablement and architectural masks used during class init.
- Risks: Inconsistent mask updates across related macros can desynchronize advertised ISA level vs allowed register bits/compat modes.
- Study notes: When adding new ISA features, update all parallel macro families (insns, insns2, msr/lpcr/pcr, flags) together.

