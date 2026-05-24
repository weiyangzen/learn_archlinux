# Research: sources/virtualization-containers/qemu/include/hw/xen/interface/arch-x86/cpuid.h

Source group: `group-036434-e0865e269b17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/xen/interface/arch-x86/cpuid.h`
- **Purpose**: Defines Xen-specific CPUID leaf layout for x86 guests so software can detect Xen, query version/features, and discover timing/HVM/PV parameters.
- **Important symbols/config**:
  - Leaf base/macros: `XEN_CPUID_FIRST_LEAF`, `XEN_CPUID_LEAF(i)`.
  - Xen signature constants: `XEN_CPUID_SIGNATURE_EBX/ECX/EDX` (`"XenVMMXenVMM"` split across regs).
  - Feature bits: `XEN_CPUID_FEAT1_MMU_PT_UPDATE_PRESERVE_AD`, HVM flags such as `XEN_HVM_CPUID_APIC_ACCESS_VIRT`, `..._X2APIC_VIRT`, `..._VCPU_ID_PRESENT`, `..._DOMID_PRESENT`, `..._UPCALL_VECTOR`.
  - PV param mask: `XEN_CPUID_MACHINE_ADDRESS_WIDTH_MASK`.
  - Bound marker: `XEN_CPUID_MAX_NUM_LEAVES`.
- **Dependencies**: Consumer code must issue CPUID with Xen leaf/subleaf conventions and parse register contracts exactly; tied to Xen hypervisor behavior and x86 CPUID ABI.
- **Integration role**: Used by guest kernels/tooling/emulators (QEMU Xen paths) to gate feature enablement (APIC virtualization, TSC handling, IOMMU mapping assumptions, per-vCPU upcalls).
- **Risks**:
  - Confusing “leaf numbers” vs absolute CPUID values (`0x40000xNN` description style can be misread).
  - Feature-bit drift if host/hypervisor and guest header versions diverge.
  - Incorrect handling of subleafed leaf 4/5/6 causes timing or identity bugs.
- **Study notes**: Read alongside Xen CPUID handling implementation and callers that probe these flags to confirm fallback paths when bits are absent.

---

### `sources/virtualization-containers/qemu/include/hw/xen/interface/arch-x86/xen-x86_32.h`
- **Purpose**: 32-bit Xen guest ABI header: hypercall calling convention, segment selectors, virtual layout constants, register-frame structures, and arch-specific helpers.
- **Important symbols/config**:
  - Hypercall ABI: args in `%ebx/%ecx/%edx/%esi/%edi/%ebp`, return `%eax`, `hypercall_page + nr*32`.
  - Segment selectors: `FLAT_RING{1,3}_{CS,DS,SS}` aliases for kernel/user.
  - Virtual regions: `HYPERVISOR_VIRT_START_*`, `MACH2PHYS_VIRT_*`, `MACH2PHYS_NR_ENTRIES`, `machine_to_phys_mapping`.
  - Guest-handle compatibility machinery (`___DEFINE_XEN_GUEST_HANDLE`, `set_xen_guest_handle_raw`, aligned 64-bit union form).
  - `struct cpu_user_regs`, `struct arch_vcpu_info`, `struct xen_callback`.
  - CR3 packing helpers: `xen_pfn_to_cr3`, `xen_cr3_to_pfn` (32-bit folded format).
- **Dependencies**: Depends on shared Xen macros/types (`DEFINE_XEN_GUEST_HANDLE`, `xen_mk_ulong`, fixed-width ints) from parent interface headers.
- **Integration role**: Defines memory/register contract for PV/HVM context transfer, trap/upcall handling, and machine-to-phys translation on i386 Xen guests.
- **Risks**:
  - ABI fragility from anonymous union/register-name macro variants across build modes (`__XEN__`, `__XEN_TOOLS__`, compat headers).
  - Non-PAE constants marked obsolete; accidental use can break modern guests.
  - CR3 fold/unfold misuse can corrupt page-table root interpretation.
- **Study notes**: Verify struct packing/offset expectations in any code that serializes `cpu_user_regs` or `vcpu` context across toolstack/hypervisor boundaries.

---

### `sources/virtualization-containers/qemu/include/hw/xen/interface/arch-x86/xen-x86_64.h`
- **Purpose**: 64-bit Xen guest ABI counterpart: hypercall conventions, segment definitions, virt address ranges, iret context semantics, register frame layout, and helpers.
- **Important symbols/config**:
  - Hypercall ABI: `%rdi/%rsi/%rdx/%r10/%r8/%r9` in, `%rax` out.
  - Segment constants for 32/64 selectors (`FLAT_RING3_*`, kernel/user aliases).
  - Virtual regions: `__HYPERVISOR_VIRT_{START,END}`, `__MACH2PHYS_VIRT_{START,END}`, `MACH2PHYS_NR_ENTRIES`.
  - Segment-base hypercall selector IDs: `SEGBASE_FS`, `SEGBASE_GS_USER`, `SEGBASE_GS_KERNEL`, `SEGBASE_GS_USER_SEL`.
  - `VGCF_in_syscall` flag semantics for `HYPERVISOR_iret`.
  - `struct iret_context`, `struct cpu_user_regs`, `arch_vcpu_info_t`, `xen_callback_t`.
  - CR3 helpers are simple shift: `xen_pfn_to_cr3`, `xen_cr3_to_pfn`.
- **Dependencies**: Same Xen base headers/macros and compiler-conditional register declaration logic (`__XEN__`, `__XEN_TOOLS__`, GCC/ANSI branches).
- **Integration role**: Core x86_64 ABI contract for guest state save/restore and return path behavior (`iret` vs syscall context), used by kernel/hypervisor/toolstack interop.
- **Risks**:
  - Register-struct field naming changes by macro path can break nonconforming consumers.
  - Misinterpreting `VGCF_in_syscall` stack layout leads to bad return frames.
  - `machine_to_phys_mapping` aliasing to hypervisor start region requires careful address-model assumptions.
- **Study notes**: Cross-check with actual hypercall wrappers and context-switch code paths to ensure stack/register expectations match this exact struct layout.

---

### `sources/virtualization-containers/qemu/include/hw/xen/interface/arch-x86/xen.h`
- **Purpose**: Top-level x86 Xen guest interface glue: guest-handle abstractions, arch dispatch to 32/64 headers, trap/context/shared-info structures, domain config flags, CPUID/MSR serialization types, and misc x86 Xen constants.
- **Important symbols/config**:
  - Guest-handle API: `DEFINE_XEN_GUEST_HANDLE`, `XEN_GUEST_HANDLE(_PARAM)`, `set_xen_guest_handle`.
  - Includes `xen-x86_32.h` or `xen-x86_64.h` by arch.
  - Reserved GDT region constants: `FIRST_RESERVED_GDT_*`.
  - Trap API helpers/macros and `struct trap_info`.
  - Major context struct: `struct vcpu_guest_context` with `VGCF_*` flags, `user_regs`, trap table, GDT/LDT/CR/DR, callbacks, vm assist, and x86_64 FS/GS bases.
  - Shared mapping metadata: `struct arch_shared_info` with p2m roots/generation protocol.
  - Toolstack/domain config: `struct xen_arch_domainconfig`, `XEN_X86_EMU_*`, `XEN_X86_MSR_RELAXED`, `XEN_X86_MISC_FLAGS_MAX`.
  - Serialized CPU feature data: `xen_cpuid_leaf_t`, `xen_msr_entry_t`.
  - Emulation prefix helpers: `XEN_EMULATE_PREFIX`, `XEN_CPUID`; debug I/O port `XEN_HVM_DEBUGCONS_IOPORT`.
- **Dependencies**: Relies on `../xen.h` for base interface versioning/types and on arch-specific headers for register/ABI definitions.
- **Integration role**: Central ABI surface for Xen x86 guests and tools; many hypercalls and context-management interfaces are documented/typed here.
- **Risks**:
  - Heavy conditional compilation (`__i386__`, `__x86_64__`, `__XEN__`, `__ASSEMBLY__`) can silently change ABI-visible layouts.
  - Comments describe asymmetric HVM context behavior; callers assuming full round-trip state may be wrong.
  - p2m generation protocol requires atomicity/order discipline; readers can observe inconsistent mappings if protocol ignored.
  - Odd tokens like `__DeFiNe__`/`__UnDeF__` are easy to mishandle if preprocessed outside intended Xen tooling context.
- **Study notes**: Treat this as ABI contract documentation first, implementation second; validate any consumer code against exact flag meanings and per-arch callback field differences.

