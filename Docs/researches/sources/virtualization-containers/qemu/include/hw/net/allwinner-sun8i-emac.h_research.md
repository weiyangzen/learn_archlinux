# Research: sources/virtualization-containers/qemu/include/hw/net/allwinner-sun8i-emac.h

Source group: `group-036402-c76a14ed3a87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/net/allwinner-sun8i-emac.h`
- **Purpose:** QOM/SysBus state definition for Allwinner Sun8i EMAC emulation (modern Allwinner Ethernet MAC with DMA descriptors).
- **Important symbols/config:** `TYPE_AW_SUN8I_EMAC`, `AwSun8iEmacState`; register-backed fields (`basic_ctl*`, `rx_*`, `tx_*`, `mii_*`), DMA plumbing (`dma_mr`, `dma_as`), IRQ and NIC handles.
- **Dependencies:** `qom/object.h`, `hw/core/sysbus.h`, `net/net.h`.
- **Integration role:** Header contracts state layout used by MMIO handlers, DMA descriptor walkers, and QEMU net backend wiring.
- **Risks:** Many mutable register fields imply reset/default-value correctness is critical; DMA address-space misconfiguration can break guest networking silently.
- **Study notes:** Compare this state against its `.c` reset/read/write paths and descriptor processing loops first.

### `sources/virtualization-containers/qemu/include/hw/net/allwinner_emac.h`
- **Purpose:** Legacy Allwinner EMAC + RTL8201CP PHY model definitions (register map, bitfields, device state).
- **Important symbols/config:** Full register offsets (`EMAC_*_REG`), control bits (`EMAC_CTL_*`, RX/TX filter bits), FIFO sizing (`TX_FIFO_SIZE`, `RX_FIFO_SIZE`), PHY shifts and IDs, `AwEmacState`.
- **Dependencies:** QEMU units/FIFO, MII common defs, SysBus/QOM/NIC headers.
- **Integration role:** Acts as authoritative spec for MMIO decode, PHY emulation behavior, and RX/TX FIFO data-path logic.
- **Risks:** “Undocumented magic” and arbitrary FIFO sizes indicate behavior may be compatibility-tuned rather than spec-perfect.
- **Study notes:** Validate interactions between `rx_ctl` filter flags and FIFO header/status encoding (`EMAC_RX_HEADER`).

### `sources/virtualization-containers/qemu/include/hw/net/cadence_gem.h`
- **Purpose:** Cadence GEM MAC emulation state/limits for multi-queue DMA Ethernet.
- **Important symbols/config:** `TYPE_CADENCE_GEM`, `CadenceGEMState`, queue/screener limits, register masks (`regs_wo/ro/rtc/w1c`), PHY register bank, descriptor pointers per priority queue.
- **Dependencies:** QOM, SysBus, net core, memory/address-space usage.
- **Integration role:** Central state backing MMIO register semantics, MDIO/PHY behavior, and DMA TX/RX queue engines.
- **Risks:** Multiple register-behavior masks increase risk of incorrect access semantics; queue-count properties must match board wiring.
- **Study notes:** Trace register init masks and IRQ routing for each priority queue in implementation.

### `sources/virtualization-containers/qemu/include/hw/net/dp8393x.h`
- **Purpose:** NS SONIC DP8393x NIC state definition.
- **Important symbols/config:** `TYPE_DP8393X`, `SONIC_REG_COUNT`, endian/interrupt/watchdog fields, CAM and register arrays, DMA address space.
- **Dependencies:** SysBus, net core, `system/memory.h`.
- **Integration role:** Supports MMIO + DMA-based emulation with timing via watchdog and optional endian behavior.
- **Risks:** Endianness and `it_shift` handling are common regression points for old workstation targets.
- **Study notes:** Check how `last_rba_is_full` and watchdog updates influence RX buffer processing.

### `sources/virtualization-containers/qemu/include/hw/net/ftgmac100.h`
- **Purpose:** Faraday FTGMAC100 gigabit MAC state plus Aspeed-specific MII controller companion type.
- **Important symbols/config:** `FTGMAC100State`, mem size constants, frame buffer max, descriptor/ring pointers (`rx_ring`, `tx_ring`), PHY status/control fields, `aspeed` and `dma64` feature flags; `AspeedMiiState`.
- **Dependencies:** QOM, SysBus, net core.
- **Integration role:** Enables SoC-specific Ethernet blocks (notably Aspeed) with split MMIO regions and optional 64-bit DMA descriptor flow.
- **Risks:** Dual-region MMIO (`iomem`, `iomem_high`) and `dma64` mode can cause descriptor/address-width mismatches.
- **Study notes:** Verify how `TYPE_ASPEED_MII` sidecar device synchronizes `phycr/phydata` with main MAC state.

### `sources/virtualization-containers/qemu/include/hw/net/imx_fec.h`
- **Purpose:** i.MX FEC/ENET controller model definitions, register indices/bitfields, descriptor formats.
- **Important symbols/config:** `TYPE_IMX_FEC`, `TYPE_IMX_ENET`, large `ENET_*` register index set, interrupt masks, RCR/TCR options, legacy/new BD structs (`IMXFECBufDesc`, `IMXENETBufDesc`), multi-TX-ring support.
- **Dependencies:** SysBus, IRQ, LAN9118 PHY helper, net core.
- **Integration role:** Defines both classic FEC and enhanced ENET behavior, including timestamp/advanced descriptor paths.
- **Risks:** Dense bitfield space + two BD formats raises compatibility risk across SoC generations.
- **Study notes:** Start with reset values and ring-selection logic (`tx_ring_num`, `ENET_TX_RING_NUM`) in implementation.

### `sources/virtualization-containers/qemu/include/hw/net/lan9118.h`
- **Purpose:** Minimal public interface for LAN9118 Ethernet device instantiation.
- **Important symbols/config:** `TYPE_LAN9118`, `lan9118_init(uint32_t, qemu_irq)`.
- **Dependencies:** `net/net.h`.
- **Integration role:** Legacy-style init API used by board code rather than full QOM type usage from this header.
- **Risks:** Thin API hides configuration surface; caller must provide correct MMIO base/IRQ assumptions.
- **Study notes:** Find board callsites to map address/IRQ wiring expectations.

### `sources/virtualization-containers/qemu/include/hw/net/lan9118_phy.h`
- **Purpose:** LAN9118 PHY subdevice state and MDIO read/write/reset API.
- **Important symbols/config:** `TYPE_LAN9118_PHY`, `Lan9118PhyState` with `status/control/advertise/ints/int_mask`, `link_down`; helper functions for link updates and MDIO access.
- **Dependencies:** QOM, SysBus.
- **Integration role:** Reusable PHY logic consumed by LAN9118 and other emulations (e.g., i.MX FEC includes this header).
- **Risks:** Link-state and interrupt mask synchronization bugs can manifest as flaky autonegotiation in guests.
- **Study notes:** Audit function implementations for clause-22 register behavior and interrupt edge handling.

### `sources/virtualization-containers/qemu/include/hw/net/lance.h`
- **Purpose:** SysBus wrapper around PCNet/LANCE-compatible core state for Sparc32-era lance device.
- **Important symbols/config:** `TYPE_LANCE`, `SysBusPCNetState` containing embedded `PCNetState`.
- **Dependencies:** `hw/net/pcnet.h`, SysBus, net core, QOM checker macros.
- **Integration role:** Bridges generic PCNet engine into a specific bus/device identity.
- **Risks:** Wrapper appears simple; integration bugs usually come from platform register mapping, not this header.
- **Study notes:** Track into PCNet core to understand actual RX/TX behavior and CSR/BCR semantics.

### `sources/virtualization-containers/qemu/include/hw/net/lasi_82596.h`
- **Purpose:** SysBus wrapper for LASI i82596 device variant.
- **Important symbols/config:** `TYPE_LASI_82596`, `SysBusI82596State` with embedded `I82596State`, plus `last_val`/`val_index` bookkeeping.
- **Dependencies:** `hw/net/i82596.h`, SysBus, net core.
- **Integration role:** Adapts generic i82596 engine to LASI-specific bus/register access style.
- **Risks:** `val_index:1` and `last_val` imply split-access sequencing that may be endian/order sensitive.
- **Study notes:** Inspect MMIO read/write glue for word/byte access ordering.

### `sources/virtualization-containers/qemu/include/hw/net/mii.h`
- **Purpose:** Shared MII/PHY register numbers, bitfields, and vendor PHY IDs.
- **Important symbols/config:** `MII_BMCR/BMSR/...`, autoneg/1000BASE-T capability bits, vendor IDs (RTL8201CP, LAN9118, RTL8211E, DP8384x).
- **Dependencies:** None (macro-only header).
- **Integration role:** Common semantic vocabulary across multiple NIC/PHY emulations.
- **Risks:** Macro misuse (wrong register context, link-status polarity assumptions) can create cross-device inconsistencies.
- **Study notes:** Use as canonical constants; do not duplicate these values in device-specific code.

### `sources/virtualization-containers/qemu/include/hw/net/msf2-emac.h`
- **Purpose:** SmartFusion2 EMAC model state definition.
- **Important symbols/config:** `TYPE_MSS_EMAC`, register/PHY bounds (`R_MAX`, `PHY_MAX_REGS`), DMA address space, MAC address storage, descriptor pointer, register array.
- **Dependencies:** SysBus, memory API, net core, Ethernet constants (`ETH_ALEN`), QOM.
- **Integration role:** Supports MMIO register block + DMA-based packet movement and embedded PHY register emulation.
- **Risks:** Flat `regs[]` modeling needs strict offset validation to prevent out-of-range access.
- **Study notes:** Check descriptor processing and PHY register access paths for bounds and reset defaults.

### `sources/virtualization-containers/qemu/include/hw/net/mv88w8618_eth.h`
- **Purpose:** Type-name declaration for MV88W8618 Ethernet device.
- **Important symbols/config:** `TYPE_MV88W8618_ETH`.
- **Dependencies:** None in this header.
- **Integration role:** Identifier likely consumed by implementation/board code elsewhere.
- **Risks:** Header alone provides no state/API; understanding requires associated `.c` and machine wiring.
- **Study notes:** Locate type registration and realize function to get real behavior.

### `sources/virtualization-containers/qemu/include/hw/net/ne2000-isa.h`
- **Purpose:** ISA NE2000 helper initializer with property setup.
- **Important symbols/config:** `TYPE_ISA_NE2000`, inline `isa_ne2000_init()` setting `iobase`, `irq`, NIC props, then `isa_realize_and_unref(..., &error_fatal)`.
- **Dependencies:** ISA/qdev/net/qapi error headers.
- **Integration role:** Convenience path for board code to instantiate NE2000 correctly.
- **Risks:** Uses `error_fatal`; misconfiguration aborts process rather than returning recoverable error.
- **Study notes:** Review callers for dynamic configuration safety and duplicate I/O base conflicts.

### `sources/virtualization-containers/qemu/include/hw/net/npcm7xx_emc.h`
- **Purpose:** Nuvoton NPCM7xx EMC register map, descriptor format, and device state.
- **Important symbols/config:** Register enum (`REG_*`), bit masks for control/interrupt/status, TX/RX descriptor structs and field extract macros, `NPCM7xxEMCState` with separate TX/RX IRQs and active flags.
- **Dependencies:** IRQ, SysBus, net core.
- **Integration role:** Provides complete control-plane/DMA contract for NPCM BMC Ethernet MAC emulation.
- **Risks:** Descriptor owner/state transitions are subtle; incorrect `tx_active/rx_active` toggling can deadlock DMA progression.
- **Study notes:** Focus on interrupt generation conditions (`MIEN` vs `MISTA`) and descriptor chain termination behavior.

### `sources/virtualization-containers/qemu/include/hw/net/npcm_gmac.h`
- **Purpose:** NPCM7xx/8xx GMAC model definitions with Synopsys-like DMA descriptor semantics and extensive status/interrupt masks.
- **Important symbols/config:** descriptor structs (`NPCMGMACRxDesc`, `NPCMGMACTxDesc`) and field macros, register-space sizing, PHY bank limits, `NPCMGMACState` (`regs[]`, `phy_regs[][]`), DMA/MAC control bits.
- **Dependencies:** IRQ, SysBus, net core.
- **Integration role:** Core contract for GMAC MMIO, DMA rings, PHY register emulation.
- **Risks:** Very dense macro set; one apparent macro anomaly (`NPCM_GMAC_FRAME_FILTER_PCF_MASK BIT(word) extract32...`) should be treated as suspicious and verified in source/build context.
- **Study notes:** Validate W1C/RO status handling macros against write/read handlers; descriptor ownership transitions are primary correctness axis.

### `sources/virtualization-containers/qemu/include/hw/net/npcm_pcs.h`
- **Purpose:** NPCM8xx PCS module state with indirect-accessed 16-bit register banks.
- **Important symbols/config:** bank sizes (`NPCM_PCS_NR_*`), `indirect_access_base`, arrays `sr_ctl`, `sr_mii`, `sr_tim`, `vr_mii`, `TYPE_NPCM_PCS`.
- **Dependencies:** SysBus.
- **Integration role:** Companion PHY/PCS-side block likely paired with NPCM GMAC for link/serdes control.
- **Risks:** Indirect addressing logic can easily cause bank/offset mix-ups.
- **Study notes:** Inspect index computation and access window behavior in MMIO implementation.

### `sources/virtualization-containers/qemu/include/hw/net/smc91c111.h`
- **Purpose:** Minimal init API for SMSC 91C111 Ethernet emulation.
- **Important symbols/config:** `smc91c111_init(uint32_t, qemu_irq)`.
- **Dependencies:** `net/net.h`.
- **Integration role:** Board-level constructor hook.
- **Risks:** No explicit type/state in header; configuration errors surface only through implementation/runtime behavior.
- **Study notes:** Locate implementation for supported properties and reset assumptions.

### `sources/virtualization-containers/qemu/include/hw/net/xlnx-versal-canfd.h`
- **Purpose:** Xilinx Versal CAN FD controller model definition (CAN bus, not Ethernet despite directory).
- **Important symbols/config:** `TYPE_XILINX_CANFD`, register-space sizing (`XLNX_VERSAL_CANFD_R_MAX`), RX message layout constants, timer clock defaults, `XlnxVersalCANFDState` with register metadata, ptimer, CAN bus client, config sub-struct.
- **Dependencies:** register framework, ptimer, qdev clock, CAN emulation APIs.
- **Integration role:** MMIO-driven CAN FD peripheral tied into QEMU CAN bus framework and interrupt lines (`irq_canfd_int`, `irq_addr_err`).
- **Risks:** Timer/clock configuration and FIFO sizing impact protocol timing and interrupt cadence.
- **Study notes:** Check mapping between `reg_info[]` callbacks and `regs[]` backing array for side-effect correctness.

### `sources/virtualization-containers/qemu/include/hw/net/xlnx-zynqmp-can.h`
- **Purpose:** Xilinx ZynqMP CAN controller state and constants.
- **Important symbols/config:** `TYPE_XLNX_ZYNQMP_CAN`, register-space limit, mailbox/fifo capacities, default clock, `XlnxZynqMPCANState` with RX/TX/HPB FIFOs, timer, CAN bus client.
- **Dependencies:** SysBus/register framework, CAN emu/host, FIFO32, ptimer, qdev-clock.
- **Integration role:** Implements classic CAN controller with internal FIFO queues and timed transmission behavior.
- **Risks:** FIFO depth and timer interactions can cause dropped frames or ordering issues if not handled carefully.
- **Study notes:** Review overflow/underflow handling and host CAN backend bridging paths.

