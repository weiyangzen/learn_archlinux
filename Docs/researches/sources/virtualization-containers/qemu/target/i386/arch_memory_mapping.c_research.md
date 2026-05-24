# Research: sources/virtualization-containers/qemu/target/i386/arch_memory_mapping.c

Source group: `group-036708-1198d119a8d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/i386/Kconfig`
- **Purpose:** Minimal target feature wiring for i386/x86_64 builds.
- **Important symbols/configuration:**
  - `config I386`: selects `APIC`; conditionally selects `PCI` when `KVM` is enabled.
  - `config X86_64`: selects `I386` (x86_64 inherits i386 target support).
- **Dependencies:** QEMU Kconfig symbols (`APIC`, `PCI`, `KVM`).
- **Integration role:** Build-time dependency glue so target/i386 code can assume APIC and KVM+PCI interoperability.
- **Risks:** Silent feature coupling (e.g., `PCI if KVM`) can obscure why some codepaths compile only in certain accel configurations.
- **Study notes:** Trace this with Meson/Kconfig generation to understand which source files are compiled per accel/target combo.

### FILE: `sources/virtualization-containers/qemu/target/i386/arch_dump.c`
- **Purpose:** Generates x86 ELF core dump notes (standard `CORE/NT_PRSTATUS` and QEMU-specific CPU-state note) and dump metadata.
- **Important symbols/configuration:**
  - `x86_64_write_elf64_note`, `x86_write_elf64_note`, `x86_cpu_write_elf32_note/elf64_note`.
  - `QEMUCPUState` + `QEMUCPUSTATE_VERSION` for custom `QEMU` note payload.
  - `cpu_get_dump_info`, `cpu_get_note_size`.
  - `HF_LMA_MASK` drives 32-bit vs 64-bit note format decisions.
- **Dependencies:** `CPUX86State`, ELF note structs, dump callbacks (`WriteCoreDumpFunction`), guest memory block list.
- **Integration role:** Used by QEMU dump subsystem to emit debuggable crash/core artifacts consumable by external tools.
- **Risks:**
  - ABI drift risk in `QEMUCPUState` if version/size handling is not kept consistent with tooling.
  - Mixed-mode behavior (64-bit target running 32-bit guest mode) depends on `first_cpu` LMA check; subtle if CPU states diverge.
  - Manual note packing offsets are error-prone.
- **Study notes:** Cross-check with consumers of QEMU ELF notes and any tooling parsing `QEMUCPUSTATE_VERSION`.

### FILE: `sources/virtualization-containers/qemu/target/i386/arch_memory_mapping.c`
- **Purpose:** Walks guest x86 page tables to build virtual→physical memory mapping list for dump/introspection.
- **Important symbols/configuration:**
  - Walkers by paging mode: `walk_pte/pde/pdpe/pml4e/pml5e` and 32-bit variants `walk_pte2/pde2/pdpe2`.
  - `PLM4_ADDR_MASK`, paging flags (`PG_PRESENT_MASK`, `PG_PSE_MASK`), CR4 flags (`PAE`, `LA57`, `PSE`).
  - Entry point: `x86_cpu_get_memory_mapping`.
- **Dependencies:** `AddressSpace` load helpers, `MemoryMappingList`, x86 control registers and hflags.
- **Integration role:** Supports crash dump memory maps and possibly monitor/debug memory introspection.
- **Risks:**
  - No explicit cycle/corruption guard when walking malformed tables (relies on finite index loops).
  - A20 masking and IO-region skipping can hide mappings users might expect.
  - Large-page handling correctness is architecture-critical.
- **Study notes:** Compare with MMU translation code (`helper.c` debug phys translation) for consistency across modes (32/PAE/LA57).

### FILE: `sources/virtualization-containers/qemu/target/i386/confidential-guest.c`
- **Purpose:** Defines abstract x86 confidential-guest QOM type.
- **Important symbols/configuration:** `OBJECT_DEFINE_ABSTRACT_TYPE(X86ConfidentialGuest, ...)`; empty class/init/finalize hooks.
- **Dependencies:** QOM/object system; base `ConfidentialGuestSupport`.
- **Integration role:** Type anchor for concrete x86 confidential guest implementations (e.g., technology-specific backends).
- **Risks:** Empty hooks are fine now, but future lifecycle logic must be added carefully to avoid API skew with class callbacks in header.
- **Study notes:** Start from concrete subclasses registering `TYPE_X86_CONFIDENTIAL_GUEST` descendants.

### FILE: `sources/virtualization-containers/qemu/target/i386/confidential-guest.h`
- **Purpose:** Declares x86-specific confidential guest class interface and inline dispatch helpers.
- **Important symbols/configuration:**
  - `TYPE_X86_CONFIDENTIAL_GUEST`, `X86ConfidentialGuestClass`.
  - Callback vtable: `kvm_type`, `cpu_instance_init`, `adjust_cpuid_features`, `check_features`.
  - Inline wrappers with defaults (0/no-op/value passthrough).
- **Dependencies:** `CPUState`, `ConfidentialGuestSupport` base class.
- **Integration role:** Contract between generic x86 CPU/KVM setup and confidential guest backend behavior.
- **Risks:** Callback return type mismatch potential (`adjust_cpuid_features` function pointer is `uint32_t`, inline wrapper returns `int`).
- **Study notes:** Track all call sites to see where CPUID filtering and KVM type selection are applied.

### FILE: `sources/virtualization-containers/qemu/target/i386/cpu-apic.c`
- **Purpose:** Bridges X86 CPU objects with APIC implementation selection, creation, realization, and monitor dumping.
- **Important symbols/configuration:**
  - `apic_get_class()` chooses `apic` / `kvm-apic` / `xen-apic` / `whpx-apic`.
  - `x86_cpu_apic_create`, `x86_cpu_apic_realize`.
  - `hmp_info_local_apic`.
- **Dependencies:** accel detection (`kvm_enabled`, `xen_enabled`, `whpx_irqchip_in_kernel`), QOM/QDev, APIC internals.
- **Integration role:** Ensures per-CPU LAPIC exists with correct backend and maps APIC MMIO once globally.
- **Risks:** Global `apic_mmio_map_once` assumes single shared mapping behavior; backend mismatch yields runtime error paths.
- **Study notes:** Verify lifecycle ordering with CPU realize/reset and APIC ID assignment requirements for x2APIC.

### FILE: `sources/virtualization-containers/qemu/target/i386/cpu-dump.c`
- **Purpose:** Human-readable x86 CPU/APIC state dump for debugging/monitor.
- **Important symbols/configuration:**
  - `x86_cpu_dump_state` (regs, segments, control regs, FPU/SIMD, code bytes).
  - `x86_cpu_dump_local_apic_state` and APIC helper formatters.
  - `cc_op_str` table for deferred flags machinery introspection.
- **Dependencies:** `CPUX86State`, APIC internals (system mode), TCG/FPU status helpers.
- **Integration role:** Core debugging aid for monitor commands and diagnostic logs.
- **Risks:** Output format is quasi-ABI for scripts/tools; adding new regs/features can break parsers.
- **Study notes:** Correlate with `cpu.h` feature bits (`APXF`, AVX512 masks) to understand conditional dump blocks.

### FILE: `sources/virtualization-containers/qemu/target/i386/cpu-internal.h`
- **Purpose:** Internal declarations shared by `cpu.c` and `cpu-system.c`.
- **Important symbols/configuration:**
  - `FeatureWordInfo` metadata model (CPUID/MSR feature words, migratability, autoenable policy).
  - `feature_word_info[]` extern.
  - Prototypes: feature expansion, crash info getters, APIC create/realize, machine reset callback.
- **Dependencies:** `X86CPU`, QAPI panic types, `CONFIG_USER_ONLY` gating.
- **Integration role:** Defines private feature-model plumbing and system-only hooks.
- **Risks:** Feature metadata mistakes propagate to CPUID ABI/migration behavior.
- **Study notes:** Read alongside `cpu.c` feature expansion logic to see how this schema is consumed.

### FILE: `sources/virtualization-containers/qemu/target/i386/cpu-param.h`
- **Purpose:** Target-wide architectural constants for virtual address and page size.
- **Important symbols/configuration:**
  - `TARGET_VIRT_ADDR_SPACE_BITS`: 47 for x86_64, 32 for i386.
  - `TARGET_PAGE_BITS`: 12 (4KiB).
- **Dependencies:** compile-time target selection.
- **Integration role:** Feeds generic exec/TCG assumptions on VA width and page granularity.
- **Risks:** 47-bit comment notes simplification vs canonical 48-bit sign-extension semantics.
- **Study notes:** Check where this constant constrains guest VA checks in user-mode emulation.

### FILE: `sources/virtualization-containers/qemu/target/i386/cpu-qom.h`
- **Purpose:** QOM type naming and declaration for x86 CPU class/instances.
- **Important symbols/configuration:**
  - `TYPE_X86_CPU` target-dependent (`x86_64-cpu` vs `i386-cpu`).
  - `OBJECT_DECLARE_CPU_TYPE(X86CPU, X86CPUClass, X86_CPU)`.
  - Suffix helpers `X86_CPU_TYPE_NAME(name)`.
- **Dependencies:** `hw/core/cpu.h`, QOM macros.
- **Integration role:** Central naming convention used across CPU model registration/lookup.
- **Risks:** Type-name mismatch breaks `cpu_class_by_name` and QMP model expansion paths.
- **Study notes:** Pair with host CPU type registration in `host-cpu.c`.

### FILE: `sources/virtualization-containers/qemu/target/i386/cpu-system.c`
- **Purpose:** System-emulation-only CPU model expansion, APIC feature helpers, crash info extraction, topology MSR helper.
- **Important symbols/configuration:**
  - Model serialization/expansion: `x86_cpu_static_props`, `x86_cpu_to_dict`, `x86_cpu_to_dict_full`, `qmp_query_cpu_model_expansion`.
  - Construction path: `x86_cpu_from_model`, `object_apply_props`.
  - Runtime helpers: `cpu_clear_apic_feature`, `cpu_set_apic_feature`, `cpu_has_x2apic_feature`, `cpu_is_bsp`.
  - Panic info: `x86_cpu_get_crash_info`, Hyper-V and KVM SEV termination handling.
- **Dependencies:** QOM/QAPI visitors, KVM run struct, Hyper-V feature state.
- **Integration role:** Back-end for QMP CPU model expansion API and crash-information reporting.
- **Risks:**
  - Expansion logic calls `x86_cpu_to_dict` after switch unconditionally, potentially overriding/duplicating intent of full mode.
  - Error flow depends on object lifecycle correctness (`object_unref` on NULL-safe behavior).
- **Study notes:** Verify QMP expectations for `static` vs `full` output against this implementation.

### FILE: `sources/virtualization-containers/qemu/target/i386/cpu.h`
- **Purpose:** Master x86 target header: architectural constants, CPUID/MSR bit definitions, CPU state structs, helpers, and API surface.
- **Important symbols/configuration:**
  - Register/segment enums (`R_EAX...`, `X86Seg`), flag/CR/MSR/CPUID masks, interrupt constants.
  - `FeatureWord` taxonomy and `FeatureWordArray`.
  - SIMD/FPU/XSTATE types and size assertions.
  - `CPUX86State`, `ArchCPU` (`X86CPU`), `X86CPUClass`.
  - Inline helpers for segmentation, eflags computation, CR4 reserved bits, interrupt gating.
- **Dependencies:** Virtually all x86 target code; TCG, accel backends, QOM/QAPI, APIC/topology headers.
- **Integration role:** Canonical ABI between translation, helpers, accelerators, migration, debug, and device integration.
- **Risks:**
  - Extremely high coupling; small field/layout changes affect migration, gdbstub, dump notes, and KVM state sync.
  - Feature-bit sprawl increases chance of inconsistent gating between CPUID, CR validation, and runtime behavior.
- **Study notes:** Treat as reference map; for any subsystem, trace from this header to implementation (`cpu.c`, `helper.c`, `gdbstub.c`, dump files).

### FILE: `sources/virtualization-containers/qemu/target/i386/gdbstub.c`
- **Purpose:** Implements x86 GDB remote register read/write mappings, including mode-width handling and optional feature XML registration.
- **Important symbols/configuration:**
  - Register index layout macros (`IDX_*`) and `gpr_map`.
  - `x86_cpu_gdb_read_register`, `x86_cpu_gdb_write_register`.
  - Segment load path `x86_cpu_gdb_load_seg`.
  - APX EGPR coprocessor access (`i386_cpu_gdb_get_egprs/set_egprs`).
  - `x86_cpu_gdb_init` feature registration.
- **Dependencies:** `CPUX86State`, gdbstub helpers, segment descriptor fetch/update helpers, APIC TPR access (system mode).
- **Integration role:** Debugger-facing CPU state ABI; keeps stable register file despite guest mode switches.
- **Risks:**
  - Register numbering/size must match XML machine descriptions exactly.
  - Writes to control regs invoke update helpers; misuse can desync state if partial writes/length assumptions are wrong.
- **Study notes:** Compare IDX ordering against `i386-*.xml` features; this is critical for debugger interoperability.

### FILE: `sources/virtualization-containers/qemu/target/i386/helper.c`
- **Purpose:** Core x86 runtime helpers outside translator: CR/A20 updates, debug address translation, MCE injection, init/SIPI/reset-related operations, physical memory access wrappers.
- **Important symbols/configuration:**
  - Flag sync: `cpu_sync_avx_hflag`, `cpu_sync_bndcs_hflags`.
  - Control register updates: `cpu_x86_update_cr0/cr3/cr4`.
  - Debug translation: `x86_cpu_get_phys_addr_attrs_debug`.
  - MCE pipeline: `cpu_x86_inject_mce`, `do_inject_x86_mce`.
  - Init/reset flows: `do_cpu_init`, `do_cpu_sipi`, `cpu_load_efer`.
- **Dependencies:** TLB/CPU execution core, runstate/QAPI events, APIC, accelerator hooks (KVM/WHPX/NVMM), memory API.
- **Integration role:** Central execution-state mutators used by gdbstub, monitor, accelerator interaction, and CPU lifecycle paths.
- **Risks:**
  - CR update correctness is security/architectural-critical (mode transitions, reserved-bit enforcement).
  - MCE injection has complex policy branches (recursive, AR, broadcast) with guest-reset side effects.
  - Debug translation duplicates page-walk logic; divergence risk vs main MMU path.
- **Study notes:** Cross-compare with `arch_memory_mapping.c` and translated MMU helpers to detect semantic drift.

### FILE: `sources/virtualization-containers/qemu/target/i386/helper.h`
- **Purpose:** Declares TCG helper interfaces for x86 translated ops.
- **Important symbols/configuration:**
  - `DEF_HELPER*` declarations for arithmetic/flags, control transfers, CR/MSR/IO/SVM, FPU/MMX/SSE/XSAVE, misc instructions.
  - Conditional declarations under `TARGET_X86_64` and `!CONFIG_USER_ONLY`.
- **Dependencies:** TCG helper macro framework and corresponding helper implementations.
- **Integration role:** Contract between translator-generated calls and C helper implementations.
- **Risks:** Signature mismatch between declaration and implementation can cause runtime corruption; very broad surface area.
- **Study notes:** When tracing an instruction’s slow path, start from translator emission to matching helper declaration here.

### FILE: `sources/virtualization-containers/qemu/target/i386/host-cpu.c`
- **Purpose:** Host CPU probing and initialization for `-cpu host` / `-cpu max` behaviors.
- **Important symbols/configuration:**
  - Host phys bits: `host_cpu_phys_bits`, `host_cpu_adjust_phys_bits`.
  - Realize hook: `host_cpu_realizefn`.
  - Host vendor/family/model/stepping and model-id extraction.
  - QOM type registration for `X86_CPU_TYPE_NAME("host")` inheriting from `"max"`.
- **Dependencies:** host `cpuid` instruction wrapper, CPU property setters, type registration, warning/report infra.
- **Integration role:** Aligns virtual CPU defaults with host capabilities and defines host CPU type metadata/ordering.
- **Risks:**
  - Assumes x86 host safety (explicitly noted); misuse on non-x86 host would be invalid.
  - Phys-bits warnings are one-time and non-fatal; misconfiguration can persist silently after warning.
- **Study notes:** Inspect how machine types combine with `host-phys-bits` and compatibility knobs for migration safety.

### FILE: `sources/virtualization-containers/qemu/target/i386/host-cpu.h`
- **Purpose:** Public declarations for host CPU probing/init helpers used by x86 CPU code.
- **Important symbols/configuration:** prototypes for phys-bits, instance init, realize hook, vendor/FMS query, Intel vendor check.
- **Dependencies:** x86 CPU types and error handling types.
- **Integration role:** Thin interface between generic x86 CPU setup and host-specific probing implementation.
- **Risks:** Minimal; mostly API hygiene.
- **Study notes:** Keep synchronized with `host-cpu.c` exports and callers in CPU class init path.

### FILE: `sources/virtualization-containers/qemu/target/i386/igvm.c`
- **Purpose:** x86-native IGVM support: ingest VP context, map memory via e820, populate MADT parameter area, apply BSP reset context.
- **Important symbols/configuration:**
  - `IgvmNativeVpContextX64` context layout.
  - `qigvm_x86_load_context`, `qigvm_x86_set_vp_context`, `qigvm_x86_bsp_reset`.
  - `qigvm_x86_get_mem_map_entry` (e820 → confidential guest memory map types).
  - `qigvm_directive_madt` parameter handling.
- **Dependencies:** x86 CPU state mutators (`cpu_load_efer`, `cpu_x86_update_cr*`, segment loader), e820 table, ACPI MADT builder, IGVM internal structures.
- **Integration role:** Bridges IGVM file directives to actual guest CPU/memory bootstrap state in QEMU.
- **Risks:**
  - Global static `bsp_context` lifetime/statefulness; only index 0 allowed.
  - Assumes incoming context struct layout/size correctness.
  - MADT copy checks size but not semantic validation of generated table vs IGVM expectations.
- **Study notes:** Follow end-to-end IGVM load flow to see when context is captured/applied relative to CPU reset and machine init.

