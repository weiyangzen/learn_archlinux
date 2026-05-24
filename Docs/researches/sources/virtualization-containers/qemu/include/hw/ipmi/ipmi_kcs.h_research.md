# Research: sources/virtualization-containers/qemu/include/hw/ipmi/ipmi_kcs.h

Source group: `group-036393-66efceb6d704`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/ipmi/ipmi.h`

**Purpose**
- Core IPMI abstraction header for QEMU: defines shared constants, interface/BMC object model contracts, SDR record structs, and simulator command/response helpers.

**Important symbols / configuration**
- `MAX_IPMI_MSG_SIZE` (`300`): global payload cap used by interfaces (`BT`, `KCS`) and response buffers.
- `enum ipmi_op`: chassis/power/NMI/ACPI-overtemp operations passed through `do_hw_op`.
- Channel/medium/protocol constants (`IPMI_CHANNEL_*`) and completion codes (`IPMI_CC_*`) used for protocol-level behavior.
- NetFn constants: `IPMI_NETFN_APP`, `IPMI_NETFN_OEM`.
- SMBIOS interface type constants (`IPMI_SMBIOS_*`).
- `IPMIFwInfo`: firmware-table-facing descriptor (address space kind, IRQ source/type, protocol, revision, UUID, etc.).
- QOM type contracts:
- `TYPE_IPMI_INTERFACE`, `IPMIInterfaceClass` virtual methods (`init`, `handle_if_event`, `handle_rsp`, `get_fwinfo`, etc.).
- `TYPE_IPMI_BMC`, `IPMIBmcClass` virtual methods (`handle_reset`, `handle_command`).
- Utility APIs: `ipmi_next_uuid()`, `ipmi_bmc_find_and_link()`, `ipmi_bmc_sdr_find()`, `ipmi_bmc_gen_event()`, `ipmi_sim_register_netfn()`.
- SDR layout structs/macros: `ipmi_sdr_header`, `ipmi_sdr_compact`, `ipmi_sdr_recid`, `ipmi_sdr_length`.
- `RspBuffer` helpers (`rsp_buffer_push`, `rsp_buffer_set_error`) for bounded response assembly.

**Dependencies**
- QEMU core infra: `system/memory.h`, `hw/core/qdev.h`, `qom/object.h`.
- Depends on QOM interface/device class model and `MemoryRegion` typing.

**Integration role**
- Acts as the common contract between:
- IPMI front-end interface devices (KCS/BT/others) and
- BMC backends (simulator or real bridge).
- Provides firmware-description hooks so interface devices can contribute SMBIOS/firmware table entries.

**Risks / sharp edges**
- `rsp_buffer_set_error()` writes `buffer[2]`; callers must ensure protocol framing is already valid for that index.
- `rsp_buffer_push()` truncation sets completion code but does not stop caller logic unless caller checks.
- `IPMI_DEBUG` hard-enabled (`#define IPMI_DEBUG 1`) can produce stderr noise/perf impact if not overridden at build/preprocess level.
- Fixed-size message model (`300`) requires careful bounds handling in all producers/consumers.

**Study notes**
- Read this first when tracing IPMI flow: it defines the authoritative vtable/API boundaries.
- Follow implementations of `IPMIInterfaceClass::handle_if_event` and `IPMIBmcClass::handle_command` to map end-to-end command lifecycle.

---

## `sources/virtualization-containers/qemu/include/hw/ipmi/ipmi_bt.h`

**Purpose**
- Declares the BT (Block Transfer) IPMI interface emulation state and hooks.

**Important symbols / configuration**
- `IPMIBT` state fields:
- Backend/linkage: `IPMIBmc *bmc`, `opaque`, IRQ callbacks.
- IRQ state: `obf_irq_set`, `atn_irq_set`, `irqs_enabled`, `use_irq`.
- Buffers/cursors: `outmsg/outpos/outlen`, `inmsg/inlen`.
- BT registers: `control_reg`, `mask_reg`.
- Response correlation: `waiting_rsp`, `waiting_seq`.
- I/O mapping: `io_base`, `io_length`, `MemoryRegion io`, `size_mask`.
- Public hooks: `ipmi_bt_get_fwinfo`, `ipmi_bt_class_init`, `vmstate_IPMIBT`, `ipmi_bt_vmstate_post_load`.

**Dependencies**
- Includes shared base API via `hw/ipmi/ipmi.h`.
- Uses QEMU migration infra via `VMStateDescription` declaration (implementation elsewhere).

**Integration role**
- Concrete frontend implementing `IPMIInterfaceClass` behavior for BT transport.
- Bridges guest I/O register interactions to BMC command/response exchange while maintaining migration-serializable state.

**Risks / sharp edges**
- Multiple booleans for IRQ and wake behavior imply state-machine sensitivity; post-load repair hook (`ipmi_bt_vmstate_post_load`) is critical.
- Dual message buffers and sequence tracking (`waiting_rsp`/`waiting_seq`) can desync if event ordering is wrong.

**Study notes**
- Pair this header with BT implementation source and migration vmstate definitions to understand replay/resume correctness.
- Compare with KCS header to isolate transport-specific vs shared logic.

---

## `sources/virtualization-containers/qemu/include/hw/ipmi/ipmi_kcs.h`

**Purpose**
- Declares the KCS (Keyboard Controller Style) IPMI interface emulation state and hooks.

**Important symbols / configuration**
- `IPMIKCS` state fields:
- Backend/linkage: `IPMIBmc *bmc`, `opaque`, IRQ callbacks.
- IRQ flags: `obf_irq_set`, `atn_irq_set`, `irqs_enabled`, `use_irq`.
- Buffers/cursors: `outmsg/outpos/outlen`, `inmsg/inlen`, plus `write_end`.
- KCS registers/state: `status_reg`, `data_out_reg`, `data_in_reg` (`-1` sentinel), `cmd_reg`.
- Response correlation: `waiting_rsp`.
- I/O mapping: `io_base`, `io_length`, `MemoryRegion io`, `size_mask`.
- Public hooks: `ipmi_kcs_get_fwinfo`, `ipmi_kcs_class_init`, `vmstate_IPMIKCS`, `ipmi_kcs_vmstate_post_load`.

**Dependencies**
- Includes `hw/ipmi/ipmi.h`; inherits same QEMU object/model and memory-region ecosystem.
- Migration touchpoint through `VMStateDescription` extern.

**Integration role**
- Concrete frontend for KCS transport; expected to plug into generic IPMI interface class and route guest register protocol to `IPMIBmc`.

**Risks / sharp edges**
- Sentinel-based register semantics (`data_in_reg == -1`) require careful signed handling and migration restore consistency.
- `write_end` and command/data register split indicate strict protocol phase tracking; easy place for guest-visible regressions.
- As with BT, migration correctness depends on post-load normalization.

**Study notes**
- Focus on KCS state transitions around command/write/read phases in implementation.
- Validate how `status_reg` and IRQ flags are synchronized during reset, command completion, and migration restore.

