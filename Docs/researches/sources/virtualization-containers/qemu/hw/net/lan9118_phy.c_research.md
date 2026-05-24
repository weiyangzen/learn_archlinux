# Research: sources/virtualization-containers/qemu/hw/net/lan9118_phy.c

Source group: `group-036284-5349bc44ae0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/net/igb_core.c`

- **Purpose**
  - Main behavioral implementation of QEMU’s Intel 82576 (`igb`) PF datapath and control plane: TX/RX descriptor processing, RSS/VMDq, checksum offloads, VLAN handling, timestamps/PTP, mailbox/VF signaling, interrupt routing (legacy/MSI/MSI-X), register read/write semantics, reset/migration hooks.

- **Important symbols/configuration**
  - Core entrypoints: `igb_core_read()`, `igb_core_write()`, `igb_core_pci_realize()`, `igb_core_reset()`, `igb_receive_iov()`, `igb_can_receive()`.
  - RX/TX flow: `igb_start_xmit()`, `igb_process_tx_desc()`, `igb_receive_internal()`, `igb_write_packet_to_guest()`.
  - Interrupt machinery: `igb_raise_interrupts()`, `igb_lower_interrupts()`, `igb_send_msix()`, per-vector EITR timers (`IGBIntrDelayTimer`).
  - Virtualization/VFs: mailbox handlers (`igb_set_pfmailbox`, `igb_set_vfmailbox`), VF reset (`igb_core_vf_reset`), VT mirror register writes.
  - Register dispatch tables: `igb_macreg_readops[]`, `igb_macreg_writeops[]`, alias mapping `mac_reg_access[]`.
  - Initialization constants: `igb_phy_reg_init[]`, `igb_mac_reg_init[]`.

- **Dependencies**
  - QEMU net packet helpers: `net_tx_pkt.*`, `net_rx_pkt.*`.
  - Shared Intel helpers: `e1000x_common.*`, `igb_common.*`, register/macros from `igb_regs.h`.
  - PCI/SR-IOV/MSI-X infrastructure: `pcie_sriov_*`, `msix_*`, `msi_*`, DMA helpers.
  - Timer and migration/runtime hooks from QEMU core.

- **Integration role**
  - Acts as the PF “engine” under device frontends (`igb.c`, `igbvf.c`): all MMIO side effects and dataplane behavior converge here.
  - Exposes VF-observable behavior indirectly via mirrored VF/PF register spaces and interrupt translation.

- **Risks / gaps**
  - Multiple explicit TODOs and partial fidelity points: legacy RX descriptor mode, some descriptor replication modes, iSCSI/NFS filters, some IOV bit restrictions, partial register behavior warnings.
  - Complex interrupt semantics with mode-dependent side effects (`GPIE`, `EIAC`, `EIAM`, `NSICR`) are easy regression points.
  - RX path is feature-dense (VLAN strip/insert, RSS, header split, checksum metadata), so edge-case packet parsing or descriptor accounting bugs can be subtle.
  - Large register op tables are maintenance-heavy and prone to alias/index mistakes.

- **Study notes**
  - Read in this order: interrupt path (`igb_raise_interrupts`) -> TX descriptor loop -> RX descriptor loop -> register dispatch tables.
  - Cross-check behaviors against 82576 datasheet sections referenced in comments, especially queue mapping, write-back, and mailbox flows.
  - For debugging, tracepoints are extensive and should be treated as the first observability layer.

---

### `sources/virtualization-containers/qemu/hw/net/igb_core.h`

- **Purpose**
  - Public interface and state definition for `igb_core.c`; declares `IGBCore` layout and exported lifecycle/data-path APIs.

- **Important symbols/configuration**
  - Capacity constants: `E1000E_MAC_SIZE`, `IGB_EEPROM_SIZE`, `IGB_INTR_NUM`, `IGB_NUM_QUEUES`, `IGB_NUM_VM_POOLS`.
  - `IGBCore` fields: MAC/PHY/EEPROM arrays, TX/RX packet state, interrupt throttling timers, NIC/PCI ownership pointers, time adjustment.
  - Exported hooks: MMIO read/write, realize/uninit/reset, save/load hooks, link update, RX entrypoints, VF reset.

- **Dependencies**
  - Relies on register defs and PHY constants from `igb_regs.h`/MII headers, plus QEMU NIC/PCI/timer types.

- **Integration role**
  - Contract boundary between PF/VF device wrappers and core emulation logic.

- **Risks / gaps**
  - Very large in-memory register array (`mac[E1000E_MAC_SIZE]`) and packed state increase migration compatibility burden.
  - `max_queue_num` and `has_vnet` influence datapath behavior; misconfiguration can change RX/TX semantics.

- **Study notes**
  - Treat this as the map for reading `igb_core.c`; each major subsystem has direct storage here.

---

### `sources/virtualization-containers/qemu/hw/net/igb_regs.h`

- **Purpose**
  - Consolidated register offsets, bit definitions, descriptor structs/unions, VF/PF mailbox constants, queue macros, and helper inline mapping for igb emulation.

- **Important symbols/configuration**
  - Descriptor types: `e1000_adv_tx_context_desc`, `e1000_adv_tx_desc`, `e1000_adv_rx_desc`.
  - Queue/MMIO macros: `E1000_RDBAL(_n)`, `E1000_TDT(_n)`, `E1000_EITR(_n)`, mailbox and VT mirror ranges.
  - Feature bits used heavily by core logic: RSS/VMDq (`MRQC` bits), SRRCTL descriptor mode bits, interrupt masks (`EICR_*`, `GPIE_*`), VM pool controls.
  - Helper inlines: `igb_ivar_entry_rx()`, `igb_ivar_entry_tx()`.

- **Dependencies**
  - Builds on `e1000x_regs.h`; used by `igb_core.c`, `igbvf.c`, and related igb files.

- **Integration role**
  - Single source of hardware-facing constants allowing core code to mimic 82576 register-level behavior.

- **Risks / gaps**
  - Copied/edited from kernel headers: drift risk versus upstream kernel/spec.
  - Dense macro namespace; incorrect reuse or offset confusion can silently misroute MMIO behavior.

- **Study notes**
  - Keep this file open while reading `igb_core.c`; nearly every branch condition is macro-driven.

---

### `sources/virtualization-containers/qemu/hw/net/igbvf.c`

- **Purpose**
  - QEMU PCIe Virtual Function device for 82576 SR-IOV; translates VF MMIO/config actions into PF core register accesses.

- **Important symbols/configuration**
  - Address translator: `vf_to_pf_addr()` maps VF-visible offsets to PF register space (including queue index remapping and per-VF mirrors).
  - MMIO shims: `igbvf_mmio_read()` / `igbvf_mmio_write()` forward to PF `igb_mmio_*`.
  - PCI realization: BAR setup, VF MSI-X init (`IGBVF_MSIX_VEC_NUM`), PCIe/AER/ARI capability init.
  - VF reset hook: `igbvf_qdev_reset_hold()` calls PF-side `igb_vf_reset()`.

- **Dependencies**
  - PF device/object via `pcie_sriov_get_pf()`, PF MMIO handlers in igb PF implementation, MSI-X and PCIe capability helpers.

- **Integration role**
  - Thin VF façade; does not implement independent datapath, but provides VF-specific view and control plane onto PF core state.

- **Risks / gaps**
  - `vf_to_pf_addr()` is a large hardcoded mapping; omissions/mistakes directly break guest VF drivers.
  - Unknown addresses are dropped (`HWADDR_MAX`) with trace warning; guest expectations may differ for some undefined accesses.

- **Study notes**
  - Validate any VF behavior by tracing translated PF address and then checking PF write/read op tables in `igb_core.c`.

---

### `sources/virtualization-containers/qemu/hw/net/imx_fec.c`

- **Purpose**
  - Emulates NXP i.MX FEC/ENET Ethernet MAC: register model, BD-ring TX/RX DMA, PHY MDIO proxying, IRQ behavior, and migration state.

- **Important symbols/configuration**
  - Dual mode behavior: legacy FEC vs ENET (`s->is_fec`) with separate register subsets and TX/RX descriptor formats.
  - TX paths: `imx_fec_do_tx()` and `imx_enet_do_tx()` (multi-ring support via `tx-ring-num`).
  - RX paths: `imx_fec_receive()` and `imx_enet_receive()` with CRC append, truncation/error flags, descriptor ownership transitions.
  - MMIO core: `imx_eth_read()` / `imx_eth_write()` and per-mode helpers.
  - Interrupt quirk logic in `imx_eth_update()` intentionally drives compatibility across Linux versions.

- **Dependencies**
  - Uses `lan9118_phy` object for PHY register/link emulation.
  - QEMU DMA APIs, NIC queue APIs, migration/vmstate, checksum helper for ENET TX offload bits.

- **Integration role**
  - SysBus NIC for i.MX machines; provides SoC-integrated Ethernet with guest-visible descriptor rings and MDIO management.

- **Risks / gaps**
  - Explicit FIXME on RX descriptor exhaustion handling (drops tail of frame rather than buffering/recovery).
  - Several TODO/unimplemented areas: hash filtering, loop mode, full MIB behavior.
  - Linux interrupt compatibility workaround is deliberate but non-ideal; future IOMUX support may require revisiting.

- **Study notes**
  - Focus first on BD ownership bits (`ENET_BD_*`) and ring wrap handling; most correctness issues cluster there.

---

### `sources/virtualization-containers/qemu/hw/net/lan9118.c`

- **Purpose**
  - Emulates SMSC LAN9118 MAC+FIFO+MMIO device, including TX/RX FIFO behavior, MAC CSR indirection, EEPROM command emulation, timer/interrupts, and PHY coupling.

- **Important symbols/configuration**
  - Register map constants (`CSR_*`, FIFO ports), interrupt bits (`INT_STS/INT_EN`).
  - TX packet state machine: `LAN9118Packet` with `TX_IDLE/TX_B/TX_DATA`, `tx_fifo_push()`, `do_tx_packet()`.
  - RX pipeline: frame filter (`lan9118_filter()`), FIFO/status queues, packet size bookkeeping, CRC handling.
  - MAC CSR indirection: `CSR_MAC_CSR_CMD/DATA` -> `do_mac_read()/do_mac_write()`.
  - EEPROM command path: `lan9118_eeprom_cmd()` and boot MAC load semantics.

- **Dependencies**
  - `lan9118_phy` child device for MII/link.
  - QEMU NIC core, ptimer, vmstate migration, zlib crc32.

- **Integration role**
  - SysBus Ethernet peripheral used in boards needing LAN9118-compatible behavior, including optional 16-bit bus mode.

- **Risks / gaps**
  - Several TODO/unimplemented behaviors: FIFO level IRQ precision, VLAN-related MAC register effects, dropped-frame accounting.
  - TX FIFO overrun handling truncates/discards with error logging; behavior may diverge from hardware nuance.
  - Complex FIFO/ring counters and mixed-width access paths (16/32-bit) are fragile for migration/compatibility bugs.

- **Study notes**
  - Trace TX state transitions and RX status FIFO/pop interactions; these are key for guest driver bring-up issues.

---

### `sources/virtualization-containers/qemu/hw/net/lan9118_phy.c`

- **Purpose**
  - Standalone LAN9118 PHY model (MII register file, link/autoneg state, interrupt source/mask logic, reset/migration support).

- **Important symbols/configuration**
  - Read/write APIs: `lan9118_phy_read()`, `lan9118_phy_write()`.
  - Link transitions: `lan9118_phy_update_link()` updates `BMSR` and raises `PHY_INT_*`.
  - Reset path: `lan9118_phy_reset()` initializes control/status/advertisement and preserves current link-down input.
  - IRQ gate: `lan9118_phy_update_irq()` uses `ints & int_mask`.

- **Dependencies**
  - MII constants, QEMU GPIO/IRQ/resettable/vmstate; consumed by `lan9118.c` and `imx_fec.c`.

- **Integration role**
  - Reusable PHY backend providing MDIO-visible behavior and link-change signaling for multiple MAC emulations.

- **Risks / gaps**
  - Some registers explicitly unimplemented with `LOG_UNIMP`.
  - Autonegotiation completion is immediate when enabled, which simplifies timing and may not match all driver expectations.

- **Study notes**
  - Useful as a minimal reference PHY model: small, readable, and good for understanding QEMU MAC<->PHY coupling patterns.

