# Research: sources/virtualization-containers/qemu/hw/usb/hcd-xhci-sysbus.h

Source group: `group-036340-667625b80e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/usb/hcd-uhci.c`
- **Purpose:** Full UHCI host controller emulation (PCI USB 1.1), including MMIO register behavior, frame scheduler, TD/QH traversal, async USB packet execution, IRQ generation, reset, and migration state.
- **Important symbols/config:** `UHCIAsync`, `UHCIQueue`, `UHCI_TD`, `UHCI_QH`; scheduler limits `FRAME_MAX_LOOPS`, `QH_VALID`, `MAX_FRAMES_PER_TICK`; completion/result state machine via `TD_RESULT_*`; device properties `bandwidth`, `maxframes`, `masterbus`, `firstport`.
- **Dependencies:** USB core APIs (`usb_handle_packet`, endpoint queue flush/stop), PCI DMA (`pci_dma_read/write`), timers/BH, QOM type system, vmstate migration, tracepoints.
- **Integration role:** Core UHCI backend shared by multiple PCI IDs (PIIX3/4 and ICH9 variants), with companion-mode registration support and standalone bus creation.
- **Risks:** Guest-controlled link structures are fragile; code mitigates with loop limits and QH loop DB, but reuse/race cases can still force queue teardown; async completion ordering is complex (`completions_only`, deferred interrupts), so migration/timing regressions are a common risk.
- **Study notes:** Track control flow through `uhci_process_frame()` + `uhci_handle_td()` first; then inspect async lifecycle (`alloc/link/complete/cancel`) and port/register semantics (`uhci_port_write/read`).

## `sources/virtualization-containers/qemu/hw/usb/hcd-uhci.h`
- **Purpose:** Public UHCI type/state definitions shared by UHCI implementation and PCI wrappers.
- **Important symbols/config:** `UHCIState` (registers, timers, queue head, ports), fixed `UHCI_PORTS = 2`, `UHCIInfo` table contract for per-device PCI metadata/realize behavior.
- **Dependencies:** PCI device base type, USB bus/port types, memory regions, timer/BH types.
- **Integration role:** Declares `TYPE_UHCI`, class macros, and exported init hooks (`uhci_data_class_init`, `usb_uhci_common_realize`) used by concrete UHCI device types.
- **Risks:** Hard-coded two-port model and vmstate field coupling (`num_ports_vmstate`) mean header changes can break migration or machine compatibility.
- **Study notes:** Read together with `uhci_info[]` in `hcd-uhci.c` to see how one struct drives all concrete UHCI variants.

## `sources/virtualization-containers/qemu/hw/usb/hcd-xhci-nec.c`
- **Purpose:** Defines NEC/Renesas-flavored PCI xHCI device type on top of generic PCI xHCI.
- **Important symbols/config:** `XHCINecState`, properties `intrs` and `slots`, PCI IDs (`PCI_VENDOR_ID_NEC`, `PCI_DEVICE_ID_NEC_UPD720200`).
- **Dependencies:** Inherits from `TYPE_XHCI_PCI` (`hcd-xhci-pci.h`) and USB/PCI property framework.
- **Integration role:** Minimal subtype glue that sets default identity/capacity so guest NEC drivers can bind and trigger NEC quirk paths in core xHCI code.
- **Risks:** Capacity fields are property-driven; invalid/extreme user values rely on xHCI core clamping logic.
- **Study notes:** NEC-specific behavior is mostly in `hcd-xhci.c` command handling (`CR_VENDOR_NEC_*`), not here.

## `sources/virtualization-containers/qemu/hw/usb/hcd-xhci-pci.c`
- **Purpose:** PCI transport wrapper for xHCI core: realize/reset/exit paths, PCI config/capabilities, MSI/MSI-X wiring, and migration hooks.
- **Important symbols/config:** `usb_xhci_pci_realize`, `xhci_pci_intr_raise/update`, `conditional-intr-mapping` property, MSI/MSI-X options (`msi`, `msix`), VMState `vmstate_xhci_pci`.
- **Dependencies:** Core xHCI state (`hcd-xhci.h`), PCI/MSI/MSI-X helpers, qdev realize flow, migration/vmstate.
- **Integration role:** Bridges controller events to PCI interrupt models and exposes concrete type `TYPE_QEMU_XHCI` plus abstract base `TYPE_XHCI_PCI`.
- **Risks:** Interrupt mode fallback logic is compatibility-sensitive (especially macOS behavior and conditional mapping); mismatched MSI/MSI-X capability expectations can produce subtle guest IRQ loss.
- **Study notes:** Follow interrupt path end-to-end: core sets `IMAN/IP` -> wrapper raises pin/MSI/MSI-X -> post-load re-applies `msix_used`.

## `sources/virtualization-containers/qemu/hw/usb/hcd-xhci-pci.h`
- **Purpose:** Declares PCI xHCI container type and transport-specific properties.
- **Important symbols/config:** `XHCIPciState` with embedded `XHCIState`, `OnOffAuto msi/msix`, `conditional_intr_mapping`.
- **Dependencies:** PCI device base, USB/xHCI core headers.
- **Integration role:** Shared contract for generic PCI xHCI and NEC subtype.
- **Risks:** Property semantics (`OnOffAuto`) directly affect realize-time error/fallback behavior; migration/state assumptions depend on stable layout.
- **Study notes:** Use with `hcd-xhci-pci.c` to map fields to behavior; no logic lives in this header.

## `sources/virtualization-containers/qemu/hw/usb/hcd-xhci-sysbus.c`
- **Purpose:** System-bus wrapper for xHCI core (non-PCI environments), including IRQ GPIO export and AML device description helper.
- **Important symbols/config:** `xhci_sysbus_realize/reset`, IRQ callback `xhci_sysbus_intr_raise`, `xhci_sysbus_build_aml`, properties `intrs`/`slots`, VMState `vmstate_xhci_sysbus`.
- **Dependencies:** xHCI core object, sysbus APIs, AddressSpace setup, ACPI AML builder.
- **Integration role:** Reuses same xHCI engine with different bus plumbing; supports DMA memory-region link property (`dma`) for custom memory views.
- **Risks:** Wrong DMA region linkage can redirect controller DMA unexpectedly; IRQ array size follows `numintrs` and must stay coherent with guest expectations.
- **Study notes:** Compare with PCI wrapper to understand which responsibilities are transport-specific vs core xHCI.

## `sources/virtualization-containers/qemu/hw/usb/hcd-xhci-sysbus.h`
- **Purpose:** Declares sysbus xHCI container type.
- **Important symbols/config:** `XHCISysbusState` (embedded `XHCIState`, `qemu_irq *irq`), `XHCI_SYSBUS` cast macro, reset prototype.
- **Dependencies:** sysbus, USB, core xHCI headers.
- **Integration role:** Lightweight interface shared by sysbus implementation and board code.
- **Risks:** Dynamic IRQ allocation lifetime is managed in realize path; misuse outside expected lifecycle can leak or dereference stale pointers.
- **Study notes:** Small header; behavior details are all in `hcd-xhci-sysbus.c`.

## `sources/virtualization-containers/qemu/hw/usb/hcd-xhci.c`
- **Purpose:** Main xHCI controller emulation engine: register blocks, rings/TRB parsing, command processing, transfer scheduling, endpoint/slot state machines, port status, events/interrupts, and migration rehydration.
- **Important symbols/config:** `XHCITransfer`, `XHCIEPContext`, `XHCIStreamContext`; limits `TRB_LINK_LIMIT`, `COMMAND_LIMIT`, `TRANSFER_LIMIT`; core functions `xhci_ring_fetch`, `xhci_process_commands`, `xhci_kick_epctx`, `xhci_event`; properties `streams`, `p2`, `p3`.
- **Dependencies:** USB core packet APIs, DMA memory APIs, timers, trace/log, vmstate; transport callbacks (`intr_raise`, `intr_update`, optional `intr_mapping_supported`) supplied by PCI/sysbus wrappers.
- **Integration role:** Shared hardware model used by both PCI and sysbus xHCI devices; implements most guest-visible controller semantics independently of bus transport.
- **Risks:** Very stateful guest-driven DMA protocol; malformed rings/contexts can trigger controller error paths (`xhci_die`) or drops; several explicit TODO/FIXME paths (e.g., secondary streams) indicate spec coverage gaps; detach/async retry timing is race-prone.
- **Study notes:** Start from doorbell writes (`xhci_doorbell_write`) and command ring (`xhci_process_commands`), then follow endpoint kick/transfer completion loop; inspect migration `usb_xhci_post_load` for runtime reconstruction behavior.

## `sources/virtualization-containers/qemu/hw/usb/hcd-xhci.h`
- **Purpose:** Core xHCI data model and shared enums/constants for controller, TRBs, completion codes, slots, ports, interrupters, and rings.
- **Important symbols/config:** `TRBType`, `TRBCCode`, `XHCIState`, `XHCIInterrupter`, `XHCISlot`, `XHCIPort`, `XHCIRing`, `XHCI_FLAG_ENABLE_STREAMS`, `EV_QUEUE`.
- **Dependencies:** USB abstractions, DMA types, QOM object declarations.
- **Integration role:** Contract between xHCI core and wrappers (PCI/sysbus/NEC), including exported vmstate and flag helpers.
- **Risks:** Enum/value drift would break protocol correctness or migration compatibility; `EV_QUEUE` preserved mainly for migration compatibility, not active buffering logic.
- **Study notes:** Keep this open while reading `hcd-xhci.c`; many bitfield operations and state transitions map directly to these definitions.

## `sources/virtualization-containers/qemu/hw/usb/host-libusb.c`
- **Purpose:** USB host passthrough backend using libusb, with async request handling, auto attach/detach scanning, isochronous ring buffering, control/data forwarding, and migration-safe reattach behavior.
- **Important symbols/config:** `USBHostDevice`, `USBHostRequest`, `USBHostIsoRing`; properties like `hostbus/hostaddr/hostport/vendorid/productid/hostdevice`, `isobufs/isobsize`, `guest-reset*`, `pipeline`, `suppress-remote-wake`, `loglevel`.
- **Dependencies:** libusb API, QEMU USB device model, timers/BHs, runstate hooks, monitor command (`usbhost`), platform-specific event integration (pollfds vs timer loop on Windows).
- **Integration role:** Dynamic bridge from guest USB stack to physical host devices; optional autoscan matches devices and hot-rebinds them to emulated guest ports.
- **Risks:** High host-side coupling (kernel driver detach/attach, host resets); migration intentionally forces surprise-remove/re-enumeration (no true host state restore); abort paths can intentionally leak on timeout to avoid UAF with libusb callbacks.
- **Study notes:** Trace lifecycle `realize -> open -> claim interfaces -> handle_control/data -> close`; separately study isochronous path (`usb_host_iso_*`) and autoscan policy (`usb_host_auto_check`).

## `sources/virtualization-containers/qemu/hw/usb/imx-usb-phy.c`
- **Purpose:** Emulates i.MX USB PHY register block with pragmatic behavior: accurate reset semantics and generic set/clear/toggle register behavior.
- **Important symbols/config:** `imx_usbphy_softreset`, `imx_usbphy_read/write`, VMState `vmstate_imx_usbphy`; register alias handling for `*_SET`, `*_CLR`, `*_TOG`.
- **Dependencies:** SysBus MMIO, vmstate migration, i.MX USB PHY register definitions header.
- **Integration role:** Board-level peripheral model used by i.MX SoC machine definitions; provides minimal PHY side effects needed by guest drivers.
- **Risks:** Deliberately incomplete hardware semantics (“set whatever is written” beyond reset control), so guest behaviors depending on analog/timing details may not match silicon.
- **Study notes:** Good example of “functional-enough” peripheral emulation; verify guest paths only rely on modeled reset/control bits.

## `sources/virtualization-containers/qemu/hw/usb/libhw.c`
- **Purpose:** Shared helper for mapping/unmapping USB packet scatter-gather buffers to DMA address space.
- **Important symbols/config:** `usb_packet_map`, `usb_packet_unmap`; direction chosen from packet PID (`IN` => `FROM_DEVICE`, else `TO_DEVICE`).
- **Dependencies:** DMA mapping APIs and `USBPacket`/`QEMUSGList` abstractions.
- **Integration role:** Used by USB controller/device code (notably xHCI transfer setup) to safely bridge guest DMA memory and USB packet iovecs.
- **Risks:** Partial-map failure path relies on proper unmap cleanup; incorrect direction usage in callers can corrupt data flow.
- **Study notes:** Small but critical utility; debug DMA/data corruption by instrumenting these two functions first.

## `sources/virtualization-containers/qemu/hw/usb/meson.build`
- **Purpose:** Build wiring for USB subsystem sources, controllers, devices, optional modules, and feature-conditional compilation.
- **Important symbols/config:** `CONFIG_USB_*` gates for UHCI/OHCI/EHCI/xHCI variants, `CONFIG_IMX_USBPHY`, module source sets for smartcard/redirect/host passthrough, `hw_usb_modules` export.
- **Dependencies:** Meson feature checks (`libusb`, `usbredir`, `cacard`, `u2f`, `canokey`) and host OS conditions.
- **Integration role:** Determines which USB backends are compiled statically vs moduleized and which optional capabilities exist on a given build.
- **Risks:** Mis-set config flags silently omit controller/backends; host passthrough (`host-libusb.c`) is only enabled when libusb is found and USB is enabled.
- **Study notes:** Use this file to map runtime “device type missing” issues back to build-time feature availability.

## `sources/virtualization-containers/qemu/hw/usb/pcap.c`
- **Purpose:** Emits USB traffic captures in PCAP format compatible with Linux usbmon-style link type.
- **Important symbols/config:** `usbmon_packet` header layout, `usb_pcap_init`, `usb_pcap_ctrl`, `usb_pcap_data`; capture truncation limits `CTRL_LEN` and `DATA_LEN`.
- **Dependencies:** QEMU pcap header structs, USB packet/device structures, iovec utilities.
- **Integration role:** Optional observability tool for debugging guest USB transactions across controllers/devices.
- **Risks:** Captures are intentionally truncated and simplified; status mapping is coarse (`success`, `-ENODEV`, fallback `-EREMOTEIO`), so forensic analysis may miss detail.
- **Study notes:** Distinguish setup (`'S'`) vs completion (`'C'`) records and control-vs-data path differences when interpreting traces.

