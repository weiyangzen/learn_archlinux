# Research: sources/virtualization-containers/qemu/target/s390x/cpu_features_def.h.inc

Source group: `group-036763-8386034d2027`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/s390x/Kconfig`
- **Purpose:** Build-time toggles for enabling the s390x target and optional legacy CPU model set.
- **Important config:** `S390X` selects `PCI` and `S390_FLIC`; `S390X_LEGACY_CPUS` defaults to `y` and depends on `S390X`.
- **Dependencies:** Kconfig symbol graph; consumed by compile-time conditionals (notably in CPU model tables).
- **Integration role:** Governs whether old z900/z990/z9-era models are compiled in.
- **Risks / study notes:** Changing `S390X_LEGACY_CPUS` changes externally visible CPU model list and migration compatibility expectations.

## `sources/virtualization-containers/qemu/target/s390x/arch_dump.c`
- **Purpose:** Emits s390x ELF core dump notes and protected-virtualization (PV) dump sections.
- **Important symbols:** `Note` union; note writers (`s390x_write_elf64_*`); `note_core[]`, `note_linux[]`; PV lifecycle via `pv_dump_initialized`; arch hooks `arch_sections_add/write/write_hdr/cleanup`.
- **Dependencies:** ELF note constants, `DumpState`, guest phys block iteration, KVM s390 PV APIs (`kvm_s390_dump_*`, `kvm_s390_pv_dmp_get_size_*`), `s390_is_pv()`.
- **Integration role:** Connected through `s390_cpu_write_elf64_note()`, `cpu_get_dump_info()`, `cpu_get_note_size()` into generic dump pipeline.
- **Risks:** Global `pv_dump_initialized` is stateful across phases; dynamic PV note sizing must match KVM-returned sizes; partial failure paths may leave PV dump session active until cleanup.
- **Study notes:** Track endianness conversion (`cpu_to_be*`) and how note size uses `sizeof(Note)-sizeof(contents)+content_size` to support variable payloads.

## `sources/virtualization-containers/qemu/target/s390x/cpu-dump.c`
- **Purpose:** Human-readable CPU state dump (PSW, GPRs, FP/vector, control regs).
- **Important symbols:** `s390_cpu_dump_state()`, `cc_name()`, `CPU_DUMP_FPU`.
- **Dependencies:** `tcg_enabled()`, `s390_has_feat(S390_FEAT_VECTOR)`, `get_freg()`.
- **Integration role:** Wired into `CPUClass::dump_state` for monitor/debug output.
- **Risks:** `cc_name(env->cc_op)` assumes valid enum index when `cc_op > 3` path is taken; formatting depends on feature flags.
- **Study notes:** Distinguishes TCG condition-code internals vs KVM mode printing behavior.

## `sources/virtualization-containers/qemu/target/s390x/cpu-param.h`
- **Purpose:** Target memory/address-space constants.
- **Important symbols:** `TARGET_PAGE_BITS=12`, `TARGET_VIRT_ADDR_SPACE_BITS=64`.
- **Dependencies:** Generic target/MMU code uses these constants.
- **Integration role:** Defines s390x page size (4KiB) and virtual width globally.
- **Risks / study notes:** Changes would be architecture-wide ABI/translation-impacting and effectively non-trivial.

## `sources/virtualization-containers/qemu/target/s390x/cpu-qom.h`
- **Purpose:** QOM type declarations/macros for s390 CPU object model.
- **Important symbols:** `TYPE_S390_CPU`, `OBJECT_DECLARE_CPU_TYPE`, `S390_CPU_TYPE_NAME(name)`.
- **Dependencies:** QOM core (`hw/core/cpu.h`).
- **Integration role:** Shared naming contract for CPU model type registration and lookup.
- **Risks / study notes:** Type-name suffix conventions are relied on by listing/query code that strips `-s390x-cpu`.

## `sources/virtualization-containers/qemu/target/s390x/cpu-system.c`
- **Purpose:** System-mode CPU runtime behavior: work detection, reset integration, halt/state transitions, KVM system hooks.
- **Important symbols:** `s390_cpu_has_work`, `s390_cpu_set_state`, `s390_count_running_cpus`, `s390_sysemu_ops`, crash-info QOM property.
- **Dependencies:** KVM bridge (`kvm_s390_*`), timers, reset framework, machine SMP limits, PV checks.
- **Integration role:** Provides `SysemuCPUOps`; ties CPU lifecycle to VM state and device/system services.
- **Risks:** Invalid state triggers `exit(1)` (hard failure); subtle WAIT/halting differences between TCG and KVM; core-id uniqueness checks are critical for correctness.
- **Study notes:** Understand distinction between architectural CPU state (`STOPPED/LOAD/OPERATING`) and generic `CPUState::halted`.

## `sources/virtualization-containers/qemu/target/s390x/cpu.c`
- **Purpose:** Core s390 CPU class implementation (realize/reset/pc/TCG ops/PSW handling).
- **Important symbols:** `s390_cpu_set_psw`, `s390_cpu_get_psw_mask`, `s390_cpu_reset_hold`, `s390_cpu_realizefn`, `s390_tcg_ops`, `s390_cpu_class_init`.
- **Dependencies:** CPU model realization (`s390_realize_cpu_model`), KVM reset ioctls, TCG translator hooks, disassembly/capstone info, gdb init.
- **Integration role:** Central glue between architecture state, accelerator backend, QOM registration, and execution engine.
- **Risks:** Reset field-range `memset` boundaries are structural and fragile to `CPUS390XState` layout changes; early exception PSW logic affects correctness of boot/interrupt paths.
- **Study notes:** Read alongside `cpu.h` markers (`start_initial_reset_fields`, etc.) and `tcg/tcg_s390x.*` for TB flag semantics.

## `sources/virtualization-containers/qemu/target/s390x/cpu.h`
- **Purpose:** Primary architectural header: CPU state struct, PSW/MMU/interrupt constants, helper prototypes.
- **Important symbols:** `CPUS390XState`, `S390CPU`, `S390CPUClass`, PSW masks, MMU indices, feature/interrupt enums, inline helpers (`get_freg`, `s390x_env_mmu_index`, `setcc`).
- **Dependencies:** QOM CPU types, CPU models/features, float status, QAPI machine types.
- **Integration role:** Shared contract across emulation, KVM integration, debug, and device code.
- **Risks:** Very high coupling surface; bitmask correctness is critical; `s390x_env_mmu_index` aborts on unsupported ASC access-register mode.
- **Study notes:** The reset-delimiter marker fields in `CPUS390XState` are key to understanding reset tiers in `cpu.c`.

## `sources/virtualization-containers/qemu/target/s390x/cpu_features.c`
- **Purpose:** Runtime feature definition lookup, bitmap conversion, feature block encode/decode, group initialization.
- **Important symbols:** `s390_features[]` via `cpu_features_def.h.inc`, `s390_fill_feat_block`, `s390_add_from_feat_block`, `s390_get_deprecated_features`, `s390_feature_groups`.
- **Dependencies:** Generated defs (`gen-features.h`), bitmap ops, PV mode check.
- **Integration role:** Bridges internal feature bitmap to architecture-visible bit blocks (STFL/SCLP/crypto subfunction formats).
- **Risks:** PV-mode post-filtering can diverge from model expectations if lists drift; linear feature lookup is simple but relies on stable enum ordering.
- **Study notes:** Big-endian bit helpers are essential; feature block formats differ in bit length (128/256/16384).

## `sources/virtualization-containers/qemu/target/s390x/cpu_features.h`
- **Purpose:** Public feature API/types for s390x feature handling.
- **Important symbols:** `S390FeatType`, `S390FeatDef`, `S390FeatBitmap`, `S390FeatInit`, BE bit helper inlines.
- **Dependencies:** bitmap library, generated enums/group macros.
- **Integration role:** Shared interface for model code, KVM capability mapping, QMP CPU model operations.
- **Risks / study notes:** `BE_BIT_NR` and `set_be_bit` conventions must match all block encode/decode call sites.

## `sources/virtualization-containers/qemu/target/s390x/cpu_features_def.h`
- **Purpose:** Defines `S390Feat` enum from raw feature include file.
- **Important symbols:** `S390Feat`, `S390_FEAT_MAX`.
- **Dependencies:** macro expansion from `cpu_features_def.h.inc`.
- **Integration role:** Canonical feature ID space used by all bitmaps and generated lists.
- **Risks / study notes:** Enum ordering stability matters for persisted/generated bitmaps.

## `sources/virtualization-containers/qemu/target/s390x/cpu_features_def.h.inc`
- **Purpose:** Master raw feature catalog (`DEF_FEAT` entries): names, transport type, bit positions, descriptions.
- **Important symbols:** Hundreds of `DEF_FEAT(...)` entries across STFL, SCLP, crypto, UV, PFCR, etc.
- **Dependencies:** Included by both enum and feature-def table builders.
- **Integration role:** Single-source-of-truth for user-visible feature flags and block mapping.
- **Risks:** Typos in names/descriptions/bit numbers propagate widely; backward-compatibility sensitive for CLI/QMP feature names.
- **Study notes:** Distinguish “base facility bits” vs many algorithm/subfunction bits and group-derived semantics.

## `sources/virtualization-containers/qemu/target/s390x/cpu_models.c`
- **Purpose:** CPU model database, compatibility checks, model realization, QOM class/type registration for s390 CPUs.
- **Important symbols:** `s390_cpu_defs[]`, `get_max_cpu_model`, `s390_realize_cpu_model`, `check_consistency`, `s390_has_feat`, `register_types`.
- **Dependencies:** KVM host-model querying/apply, generated feature bitsets (`gen-features.h`), QOM property system.
- **Integration role:** Decides what CPU models exist (`qemu`, `max`, `host`, per-generation models), what features they carry, and whether selected model is legal.
- **Risks:** Large dependency table in `check_consistency` must stay aligned with evolving features; static cached CPU pointers in helpers assume CPU0 lifecycle; mixed-model prohibition enforced globally.
- **Study notes:** Understand differences among `base_feat`, `default_feat`, `full_feat`; legacy models are conditionally compiled via `CONFIG_S390X_LEGACY_CPUS`.

## `sources/virtualization-containers/qemu/target/s390x/cpu_models.h`
- **Purpose:** CPU model data structures and model utility APIs.
- **Important symbols:** `S390CPUDef`, `S390CPUModel`, CPUID/IBC extraction macros, `s390_cpuid_from_cpu_model`.
- **Dependencies:** feature headers, generated features, CPU core types.
- **Integration role:** Interface boundary between model selection, KVM apply/query, and CPU realization.
- **Risks / study notes:** CPUID bit-layout macros are migration and guest-visible sensitive.

## `sources/virtualization-containers/qemu/target/s390x/cpu_models_system.c`
- **Purpose:** System-mode QMP CPU-model management (query definitions, expansion, comparison, baseline) and model application.
- **Important symbols:** `qmp_query_cpu_definitions`, `qmp_query_cpu_model_expansion`, `qmp_query_cpu_model_comparison`, `qmp_query_cpu_model_baseline`, `apply_cpu_model`.
- **Dependencies:** QAPI visitors/QDict/QMP structs, object property reflection, model conversion helpers.
- **Integration role:** User-facing control plane for CPU model introspection and negotiation (e.g., migration planning).
- **Risks:** Property application via dynamic visitor path can fail late; `apply_cpu_model` allows only one effective model globally and rejects mixed configurations.
- **Study notes:** Baseline logic intersects feature bitmaps first, then picks best fitting base model and trims to `full_feat`.

## `sources/virtualization-containers/qemu/target/s390x/cpu_models_user.c`
- **Purpose:** User-mode stub for model application.
- **Important symbols:** `apply_cpu_model` no-op.
- **Dependencies:** Shared signatures only.
- **Integration role:** Satisfies linkage while user-mode omits system/KVM CPU-model plumbing.
- **Risks / study notes:** Feature/model enforcement is intentionally absent in user mode here.

## `sources/virtualization-containers/qemu/target/s390x/diag.c`
- **Purpose:** Implements selected DIAG instruction behaviors (`diag 0x288`, `diag 0x308` paths).
- **Important symbols:** `handle_diag_288`, `handle_diag_308`, `diag308_parm_check`.
- **Dependencies:** watchdog diag288 device class, IPL subsystem (`s390_ipl_*`), KVM flags, PV memory access APIs.
- **Integration role:** Privileged guest control flows for watchdog and IPL/reset/PV boot orchestration.
- **Risks:** Subcode/parameter validation is strict and exception-driven; PV and non-PV memory paths diverge; PV start rejects hugepage-backed setups under current constraints.
- **Study notes:** `DIAG308_SET/PV_SET` validate IPLB length first, then full block, with QEMU-SCSI compatibility fallback.

## `sources/virtualization-containers/qemu/target/s390x/gdbstub.c`
- **Purpose:** GDB register access implementation and coprocessor register-set registration for s390x.
- **Important symbols:** `s390_cpu_gdb_read_register`, `s390_cpu_gdb_write_register`, `s390_cpu_gdb_init`, per-XML register handlers (`acr/fpr/vx/gs/cr/virt/...`).
- **Dependencies:** gdbstub helpers, XML feature descriptors, CPU synchronization hooks, TLB flush on control-register writes.
- **Integration role:** Exposes architectural and virtualization state to debugger in segmented register files.
- **Risks:** Register numbering must match XML definitions exactly; write handlers must maintain side effects (`cpu_synchronize_post_init`, `tlb_flush`).
- **Study notes:** Vector register wire format differs for V0-15 low halves vs V16-31 full 128-bit payloads.

## `sources/virtualization-containers/qemu/target/s390x/gen-features.c`
- **Purpose:** Code generator for `gen-features.h` (feature bitset macros and group enum data).
- **Important symbols:** feature group macros (`S390_FEAT_GROUP_*`), per-generation `base/default/full_*` arrays, QEMU feature sets (`qemu_MIN...MAX`), printers.
- **Dependencies:** raw feature enum IDs (`cpu_features_def.h`), C stdio; run as build-time generator.
- **Integration role:** Produces compact bitmap initializers consumed by runtime feature/model code.
- **Risks:** Generator data is authoritative; stale/generated mismatch can create hard-to-debug runtime model issues; includes explicit deprecation mutation at GEN15 (CSSKE/BPB clearing).
- **Study notes:** Design encodes incremental evolution: each generation accumulates previous bits before emitting macros.

## `sources/virtualization-containers/qemu/target/s390x/helper.c`
- **Purpose:** System-mode helper routines for timers, debug VA->PA translation, WAIT handling, lowcore mapping, restart interrupt.
- **Important symbols:** `s390x_tod_timer`, `s390x_cpu_timer`, `s390_cpu_get_phys_addr_debug`, `s390_handle_wait`, `cpu_map_lowcore`, `do_restart_interrupt`.
- **Dependencies:** interrupt injectors, MMU translate API, runstate shutdown/panic APIs, address-space map/unmap.
- **Integration role:** Runtime utility layer supporting exception/interrupt and debug behaviors.
- **Risks:** Lowcore mapping must succeed with full `LowCore` size or abort; WAIT behavior can trigger guest shutdown or panic based on PSW address pattern.
- **Study notes:** Debug translation intentionally uses data-load translation to bypass IEP instruction-fetch restrictions.

## `sources/virtualization-containers/qemu/target/s390x/helper.h`
- **Purpose:** TCG helper declaration list for s390 instruction emulation and system operations.
- **Important symbols:** Massive `DEF_HELPER*` catalog across string ops, arithmetic, FP/vector, MMU/control, I/O, DIAG, SIGP, PCI, etc.
- **Dependencies:** TCG helper macro system and corresponding implementations in helper source files.
- **Integration role:** Defines callable helper ABI between translated TCG code and C helpers.
- **Risks:** Signature mismatches are high-impact (runtime crashes/corruption); call flags (`TCG_CALL_NO_*`) must accurately describe side effects for optimizer correctness.
- **Study notes:** Separate user-only/system-only helper declarations via `#ifndef CONFIG_USER_ONLY`; vector helper surface is especially large and worth focused mapping.

