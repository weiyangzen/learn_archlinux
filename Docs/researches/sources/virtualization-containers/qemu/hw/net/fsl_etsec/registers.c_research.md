# Research: sources/virtualization-containers/qemu/hw/net/fsl_etsec/registers.c

Source group: `group-036291-9966f15d2a6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/hw/net/fsl_etsec/etsec.c`
- **Purpose:** Core eTSEC device model glue: MMIO read/write handlers, IRQ aggregation, reset/realize, NIC callbacks, and polling timer behavior.
- **Important symbols/configuration:** `etsec_update_irq()`, `etsec_read()/etsec_write()`, `write_dmactrl()`, `write_tstat()/write_rstat()`, `MemoryRegionOps etsec_ops` (32-bit accesses only), `etsec_timer_hit()`, `etsec_reset()`, `etsec_receive()`. Device exposes 3 IRQ lines (`tx/rx/err`), MMIO size `0x1000`, polling timer set to freq `100` with legacy ptimer policy.
- **Dependencies:** QEMU sysbus/qdev/ptimer/NIC APIs; register constants from `registers.h`; ring and MIIM logic from `rings.c`/`miim.c`.
- **Integration role:** Entry point for guest-visible register side effects; dispatches TX/RX ring walking and MIIM emulation; connects backend NIC packets into RX ring writer.
- **Risks:** Large numbers of registers fall through to generic RW/W1C handling with no functional behavior; side-effect correctness depends on distributed logic across files; polling loop (`DMACTRL_WOP` clear) can repeatedly trigger ring walks and may hide timing mismatches vs hardware.
- **Study notes:** Track `IEVENT`/`IMASK` write-1-clear semantics and IRQ mapping first; then follow `DMACTRL` (`GRS/GTS/WOP`) state transitions into timer and ring functions.

### FILE: `sources/virtualization-containers/qemu/hw/net/fsl_etsec/etsec.h`
- **Purpose:** Shared eTSEC types/state and public function declarations for module split.
- **Important symbols/configuration:** `eTSEC_rxtx_bd`; BD flags (`BD_TX_READY`, `BD_RX_EMPTY`, `BD_WRAP`, `BD_INTERRUPT`, `BD_LAST`); FCB TX flags; device state struct `eTSEC` with register file (`ETSEC_REG_NUMBER=1024`), TX/RX staging buffers, PHY state, IRQs, ptimer, and `need_flush`.
- **Dependencies:** SysBus/QOM (`OBJECT_DECLARE_SIMPLE_TYPE`), net core (`NICState`, `NICConf`, `NetClientState`), ptimer.
- **Integration role:** Contract between `etsec.c`, `rings.c`, and `miim.c`; centralizes shared mutable state.
- **Risks:** RX FCB storage is fixed at 10 bytes (`rx_fcb[10]`), while runtime FCB sizing in ring code can request larger writes; raw buffer pointers require careful ownership/lifetime handling.
- **Study notes:** Map each `eTSEC` field to where it is mutated (especially `rx_*`, `tx_*`, and register pointer mirrors like `TBPTRx/RBPTRx`).

### FILE: `sources/virtualization-containers/qemu/hw/net/fsl_etsec/miim.c`
- **Purpose:** Emulates MIIM/PHY management register read/write behavior.
- **Important symbols/configuration:** `miim_read_cycle()`, `miim_write_cycle()`, `etsec_write_miim()`, `etsec_miim_link_status()`. Implemented MII addresses are limited (`BMCR`, `BMSR`, `STAT1000`); `MIIMCOM_READ` edge triggers read cycle.
- **Dependencies:** `hw/net/mii.h` constants, eTSEC register array, access-mode rules from register metadata.
- **Integration role:** Called from MMIO write path for `MIIMCFG..MIIMIND`; link-state callback updates `phy_status` bit (`MII_BMSR_LINK_ST`).
- **Risks:** PHY address is parsed but effectively ignored (single logical PHY); MIIM scan/indicator timing behavior is minimal; many PHY registers return zero, which may diverge from guest driver expectations.
- **Study notes:** Validate guest driver assumptions around `MIIMCOM` sequencing and `MIIMSTAT` contents; this implementation is intentionally narrow.

### FILE: `sources/virtualization-containers/qemu/hw/net/fsl_etsec/registers.c`
- **Purpose:** Defines the register metadata table (offset/name/description/access/reset) used to initialize the emulated register file.
- **Important symbols/configuration:** `const eTSEC_Register_Definition eTSEC_registers_def[]` with broad coverage of DMA/MAC/RX/TX/statistics/1588 ranges; sentinel terminator entry.
- **Dependencies:** Access enum/definition struct from `registers.h`.
- **Integration role:** `etsec_reset()` loads this table into `etsec->regs[]`; MMIO handlers then enforce access classes (`ACC_RW/RO/WO/W1C`).
- **Risks:** Table breadth exceeds implemented behavioral logic; guests can read/write many registers that have no modeled side effects. Any offset mismatch against macros in `registers.h` is high-impact.
- **Study notes:** Treat as authoritative register map for this model; cross-check any suspicious behavior by comparing table access type with `etsec_write()` special cases.

### FILE: `sources/virtualization-containers/qemu/hw/net/fsl_etsec/registers.h`
- **Purpose:** Register index macros, bit definitions, interrupt masks, and access-type definitions for the eTSEC model.
- **Important symbols/configuration:** `enum eTSEC_Register_Access_Type`; `DMACTRL_*`; `IEVENT_*` plus grouped masks (`IEVENT_RX_MASK`, `IEVENT_TX_MASK`, `IEVENT_ERR_MASK`); `MACCFG*`, `MIIMCOM_*`, `RCTRL_*`; exhaustive offset/4 register index macros.
- **Dependencies:** Consumed by all eTSEC source files; pairs with `registers.c` definitions.
- **Integration role:** Single constants layer that keeps MMIO/ring/MIIM logic aligned on bit positions and register indices.
- **Risks:** Large hand-maintained macro set can drift from `registers.c`; mask completeness directly affects IRQ signaling behavior.
- **Study notes:** For debugging, start from these macros, then verify each used bit has explicit behavior in code (especially IEVENT/TSTAT/RSTAT/MIIM paths).

### FILE: `sources/virtualization-containers/qemu/hw/net/fsl_etsec/rings.c`
- **Purpose:** Implements TX/RX descriptor-ring data plane: BD fetch/store, frame assembly/disassembly, checksum offload handling, and event signaling.
- **Important symbols/configuration:** `read_buffer_descriptor()/write_buffer_descriptor()` with endianness switch on `DMACTRL_LE`; `etsec_walk_tx_ring()`, `process_tx_bd()`, `process_tx_fcb()`, `tx_padding_and_crc()`; `etsec_rx_ring_write()`, `etsec_walk_rx_ring()`, `fill_rx_bd()`, `rx_init_frame()`.
- **Dependencies:** Physical memory APIs (`cpu_physical_memory_read/write`), checksum helper (`net_checksum_calculate`), NIC send/flush APIs, register/flag definitions.
- **Integration role:** Core packet movement engine behind MMIO control operations and NIC receive callback; raises `IEVENT_RX*`/`IEVENT_TX*` and sets halt bits in `RSTAT/TSTAT`.
- **Risks:** RX path has several sharp edges visible in code: uses `TBDBPH` when forming RX buffer high address in `fill_rx_bd()` (likely should be RX high-pointer register); FCB-size handling can exceed fixed `rx_fcb[10]`; partial-frame buffering mixes payload/padding accounting and copies `size` bytes from `rx_buffer` where `size` includes synthetic padding.
- **Study notes:** Verify ring-pointer evolution (`TBASE/TBPTR`, `RBASE/RBPTR`) and halt-bit restart semantics first; then audit RX partial-frame path and FCB/padding math for safety/correctness.

