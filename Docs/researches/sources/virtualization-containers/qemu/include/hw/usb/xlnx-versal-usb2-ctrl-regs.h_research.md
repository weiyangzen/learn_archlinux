# Research: sources/virtualization-containers/qemu/include/hw/usb/xlnx-versal-usb2-ctrl-regs.h

Source group: `group-036427-5d3c3373b72a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/usb/chipidea.h`
- **Purpose:** Declares the QOM type/state for a ChipIdea USB controller model built on EHCI sysbus infrastructure.
- **Important symbols/config:** `struct ChipideaState` embeds `EHCISysBusState` and has `MemoryRegion iomem[3]`; type name `TYPE_CHIPIDEA` (`"usb-chipidea"`); `OBJECT_DECLARE_SIMPLE_TYPE`.
- **Dependencies:** `hw/usb/hcd-ehci.h`, `qom/object.h`.
- **Integration role:** Thin device declaration header; implementation likely reuses EHCI behavior and exposes multiple MMIO windows.
- **Risks:** Only structure-level contract is present; correctness depends on matching `iomem[3]` mapping semantics in the `.c` model.
- **Study notes:** Trace where `TYPE_CHIPIDEA` is instantiated and how the 3 regions are assigned.

## `sources/virtualization-containers/qemu/include/hw/usb/dwc2-regs.h`
- **Purpose:** Canonical register/bitfield map for Synopsys DWC2 OTG controller (host + device + OTG + DMA descriptor formats).
- **Important symbols/config:** Large macro set for global/device/host registers, mask/shift helpers, FIFO sizing, endpoint/channel controls, DMA descriptor structs/flags (`struct dwc2_dma_desc`, `HOST_DMA_*`, `DEV_DMA_*`), descriptor limits (`MAX_DMA_DESC_NUM_*`).
- **Dependencies:** Requires bit helpers/macros like `BIT`, `GENMASK`, fixed-width ints, and `QEMU_PACKED` from including context.
- **Integration role:** Shared constants header consumed by DWC2 emulation logic; defines hardware contract for register decode/encode and DMA path.
- **Risks:** High macro density and aliasing (same bit used with context-specific names) can cause misuse; drift risk versus upstream Linux definitions despite imported origin note.
- **Study notes:** Validate all users apply `_MASK/_SHIFT` consistently and distinguish host/device interpretation paths.

## `sources/virtualization-containers/qemu/include/hw/usb/ehci-regs.h`
- **Purpose:** Defines EHCI capability/operational register offsets and bit masks.
- **Important symbols/config:** `CAPLENGTH`, `HCSPARAMS`, `USBCMD_*`, `USBSTS_*`, `PORTSC_*`, RO/RWC masks (`USBSTS_RO_MASK`, `PORTSC_RO_MASK`, `PORTSC_RWC_MASK`), list address mask `ASYNCLISTADDR_MASK`.
- **Dependencies:** Standalone macro header, consumed by EHCI controller code.
- **Integration role:** Core register ABI for QEMU EHCI emulation and guest-visible behavior.
- **Risks:** Incorrect RO/RWC mask handling causes guest driver incompatibility; comments indicate spec-coupled semantics.
- **Study notes:** Cross-check write-path masking in EHCI implementation against these constants.

## `sources/virtualization-containers/qemu/include/hw/usb/hcd-dwc3.h`
- **Purpose:** Declares QEMU’s DWC3 host-controller wrapper object.
- **Important symbols/config:** `USBDWC3` struct with `SysBusDevice`, `MemoryRegion iomem`, embedded `XHCISysbusState`, register storage arrays (`regs`, `regs_info`), config block (`mode`, `dwc_usb3_user`), `USB_DWC3_R_MAX`, `DWC3_SIZE`.
- **Dependencies:** `hw/core/register.h`, `hw/usb/hcd-xhci.h`, `hw/usb/hcd-xhci-sysbus.h`.
- **Integration role:** Bridges DWC3-specific register model/config to xHCI backend functionality on sysbus.
- **Risks:** Register-array bounds tied to `USB_DWC3_R_MAX`; mismatch with decode table can create out-of-range or unimplemented register behavior.
- **Study notes:** Inspect implementation for how DWC3 registers proxy/control `sysbus_xhci`.

## `sources/virtualization-containers/qemu/include/hw/usb/hid.h`
- **Purpose:** Minimal HID protocol constants for requests and descriptor types.
- **Important symbols/config:** `HID_GET_REPORT`, `HID_SET_PROTOCOL`, `USB_DT_HID`, `USB_DT_REPORT`, `USB_DT_PHY`.
- **Dependencies:** None in this header.
- **Integration role:** Shared constants for USB HID device/control request handling.
- **Risks:** Encoded request constants combine direction/type/recipient with request value; call sites must use the same encoding convention.
- **Study notes:** Check HID device handlers for direct comparisons against these 16-bit request codes.

## `sources/virtualization-containers/qemu/include/hw/usb/imx-usb-phy.h`
- **Purpose:** Declares i.MX USB PHY sysbus model state and register index enum.
- **Important symbols/config:** `enum IMXUsbPhyRegisters` (including SET/CLR/TOG shadow registers), `USBPHY_CTRL_SFTRST`, `struct IMXUSBPHYState` with `usbphy[USBPHY_MAX]`, type `TYPE_IMX_USBPHY`.
- **Dependencies:** `hw/core/sysbus.h`, `qemu/bitops.h`, `qom/object.h`.
- **Integration role:** Emulates PHY control/status block used by i.MX USB controller models.
- **Risks:** Enum uses explicit holes (`USBPHY_DEBUG = 0x14`, `USBPHY_DEBUG1 = 0x1c`); array indexing logic must match sparse hardware offsets.
- **Study notes:** Verify MMIO read/write code maps byte offsets to enum indices correctly.

## `sources/virtualization-containers/qemu/include/hw/usb/msd.h`
- **Purpose:** Defines USB Mass Storage device state and SCSI/USB callback interface.
- **Important symbols/config:** BOT state machine enum (`USB_MSDM_CBW`, `DATAOUT`, `DATAIN`, `CSW`), packed CSW struct, `MSDState` fields for SCSI request/bus, async packet pointer, block config, reset flags, exported callbacks (`usb_msd_transfer_data`, `usb_msd_command_complete`, etc.).
- **Dependencies:** `hw/usb/usb.h`, `hw/scsi/scsi.h`.
- **Integration role:** USB Bulk-Only Transport frontend over QEMU SCSI backend and block layer.
- **Risks:** Async completion/cancel path complexity (`req` + `packet` lifetimes); state machine desync can corrupt residue/status reporting.
- **Study notes:** Follow callback flow between SCSI completion and USB packet completion; confirm reset handling (`needs_reset`, `usb_msd_handle_reset`).

## `sources/virtualization-containers/qemu/include/hw/usb/uhci-regs.h`
- **Purpose:** UHCI register offsets and transfer descriptor/port bit definitions.
- **Important symbols/config:** `UHCI_USB*` offsets, command/status bits (`UHCI_CMD_*`, `UHCI_STS_*`), TD status bits (`TD_CTRL_*`), port flags and masks (`UHCI_PORT_*`, `UHCI_PORT_READ_ONLY`, `UHCI_PORT_WRITE_CLEAR`).
- **Dependencies:** Standalone macro header.
- **Integration role:** Hardware interface constants for UHCI emulation and guest interaction.
- **Risks:** Port RW semantics are mask-driven; wrong clear behavior for change bits (`CSC`, `ENC`) is a common compatibility failure point.
- **Study notes:** Audit UHCI port write handler against `READ_ONLY` and `WRITE_CLEAR` masks.

## `sources/virtualization-containers/qemu/include/hw/usb/usb.h`
- **Purpose:** Core QEMU USB framework API: device model contracts, packet lifecycle, bus/port abstractions, descriptor constants.
- **Important symbols/config:** USB protocol constants (tokens, requests, descriptor/class IDs), status codes (`USB_RET_*`), core structs (`USBDevice`, `USBEndpoint`, `USBPacket`, `USBBus`), class/ops vtables (`USBDeviceClass`, `USBPortOps`, `USBBusOps`), endpoint/device helper APIs, VMState macro support.
- **Dependencies:** Memory/QOM/qdev/qapi/iov/queue infrastructure headers.
- **Integration role:** Central interface between all HCDs (UHCI/EHCI/xHCI/etc.) and USB function devices (HID, storage, hub, passthrough).
- **Risks:** Multiple coupled state machines (device state, setup state, packet state, endpoint queueing); incorrect async/cancel handling can leak or mis-complete packets. Fixed-size buffers (`data_buf[4096]`) and endpoint/interface maxima are hard limits.
- **Study notes:** Map packet state transitions (`usb_packet_*`) and class callbacks to understand completion ownership and queue flushing semantics.

## `sources/virtualization-containers/qemu/include/hw/usb/xhci.h`
- **Purpose:** Public xHCI type names, core limits, and AML helper declaration.
- **Important symbols/config:** Type strings (`TYPE_XHCI`, `TYPE_NEC_XHCI`, `TYPE_QEMU_XHCI`, `TYPE_XHCI_SYSBUS`), limits (`XHCI_MAXPORTS_*`, `XHCI_MAXSLOTS`, `XHCI_MAXINTRS`), MMIO length `XHCI_LEN_REGS`, `xhci_sysbus_build_aml(...)`.
- **Dependencies:** `Aml` type from ACPI/AML headers via includers.
- **Integration role:** Shared contract across xHCI implementations and board/ACPI integration.
- **Risks:** Hard-coded resource ceilings affect emulated topology scale; AML helper must stay consistent with actual MMIO/IRQ wiring.
- **Study notes:** Check board files invoking `xhci_sysbus_build_aml` for matching address/IRQ parameters.

## `sources/virtualization-containers/qemu/include/hw/usb/xlnx-usb-subsystem.h`
- **Purpose:** Declares composite Xilinx Versal USB2 subsystem model.
- **Important symbols/config:** `VersalUsb2` contains two `MemoryRegion`s (`dwc3_mr`, `usb2Ctrl_mr`), embedded `VersalUsb2CtrlRegs` and `USBDWC3`, type `TYPE_XILINX_VERSAL_USB2`.
- **Dependencies:** `hw/core/register.h`, `hw/core/sysbus.h`, `hw/usb/xlnx-versal-usb2-ctrl-regs.h`, `hw/usb/hcd-dwc3.h`.
- **Integration role:** SoC-level container wiring control-register block with DWC3 host core.
- **Risks:** Composition model depends on correct child init/order and MMIO subdivision; integration bugs likely appear as register visibility or IRQ routing issues.
- **Study notes:** Inspect realize/reset paths to see how control regs influence DWC3 behavior.

## `sources/virtualization-containers/qemu/include/hw/usb/xlnx-versal-usb2-ctrl-regs.h`
- **Purpose:** Declares Versal USB2 control/status register block device model.
- **Important symbols/config:** `VersalUsb2CtrlRegs` with `iomem`, interrupt line `irq_ir`, raw register array `regs[USB2_REGS_R_MAX]`, per-register metadata `regs_info`; type `TYPE_XILINX_VERSAL_USB2_CTRL_REGS`; range constant `USB2_REGS_R_MAX`.
- **Dependencies:** `hw/core/register.h`, `hw/core/sysbus.h`.
- **Integration role:** Front-end control block used by the larger Versal USB subsystem model.
- **Risks:** `USB2_REGS_R_MAX` derived formula (`(0x78 / 4) + 1`) is sensitive to spec/register-map updates; stale size causes decode gaps or overrun risk.
- **Study notes:** Compare `regs_info` table coverage to `USB2_REGS_R_MAX` and guest-visible register map.

