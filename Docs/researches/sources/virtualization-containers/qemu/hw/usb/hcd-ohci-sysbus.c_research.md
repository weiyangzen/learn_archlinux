# Research: sources/virtualization-containers/qemu/hw/usb/hcd-ohci-sysbus.c

Source group: `group-036339-5c9192f5c24f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/usb/hcd-dwc2.c`
- **Purpose:** Full QEMU emulation of Synopsys DWC2 in host mode: MMIO register model, channel execution, DMA transfers, root-port events, timers/SOF, IRQ routing, reset/realize, and migration state.
- **Important symbols/config:** `dwc2_handle_packet()`, `dwc2_enable_chan()`, `dwc2_work_bh()`, `dwc2_frame_boundary()`, register dispatch via `dwc2_hsotg_read/write`, IRQ flow via `dwc2_update_irq()/dwc2_raise_*`, `usb_version` property, `DWC2_NB_CHAN=8`, `DWC2_MAX_XFER_SIZE=65536`.
- **Dependencies:** QEMU USB core (`USBPacket`, `usb_handle_packet`, `usb_ep_get`), DMA API (`dma_memory_read/write`), timers/BH (`timer_new_ns`, `qemu_bh_*`), VM migration (`vmstate_*`), register bits from `dwc2-regs.h`.
- **Integration role:** SysBus device (`TYPE_DWC2_USB`) exposing 0x11000 MMIO with host core + FIFO windows; connects to a DMA memory region (`dma-mr` link), raises one IRQ, and registers one root port.
- **Risks/limitations:** Many TODO/UNIMP paths (FIFO slave mode, multiple reset/flush behaviors), gadget-mode register ranges are stubbed, static `oldlevel` in `dwc2_update_irq` is function-static (non-instance-safe pattern), and a deliberate transfer “small packet” hack for networking can diverge from hardware behavior.
- **Study notes:** Follow execution chain `HCCHAR.CHENA write -> dwc2_enable_chan -> dwc2_handle_packet`; then map interrupt semantics through `HCINT/HCINTMSK -> HAINT -> GINTSTS_HCHINT`. Read reset defaults to understand guest-visible capabilities.

### `sources/virtualization-containers/qemu/hw/usb/hcd-dwc2.h`
- **Purpose:** State/type definitions for DWC2 host emulation.
- **Important symbols/config:** `DWC2State`, `DWC2Packet`, register unions (`glbreg`, `hreg0`, etc.), per-channel register indexing macros (`hcchar`, `hctsiz`, `hcdma`), `DWC2_MMIO_SIZE`, `DWC2_HFIFO_SIZE`, async state enum.
- **Dependencies:** SysBus/QOM, USB core, DMA/address space, timers/IRQ.
- **Integration role:** Shared contract between device implementation and migration code; exposes layout-compatible register arrays + named fields.
- **Risks/limitations:** Hardcoded channel count (`8`) and transfer buffer per channel can constrain scale/behavior; FIFO region marked TODO for real slave-mode support.
- **Study notes:** Use this header as the register/state map when reading all DWC2 read/write handlers and VMState fields.

### `sources/virtualization-containers/qemu/hw/usb/hcd-dwc3.c`
- **Purpose:** DWC3 wrapper model for global register space plus embedded xHCI sysbus child; mostly register-framework scaffolding rather than full DWC3 behavior.
- **Important symbols/config:** Massive `REG32/FIELD` definitions, `usb_dwc3_regs_info[]` (reset/RO/W1C/unimp policy), `reset_csr()`, `usb_dwc3_gctl_postw()` (core soft reset hook), `DWC3_GLOBAL_OFFSET=0xC100`, `HOST_MODE=1`.
- **Dependencies:** QEMU register framework (`register_init_block32`, `register_read/write_memory`), xHCI sysbus device (`TYPE_XHCI_SYSBUS`), VMState/QOM.
- **Integration role:** Presents DWC3 global regs at offset in parent MMIO and delegates actual host-controller operation to child xHCI.
- **Risks/limitations:** Large unimplemented surface (`.unimp = 0xffffffff` for many regs), event/external FIFO/PHY semantics mostly absent, behavior is enough for software probing/reset paths but not complete controller fidelity.
- **Study notes:** Read as “front-end compatibility shell around xHCI”; focus on which regs are writable/effective vs decorative.

### `sources/virtualization-containers/qemu/hw/usb/hcd-ehci-pci.c`
- **Purpose:** PCI transport binding for EHCI core.
- **Important symbols/config:** `usb_ehci_pci_realize()`, PCI config-space initialization (`USB_SBRN`, legacy fields), BAR0 MMIO registration, IRQ allocation, busmaster-sensitive DMA address-space switching in `usb_ehci_pci_write_config()`.
- **Dependencies:** EHCI core APIs (`usb_ehci_init/realize/unrealize/reset`), PCI subsystem, VMState with embedded `EHCIState`.
- **Integration role:** Exposes multiple EHCI PCI variants (`usb-ehci`, `ich9-usb-ehci1/2`) with vendor/device/revision overrides and optional companion-mode behavior.
- **Risks/limitations:** Legacy capability fields are minimally modeled; DMA behavior depends on PCI master bit and falls back to system memory when disabled.
- **Study notes:** Useful for machine-model wiring and migration identity, not schedule logic.

### `sources/virtualization-containers/qemu/hw/usb/hcd-ehci-sysbus.c`
- **Purpose:** SysBus transport binding and SoC-specific EHCI layout variants.
- **Important symbols/config:** `SysBusEHCIClass` offsets (`capsbase/opregbase/portscbase/portnr`), `usb_ehci_sysbus_realize/reset`, variant class initializers (`exynos`, `tegra2`, `npcm7xx`, `fusbh200`, etc.), `companion-enable` property.
- **Dependencies:** EHCI core, SysBus framework, VMState.
- **Integration role:** Adapts one EHCI core to many MMIO register maps and port-count expectations across SoCs.
- **Risks/limitations:** Vendor extension block for FUSBH200 is minimal/stub-like; correctness depends on per-SoC offset choices matching guest drivers.
- **Study notes:** Start here when debugging board-specific EHCI register-offset mismatches.

### `sources/virtualization-containers/qemu/hw/usb/hcd-ehci.c`
- **Purpose:** Main EHCI controller implementation: schedule engine (async/periodic), queue/qTD/iTD processing, root-hub port model, MMIO/IRQ, timers, migration hooks.
- **Important symbols/config:** State machine enums (`EST_*`), queue/packet lifecycle (`ehci_alloc_queue`, `ehci_execute`, `ehci_state_*`), frame cadence (`UFRAME_TIMER_NS`), interrupt throttling (`usbsts_pending`, ITC), companion handoff (`PORTSC_POWNER`), queue GC (`ehci_queues_rip_*`).
- **Dependencies:** USB core, DMA read/write helpers, QEMU timers/BH/runstate, EHCI register constants (`ehci-regs.h`), VM migration.
- **Integration role:** Shared core consumed by both PCI and sysbus front-ends; exports init/realize/unrealize/reset/finalize.
- **Risks/limitations:** Some spec areas intentionally incomplete (e.g., FSTN handling, split transaction limits), guest misbehavior paths can trigger controller reset, and complexity around async completion + migration is high-risk for regressions.
- **Study notes:** Best reading path is MMIO writes (`USBCMD/PORTSC`) -> scheduler entry (`ehci_work_bh`) -> `ehci_advance_*_state` -> `ehci_execute_complete`.

### `sources/virtualization-containers/qemu/hw/usb/hcd-ehci.h`
- **Purpose:** EHCI core public types, register-bit definitions, queue/packet/controller state structures, and device-type declarations.
- **Important symbols/config:** Descriptor structs (`EHCIqh`, `EHCIqtd`, `EHCIitd`, `EHCIsitd`), `EHCIState` fields for schedules/ports/IRQ/memory, limits (`EHCI_PORTS=6`), common property macro `DEFINE_EHCI_COMMON_PROPERTIES`.
- **Dependencies:** USB, DMA, PCI, SysBus types.
- **Integration role:** ABI-like internal contract between EHCI core and transport wrappers; source of bitfield constants used throughout engine code.
- **Risks/limitations:** Dense bitfield macros make semantic mistakes easy; port maximum fixed at compile-time.
- **Study notes:** Keep this open while stepping through `hcd-ehci.c`; almost every token/state mutation maps directly to these masks.

### `sources/virtualization-containers/qemu/hw/usb/hcd-ohci-pci.c`
- **Purpose:** PCI transport for OHCI core with Apple-like PCI identity.
- **Important symbols/config:** `usb_ohci_realize_pci()`, `ohci_pci_die()` (also sets PCI parity error), properties `masterbus/num-ports/firstport`, BAR0 MMIO, IRQ allocation, migration state embedding PCI + OHCI core.
- **Dependencies:** OHCI core (`usb_ohci_init`, `ohci_hard_reset`, `ohci_bus_stop`, etc.), PCI framework.
- **Integration role:** Makes OHCI available as conventional PCI function (`TYPE_PCI_OHCI`), optionally as companion to a master USB bus.
- **Risks/limitations:** Exit path manually cancels async state and frees timer; any lifecycle mismatch with core can leak behavior/state.
- **Study notes:** Transport glue is small; most behavior is in `hcd-ohci.c`.

### `sources/virtualization-containers/qemu/hw/usb/hcd-ohci-sysbus.c`
- **Purpose:** SysBus wrapper for OHCI core.
- **Important symbols/config:** `ohci_sysbus_realize/reset`, properties `masterbus`, `num-ports`, `firstport`, `dma-offset`.
- **Dependencies:** OHCI core + SysBus APIs.
- **Integration role:** Board-level OHCI instantiation with configurable local DMA offset and optional companion-bus registration.
- **Risks/limitations:** Behavior fidelity depends on core; wrapper itself is thin.
- **Study notes:** Primary value is machine wiring and DMA-offset adaptation.

### `sources/virtualization-containers/qemu/hw/usb/hcd-ohci.c`
- **Purpose:** Main OHCI controller emulation: root hub, endpoint/transfer descriptor walking, frame-timer engine, MMIO register implementation, IRQ handling, async packet completion, migration.
- **Important symbols/config:** Descriptor structs (`ohci_ed`, `ohci_td`, `ohci_iso_td`, `ohci_hcca`), service paths (`ohci_service_td`, `ohci_service_iso_td`, `ohci_service_ed_list`), frame loop (`ohci_frame_boundary`), control transitions (`ohci_set_ctl`), MMIO handlers (`ohci_mem_read/write`).
- **Dependencies:** USB core and DMA APIs, timer API, tracing, shared `hcd-ohci.h`.
- **Integration role:** Reusable OHCI core used by PCI and sysbus wrappers; handles both standalone and companion-bus modes.
- **Risks/limitations:** File header lists known TODOs (iso bandwidth allocation completeness, timer optimization, USB-boot BIOS work); async model allows only one active packet per controller, reducing concurrency fidelity.
- **Study notes:** Key debug axis is TD retirement/writethrough (`done` queue, `done_count`, HCCA writeback) and root-hub port status transitions.

### `sources/virtualization-containers/qemu/hw/usb/hcd-ohci.h`
- **Purpose:** OHCI core state/type declarations and external API.
- **Important symbols/config:** `OHCIState`, `OHCIPort`, `OHCI_MAX_PORTS=15`, sysbus wrapper struct (`OHCISysBusState`), exported control functions (`usb_ohci_init`, `ohci_hard_reset`, `ohci_bus_stop`, etc.).
- **Dependencies:** SysBus, USB, DMA, QOM.
- **Integration role:** Shared interface used by OHCI core and both transport wrappers.
- **Risks/limitations:** State struct is large and mutable; cross-file invariants (async fields, root-hub fields, timer state) are implicit rather than strongly encapsulated.
- **Study notes:** Treat as field index for reading/writing behavior in `hcd-ohci.c` and migration coverage.

