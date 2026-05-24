# Research: sources/virtualization-containers/qemu/hw/net/stellaris_enet.c

Source group: `group-036286-9d00e52400bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/net/pcnet.c`
- **Purpose:** Emulates AMD PCnet-PCI II (Am79C970A/LANCE-family) NIC datapath + register model: CSR/BCR access, RX/TX descriptor DMA, polling/timer, IRQ generation, reset/init/start/stop, migration state.
- **Important symbols/config:** `PCNetState`; CSR/BCR bit macros (`CSR_*`, `BCR_*`); descriptor structs `pcnet_TMD`/`pcnet_RMD`; init blocks `pcnet_initblk16/32`; endian/format conversion helpers `pcnet_tmd_*`, `pcnet_rmd_*`; filter helpers `padr_match`, `padr_bcast`, `ladr_match`; control flow via `pcnet_poll`, `pcnet_transmit`, `pcnet_receive`.
- **Dependencies:** QEMU net core (`qemu_new_nic`, `qemu_send_packet`, `qemu_receive_packet`), timers, IRQ API, migration VMState, DMA callbacks (`phys_mem_read/write`) supplied by bus-specific wrapper.
- **Integration role:** Core reusable emulation engine behind PCnet device frontends; exposes I/O port read/write entry points and `pcnet_common_init`, with state serialized by `vmstate_pcnet`.
- **Risks/edge cases:** Many hardware-compatibility branches (`SWSTYLE`, 16/32-bit descriptors, DWIO mode switch) are fragile; packet truncation/silent drop behavior differs from real HW in places; recursion prevention (`tx_busy`) avoids reentrant TX but can mask sequencing bugs; legacy debug paths and packed bitfields are easy to break.
- **Study notes:** Track lifecycle from `pcnet_h_reset` → CSR/BCR writes (`pcnet_csr_writew`) → `pcnet_init/start` → `pcnet_poll_timer`; then trace one RX (`pcnet_receive`) and one TX (`pcnet_transmit`) through descriptor ownership changes and interrupt flags.

## FILE: `sources/virtualization-containers/qemu/hw/net/pcnet.h`
- **Purpose:** Shared definitions for PCnet emulation state/layout and public entry points.
- **Important symbols/config:** BCR register indexes (`BCR_*`), mode helpers (`BCR_DWIO`, `BCR_SSIZE32`, `BCR_SWSTYLE`), `PCNetState` fields (CSR/BCR arrays, DMA callbacks, FIFOs/buffer, timer, IRQ, NIC config/state).
- **Dependencies:** QEMU `memory.h`, IRQ core, NIC types (`NICState`, `NICConf`).
- **Integration role:** Contract between common core (`pcnet.c`) and bus-specific wrappers; function declarations for reset, I/O accesses, receive path, link status, init, and migration descriptor export.
- **Risks/edge cases:** DMA callback signatures use `int len`/`do_bswap`; misuse in wrappers can corrupt descriptors; fixed internal buffer size (4096) constrains multi-descriptor assembly behavior.
- **Study notes:** Read together with `pcnet.c`; this header is the state map needed to understand migration and bus glue.

## FILE: `sources/virtualization-containers/qemu/hw/net/rtl8139.c`
- **Purpose:** Full PCI RTL8139/8139C+ NIC emulation: legacy ring mode and C+ descriptor mode, EEPROM emulation, PHY/config registers, interrupts, timer/tally counters, checksum/TSO/VLAN offloads.
- **Important symbols/config:** `RTL8139State`; register offset enum (`MAC0`, `ChipCmd`, `RxConfig`, `CpCmd`, etc.); RX/TX status bits; C+ descriptor flags (`CP_RX_*`, `CP_TX_*`); EEPROM state machine (`EEprom9346`, `prom9346_*`); VM state hooks (`rtl8139_pre_save/post_load`).
- **Dependencies:** PCI device framework (`PCIDevice`), DMA APIs (`pci_dma_read/write`), QEMU net queue, timer subsystem, migration, zlib `crc32`.
- **Integration role:** Concrete PCI NIC type (`TYPE_RTL8139`) with BAR I/O+MMIO aliases, link-status callback, and persistent migration format (`vmstate_rtl8139` + subsection).
- **Risks/edge cases:** Very large behavioral surface; mixed C and C+ paths can diverge; guest-compat hacks (FreeBSD/Linux/Windows quirks) are intentional but brittle; offload/TSO code is complex and sensitive to packet header validation; many register writes are masked/side-effectful and easy to regress.
- **Study notes:** Follow control plane first (`ChipCmd`, `RxConfig`, `TxStatus/TxAddr`, `IntrStatus/Mask`), then data plane split: `rtl8139_receive` (ring vs C+) and `rtl8139_transmit_one`/`rtl8139_cplus_transmit_one`.

## FILE: `sources/virtualization-containers/qemu/hw/net/smc91c111.c`
- **Purpose:** SysBus emulation of SMSC LAN91C111 with banked registers, internal packet memory/MMU model, TX/RX FIFOs, and interrupt logic.
- **Important symbols/config:** `smc91c111_state`; MMU operations in bank 2 (`Allocate`, `Release`, `Add to TX FIFO`, `Pop RX FIFO`); register flags (`RCR_*`, `TCR_*`, `INT_*`, `CTR_*`); pointer register field helpers (`FIELD(PTR,...)`, `data_reg_ptr`).
- **Dependencies:** SysBus + MemoryRegion I/O handlers, QEMU NIC/net APIs, migration VMState, zlib `crc32`, logging (`LOG_GUEST_ERROR` / `LOG_UNIMP`).
- **Integration role:** Board-level embedded NIC device (`TYPE_SMC91C111`), plus legacy helper `smc91c111_init()` for direct map+IRQ hookup.
- **Risks/edge cases:** Several datasheet-undefined guest-error cases are “log and ignore”; multicast/filtering and EEPROM/management interface are mostly unimplemented; FIFO/page limits are tight (`NUM_PACKETS=4`), so starvation/backpressure behavior matters.
- **Study notes:** Understand banked register map first, then trace TX: allocate packet → write frame via DATA register → queue TX; trace RX: allocate on receive callback → enqueue RX FIFO → guest reads via pointer/data register.

## FILE: `sources/virtualization-containers/qemu/hw/net/spapr_llan.c`
- **Purpose:** Emulates pSeries virtual LAN (`ibmveth`) as an sPAPR VIO device driven by hypercalls (`H_REGISTER_LOGICAL_LAN`, `H_SEND_LOGICAL_LAN`, etc.).
- **Important symbols/config:** `SpaprVioVlan`; BD format macros (`VLAN_BD_*`); receive queue/list offsets; optional compatibility mode `SPAPRVLAN_FLAG_RX_BUF_POOLS` with `RxBufPool`; hypercall handlers `h_register/free/add_buffer/send/...`.
- **Dependencies:** sPAPR VIO/hypercall framework, DMA helpers (`spapr_vio_dma_read/write/valid/set`), QEMU net queue, FDT property emission, migration VMState/subsections.
- **Integration role:** Guest-visible virtual NIC for pSeries; data path is mediated through guest-provided descriptor lists and RTCE mappings, not PCI/MMIO register emulation.
- **Risks/edge cases:** Strict BD alignment/validity requirements; dropped-frame counter semantics depend on correctly preserving final 8 bytes of buffer-list page; compatibility split (page queue vs pool queue) affects migration/state behavior.
- **Study notes:** Start from hypercall lifecycle: register LAN → add RX buffers → send packets; then inspect RX path (`spapr_vlan_receive`) to see guest queue writes and IRQ signaling.

## FILE: `sources/virtualization-containers/qemu/hw/net/stellaris_enet.c`
- **Purpose:** Emulates Luminary/Stellaris MCU Ethernet MAC with simple MMIO register interface, TX/RX FIFOs, IRQs, and basic MII register stubs.
- **Important symbols/config:** `stellaris_enet_state`; interrupt bits (`SE_INT_*`), RX/TX control bits (`SE_RCTL_*`, `SE_TCTL_*`); TX assembly helpers (`stellaris_txpacket_datalen`, `stellaris_txpacket_complete`, `stellaris_tx_thr_reached`); VMState with post-load sanitization.
- **Dependencies:** SysBus/MMIO, QEMU net queue, IRQ API, migration, zlib `crc32`.
- **Integration role:** Embedded SoC NIC model (`TYPE_STELLARIS_ENET`) used by Stellaris-class machine models; packet movement occurs through DATA register FIFO semantics.
- **Risks/edge cases:** FIFO-size corner cases are explicitly tolerated with truncation-like behavior; MAC filtering and full PHY/MII behavior are not implemented; RX queue bounded to 31 frames and can overrun with `SE_INT_FOV`.
- **Study notes:** Read TX path carefully: guest writes length-prefixed words to DATA, threshold may auto-trigger send, TR register can force send; RX path stores framed payload+CRC into ring of 31 frame slots and is drained via DATA reads.

