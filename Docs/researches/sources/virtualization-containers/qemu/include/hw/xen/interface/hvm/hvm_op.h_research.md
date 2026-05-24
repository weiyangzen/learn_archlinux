# Research: sources/virtualization-containers/qemu/include/hw/xen/interface/hvm/hvm_op.h

Source group: `group-036435-9ac115ad7f96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/hvm/hvm_op.h`

**Purpose**
- Defines Xen HVM hypercall operation IDs (`HVMOP_*`) and ABI payload structs used by guests/toolstack/device model to issue HVM operations.
- Serves as a stable public interface layer with version/arch conditionals for compatibility.

**Important symbols/configuration**
- Core param ops: `HVMOP_set_param`, `HVMOP_get_param`, `struct xen_hvm_param`.
- Memory/TLB/time/trace ops: `HVMOP_flush_tlbs`, `HVMOP_get_time`, `HVMOP_xentrace`, `HVMOP_get_mem_type`.
- `hvmmem_type_t` encodes page handling modes (`HVMMEM_ram_rw`, `HVMMEM_ram_ro`, `HVMMEM_mmio_dm`, `HVMMEM_ioreq_server`, versioned `HVMMEM_unused/mmio_write_dm` behavior).
- AltP2M multiplexed interface: `HVMOP_altp2m`, `HVMOP_ALTP2M_INTERFACE_VERSION`, `struct xen_hvm_altp2m_op` with command IDs `HVMOP_altp2m_*` and union payloads.
- x86-only event channel vector config: `HVMOP_set_evtchn_upcall_vector`.
- Backward-compat blocks gated by `__XEN_INTERFACE_VERSION__` and tools-only blocks gated by `__XEN__ || __XEN_TOOLS__`.

**Dependencies**
- Includes `../xen.h`, `../trace.h`, `../event_channel.h`.
- Uses Xen ABI types/macros: `domid_t`, `XEN_GUEST_HANDLE`, `DEFINE_XEN_GUEST_HANDLE`, `TRACE_EXTRA_MAX`.

**Integration role**
- QEMU’s Xen-facing code and Xen toolstack consume these constants/struct layouts to marshal hypercall arguments exactly.
- Header is central to cross-boundary ABI correctness (guest/tool/model ↔ hypervisor).

**Risks**
- ABI fragility: field order, padding, and width must remain exact; mismatches can break hypercalls silently.
- Version-guard pitfalls: behavior/availability changes across `__XEN_INTERFACE_VERSION__` branches.
- Architecture conditionals (`x86` vs others) can cause incorrect assumptions in portable code.
- Deprecated ops (`set/get_mem_access`) still present for compatibility; accidental use can anchor old behavior.
- AltP2M union command/payload mismatch is easy to get wrong and can produce hard-to-debug failures.

**Study notes**
- Read as a dispatch table: `op code -> struct layout -> IN/OUT semantics`.
- Track comments marking continuation fields (`opaque`), alignment pads, and “must be zero” requirements.
- Map AltP2M subcommands to their specific union member before implementing call sites.

---

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/hvm/params.h`

**Purpose**
- Defines parameter index namespace (`HVM_PARAM_*`) for `HVMOP_{set,get}_param`.
- Encodes configuration knobs for HVM domains (interrupt callback mode, timer policy, ACPI/I/O locations, Viridian features, altp2m mode, etc.).

**Important symbols/configuration**
- Callback routing: `HVM_PARAM_CALLBACK_IRQ` plus type encoding (`GSI`, `PCI_INTX`, x86 `VECTOR`, ARM `PPI`) and bitfield semantics.
- Guest convenience params: `HVM_PARAM_STORE_PFN`, `HVM_PARAM_STORE_EVTCHN`.
- x86 Viridian masking: `HVM_PARAM_VIRIDIAN`, `HVMPV_*`, `HVMPV_feature_mask`.
- Timer behavior: `HVM_PARAM_TIMER_MODE` with `HVMPTM_*` modes.
- Platform/runtime config: `HVM_PARAM_HPET_ENABLED`, `HVM_PARAM_IDENT_PT`, `HVM_PARAM_ACPI_IOPORTS_LOCATION`, ring PFNs, ioreq server PFNs/pages.
- AltP2M mode policy: `HVM_PARAM_ALTP2M` with `XEN_ALTP2M_*`.
- Capability and limits: `HVM_PARAM_MCA_CAP`, `XEN_HVM_MCA_CAP_*`, `HVM_NR_PARAMS`.
- Deprecated param IDs are explicitly listed under tools/Xen guards.

**Dependencies**
- Includes `hvm_op.h` (thus depends transitively on Xen interface base types/macros).

**Integration role**
- Provides the numeric contract both ends must share when reading/writing domain parameters.
- Used by toolstack and emulation layers to configure guest behavior without redefining per-feature interfaces.

**Risks**
- Numeric-ID misuse: wrong index can mutate unrelated behavior.
- Bitfield packing mistakes in callback and feature masks are high-impact.
- Arch-specific meanings (`VECTOR` vs `PPI`) can break cross-arch code paths.
- Deprecated params are “undefined meaning”; relying on them is unsafe.
- Parameter defaults and legacy compatibility comments imply behavior drift across Xen/QEMU versions.

**Study notes**
- Keep a quick map of “param ID -> value encoding -> arch scope”.
- Treat this file as policy surface layered on top of `hvm_op.h` transport.
- Verify call sites against comments describing valid ranges and reserved bits before setting values.

