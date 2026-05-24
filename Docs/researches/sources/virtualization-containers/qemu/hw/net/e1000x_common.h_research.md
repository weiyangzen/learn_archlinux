# Research: sources/virtualization-containers/qemu/hw/net/e1000x_common.h

Source group: `group-036282-9041fa14ba0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/net/e1000e_core.c`
- **Purpose**: Main behavioral model for Intel 82574-like `e1000e` NIC in QEMU; implements MMIO register semantics, TX/RX datapaths, interrupt delivery/moderation, PHY/EEPROM access, reset, and migration hooks.
- **Important symbols/configuration**:  
  `E1000E_MIN_XITR`, `E1000E_MAX_TX_FRAGS`; interrupt timer objects (`radv/rdtr/raid/tadv/tidv/itr/eitr[]`); ring helpers (`E1000ERingInfo`, `e1000e_ring_*`); register dispatch tables `e1000e_macreg_readops`/`writeops`; alias map `mac_reg_access`; reset templates `e1000e_phy_reg_init`/`e1000e_mac_reg_init`.
- **TX path**: Descriptor fetch (`e1000e_start_xmit`), context/data/legacy decode (`e1000e_process_tx_desc`), offloads (`e1000e_setup_tx_offloads`), optional loopback, writeback/interrupt cause generation (`e1000e_txdesc_writeback`), and TX stats updates.
- **RX path**: Filtering (`e1000e_receive_filter`), oversize/drop checks, RSS parse/hash/queue select, descriptor format handling (legacy/extended/packet-split), metadata synthesis (CSO flags, VLAN, ACK/IPID, packet type), DMA writes, threshold-based interrupt causes.
- **Interrupt model**: Supports legacy INTx, MSI, MSI-X; delayed RX/TX causes, throttling (ITR/EITR), IAM/EIAC/IVAR interactions, clear-on-read nuances for ICR/ICS compatibility.
- **Register/PHY emulation**: MDIC read/write pipeline with page/capability checks; many write handlers enforce masks/self-clearing bits; control writes can trigger reset/link changes/autoneg.
- **Integration role**: Central engine used by the PCI device wrapper; relies on `net_tx_pkt`/`net_rx_pkt` for packet parsing/offloads and `e1000x_common` for shared helpers/stat/link/eeprom prep.
- **Risks**: High state complexity across timers + interrupt masks; subtle guest-visible behavior in ICR/IMS/IAM/MSI-X edge cases; descriptor/ring corner cases (null buffers, split headers, truncated packets); partial/unimplemented register behavior only traced as warnings.
- **Study notes**: Read in this order: reset/init → register read/write dispatch → interrupt manager → TX path → RX path → migration hooks; correlate with `trace_e1000e_*` events to validate control flow.

## `sources/virtualization-containers/qemu/hw/net/e1000e_core.h`
- **Purpose**: Public core interface + full `E1000ECore` state layout shared by device glue and core logic.
- **Important symbols/configuration**:  
  Size constants (`E1000E_PHY_PAGE_SIZE`, `E1000E_MAC_SIZE`, `E1000E_EEPROM_SIZE`, `E1000E_MSIX_VEC_NUM`, `E1000E_NUM_QUEUES`); `E1000IntrDelayTimer`; per-queue TX sub-struct with offload context; migration-relevant runtime fields (`itr_guest_value`, `timadj`, `delayed_causes`).
- **Dependencies**: QEMU timer/NIC/PCI types, `e1000x_txd_props`, descriptor constants from `e1000_common/e1000x_regs`.
- **Integration role**: Defines API boundary (`core_read/write`, `core_pci_realize/uninit`, `receive*`, `can_receive`, link/reset/migration hooks) used by higher-level PCI NIC object.
- **Risks**: Very large monolithic state blob; correctness depends on consistent init/reset of timers and queue packet objects.
- **Study notes**: Use this file as the state map while reading `e1000e_core.c`; track which fields are hardware-visible vs internal bookkeeping.

## `sources/virtualization-containers/qemu/hw/net/e1000x_common.c`
- **Purpose**: Shared helpers for `e1000`/`e1000e` families: readiness checks, filtering, stats accounting, link/autoneg helpers, EEPROM preparation, TX context decode, timestamp math.
- **Important symbols/configuration**:  
  `e1000x_rx_ready`, `e1000x_hw_rx_enabled`, `e1000x_is_oversized`; VLAN/group filters (`e1000x_rx_vlan_filter`, `e1000x_rx_group_filter`); `e1000x_core_prepare_eeprom`; `e1000x_update_rx_total_stats`; `e1000x_read_tx_ctx_descr`; `e1000x_timestamp`/`e1000x_set_timinca`.
- **Dependencies**: PCI command/master bit, Ethernet helpers (`net/eth.h`), register macros from `e1000_common`.
- **Integration role**: Utility layer consumed heavily by `e1000e_core.c` for packet admission, counters, link state transitions, EEPROM image correctness.
- **Risks**: Filter/stat logic is guest-visible and easy to regress; timestamp arithmetic depends on precise scaling (`muldiv64`, period guards).
- **Study notes**: Verify behavior against datasheet expectations for oversized packet policy and multicast hash mode (`RCTL.MO` mapping).

## `sources/virtualization-containers/qemu/hw/net/e1000x_common.h`
- **Purpose**: Inline and prototype header for shared `e1000x` helpers.
- **Important symbols/configuration**:  
  Saturating counter helpers (`e1000x_inc_reg_if_not_full`, `e1000x_grow_8reg_if_not_full`); VLAN/CRC utilities (`e1000x_vlan_enabled`, `e1000x_fcs_len`); link-up/down register mutators; `e1000x_txd_props` descriptor context struct.
- **Dependencies**: Assumes register index namespace from `e1000x_regs.h`/`e1000_common.h`.
- **Integration role**: Common contract reused by both legacy and e1000e emulations; keeps hot-path operations inline.
- **Risks**: Inline arithmetic and bit assumptions directly impact stats, descriptor interpretation, and guest driver behavior.
- **Study notes**: Treat `e1000x_txd_props` as the canonical decoded context descriptor schema for TX offload codepaths.

## `sources/virtualization-containers/qemu/hw/net/e1000x_regs.h`
- **Purpose**: Comprehensive register offsets, bit definitions, descriptor structs/unions, and constants for Intel e1000/e1000e-family emulation.
- **Important symbols/configuration**:  
  MMIO offsets (`CTRL`, `STATUS`, `RCTL`, `TCTL`, `ICR/IMS/IMC`, ring regs, RSS regs, timestamp regs); interrupt cause/mask bits; RX/TX descriptor layouts; buffer size and checksum flags; EEPROM/MDIC field definitions.
- **Dependencies**: Used pervasively by `e1000e_core*` and `e1000x_common*`.
- **Integration role**: Hardware contract layer; all register dispatch, descriptor parse/writeback, and interrupt logic depend on these constants matching driver expectations.
- **Risks**: Very dense macro space with overlaps/aliases and duplicated defines (e.g., repeated `TIMINCA`/`L0S` block); accidental misuse can silently skew emulation semantics.
- **Study notes**: Cross-check only the subsets touched by current codepaths first (ICR/IMS, RCTL/RXCSUM/RFCTL, ring regs, descriptor bits, MDIC, RSS, timing regs) before broader audit.

## `sources/virtualization-containers/qemu/hw/net/eepro100.c`
- **Purpose**: Separate emulation for older Intel i8255x (PRO/100) adapters; implements SCB register model, CU/RU command engines, EEPROM/MDI handling, packet TX/RX, and multiple device variants.
- **Important symbols/configuration**:  
  `EEPRO100State`; SCB offsets (`SCBStatus`, `SCBCmd`, `SCBPointer`, `SCBPort`, `SCBCtrlMDI`); CU/RU opcodes (`CU_START`, `RX_START`, etc.); command block/RFD structs; per-variant table `e100_devices[]`; vmstate `vmstate_eepro100`.
- **Dependencies**: QEMU PCI/memory-region/NIC APIs, EEPROM93xx backend, DMA helpers, migration framework.
- **Integration role**: Parallel NIC model (not e1000e) registered as multiple QOM PCI device types (`i82557*`, `i82559*`, etc.) with shared implementation.
- **Risks**: Documented feature gaps (power management/WoL/partial PHY behavior); many “missing” paths and TODOs; handcrafted loop limits in CU processing indicate robustness concerns with malformed guest data.
- **Study notes**: Follow control flow from MMIO handlers → SCB command decode → CU/RU state transitions; then inspect RX accept/filter logic and migration field coverage for compatibility concerns.

