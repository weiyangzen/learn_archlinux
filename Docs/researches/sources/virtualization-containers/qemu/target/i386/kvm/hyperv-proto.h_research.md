# Research: sources/virtualization-containers/qemu/target/i386/kvm/hyperv-proto.h

Source group: `group-036713-3ac75c2b565b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/target/i386/kvm/hyperv-proto.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/i386/kvm/hyperv-proto.h)
- **Purpose**: x86-specific Hyper-V protocol constants for CPUID leaves, feature bits, MSR numbers, and SynIC/SynDbg control bitfields used by QEMU/KVM.
- **Important symbols/config**: `HV_CPUID_*`, `HV_X64_MSR_*`, `HV_SYNIC_*`, `HV_SYNDBG_*`, `HV_HYPERCALL_ENABLE`, `HV_CRASH_CTL_NOTIFY`, nested feature bits like `HV_NESTED_MSR_BITMAP`.
- **Dependencies**: includes generic Hyper-V protocol header `hw/hyperv/hyperv-proto.h`; consumed by x86 KVM Hyper-V logic (`hyperv.c`, `kvm.c`).
- **Integration role**: canonical numeric contract between guest-visible Hyper-V interface and QEMU internals.
- **Risks**: protocol drift against kernel/Hyper-V spec can cause guest feature misreporting; bit/macro mistakes here propagate widely.
- **Study notes**: map each macro family to where it is read/written (`hyperv_fill_cpuids()`, `kvm_put_msrs()/kvm_get_msrs()`, `kvm_hv_handle_exit()`).

## [sources/virtualization-containers/qemu/target/i386/kvm/hyperv-stub.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/i386/kvm/hyperv-stub.c)
- **Purpose**: fallback implementation when `CONFIG_HYPERV=n`.
- **Important symbols/config**: stubbed `hyperv_x86_synic_*`, `hyperv_enable_synic()`, `hyperv_syndbg_query_options()`, and (under `CONFIG_KVM`) minimal `kvm_hv_handle_exit()`.
- **Dependencies**: `hyperv.h`; relies on shared enums/status codes like `HV_STATUS_INVALID_HYPERCALL_CODE`.
- **Integration role**: keeps build/link stable and provides predictable no-op behavior without full Hyper-V support.
- **Risks**: behavior differences vs real Hyper-V path can hide integration assumptions during non-HyperV builds.
- **Study notes**: compare exit handling here vs `hyperv.c` to understand what functionality disappears when Hyper-V is disabled.

## [sources/virtualization-containers/qemu/target/i386/kvm/hyperv.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/i386/kvm/hyperv.c)
- **Purpose**: concrete x86 Hyper-V runtime handling on KVM (SynIC lifecycle, Hyper-V exits, Hyper-V hypercalls, synthetic debugger plumbing).
- **Important symbols/config**: `kvm_hv_handle_exit()`, `hyperv_x86_synic_update()`, `async_safe_run_on_cpu()`, `HV_X64_MSR_SCONTROL/SIMP/SIEFP`, `HV_POST_MESSAGE`, `HV_SIGNAL_EVENT`, `HV_X64_MSR_SYNDBG_*`.
- **Dependencies**: `hyperv.h`, `hw/hyperv/hyperv.h`, `hyperv-proto.h`, CPU env MSR fields, main-loop locking (`bql_lock`).
- **Integration role**: bridge between KVM Hyper-V exits (`KVM_EXIT_HYPERV_*`) and higher-level Hyper-V emulation services in `hw/hyperv`.
- **Risks**: incorrect feature gating or unsafe MSR-triggered memory hierarchy updates can cause guest instability.
- **Study notes**: follow SynIC MSR write path: KVM exit -> env update -> async update callback -> `hyperv_synic_update()`.

## [sources/virtualization-containers/qemu/target/i386/kvm/hyperv.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/i386/kvm/hyperv.h)
- **Purpose**: public x86 KVM Hyper-V interface declarations.
- **Important symbols/config**: `kvm_hv_handle_exit()` (only under `CONFIG_KVM`), SynIC helpers, VMBus recommended-feature hook.
- **Dependencies**: `cpu.h`, `system/kvm.h`, `hw/hyperv/hyperv.h`.
- **Integration role**: contract between generic x86 KVM code (`kvm.c`) and Hyper-V-specific implementation/stub.
- **Risks**: ABI drift between declarations and implementation (`hyperv.c` vs `hyperv-stub.c`) can produce subtle build/runtime mismatch.
- **Study notes**: treat this as entry points index for Hyper-V-related control flow from `kvm_arch_handle_exit()`.

## [sources/virtualization-containers/qemu/target/i386/kvm/kvm-cpu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/i386/kvm/kvm-cpu.c)
- **Purpose**: x86 CPU-type initialization path specific to KVM accelerator.
- **Important symbols/config**: `kvm_cpu_realizefn()`, `kvm_set_guest_phys_bits()`, `kvm_cpu_instance_init()`, `kvm_cpu_xsave_init()`, `kvm_default_props[]`.
- **Dependencies**: host CPU discovery (`host_cpuid`, `host_cpu_realizefn`), KVM CPUID/MSR helpers, address space init, accel CPU class framework.
- **Integration role**: wires KVM-specific defaults/capability-derived adjustments into CPU realize/instance-init lifecycle.
- **Risks**: static mutable default property table (`kvm_default_props`) is globally changed based on irqchip mode; ordering constraints are strict and easy to regress.
- **Study notes**: keep the realize-order comment as ground truth when tracing feature expansion issues.

## [sources/virtualization-containers/qemu/target/i386/kvm/kvm.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/i386/kvm/kvm.c)
- **Purpose**: central x86 KVM backend for VM/vCPU init, CPUID/MSR exposure, state sync, exit handling, Hyper-V/Xen/TDX/SEV integration, IRQ/MSI routing, and capability negotiation.
- **Important symbols/config**:
  - Capability discovery/flags: many `has_msr_*`, `has_xsave2`, `has_exception_payload`, `hv_vpindex_settable`.
  - CPUID paths: `kvm_arch_get_supported_cpuid()`, `kvm_hyperv_expand_features()`, `hyperv_fill_cpuids()`, `kvm_x86_build_cpuid()`.
  - MSR paths: `kvm_init_msrs()`, `kvm_put_msrs()`, `kvm_get_msrs()`, MSR filter handlers.
  - Runtime/exit paths: `kvm_arch_pre_run()`, `kvm_arch_post_run()`, `kvm_arch_handle_exit()`, async event handling.
- **Dependencies**: Linux KVM ioctls/caps, x86 CPU core, APIC/IOAPIC/PCI/IOMMU, migration framework, Hyper-V subsystem, Xen emulation, confidential guest backends (`sev`, `tdx`), vMSR energy helper.
- **Integration role**: authoritative glue layer between QEMU x86 CPU model/state and KVM kernel ABI.
- **Risks**:
  - Very high complexity and global mutable state increase regression risk.
  - Heavy cap-dependent branching means behavior differs significantly across kernels/hosts.
  - Hyper-V CPUID/MSR synthesis correctness is migration-critical.
  - Notable suspicious patterns in snippet: SynDbg vendor leaf `EAX` assignment appears overwritten; CET shadow-stack check in one `kvm_get_msrs()` branch appears to mix feature word/register constants.
- **Study notes**:
  - Trace in phases: `kvm_arch_init()` -> `kvm_arch_init_vcpu()` -> run loop (`pre_run/post_run/handle_exit`) -> migration save/restore (`put/get registers`).
  - Keep Hyper-V feature table `kvm_hyperv_properties[]` as dependency map for enlightenment flags.
  - When debugging guest-visible mismatches, inspect both CPUID construction and MSR transfer paths.

## [sources/virtualization-containers/qemu/target/i386/kvm/kvm_i386.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/i386/kvm/kvm_i386.h)
- **Purpose**: x86 KVM public header exposing accelerator-specific helpers/macros/APIs.
- **Important symbols/config**: `KVM_MAX_CPUID_ENTRIES`, in-kernel irqchip helper macros, CPUID/MSR query APIs, Hyper-V expansion API, SMM/xsave/msi helpers.
- **Dependencies**: `system/kvm.h`; under `CONFIG_KVM`, `linux/kvm.h`.
- **Integration role**: shared interface used across x86 target code to access KVM-specific services.
- **Risks**: macro semantics depend on split irqchip assumptions; interface growth can cause compile-time coupling across many translation units.
- **Study notes**: use this as quick map of exported symbols implemented in `kvm.c` and related files.

## [sources/virtualization-containers/qemu/target/i386/kvm/meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/i386/kvm/meson.build)
- **Purpose**: build wiring for x86 KVM-related source sets.
- **Important symbols/config**: conditional inclusion by `CONFIG_KVM`, `CONFIG_HYPERV`, `CONFIG_XEN_EMU`, `CONFIG_TDX`.
- **Dependencies**: Meson source sets `i386_kvm_ss`, `i386_system_ss`.
- **Integration role**: selects real vs stub implementations (`hyperv.c` vs `hyperv-stub.c`; `tdx.c` vs `tdx-stub.c`) and controls feature-compiled surface.
- **Risks**: config mismatch can silently swap in stubs, altering runtime behavior without source changes.
- **Study notes**: always correlate runtime behavior with build config, especially Hyper-V/TDX/Xen code paths.

