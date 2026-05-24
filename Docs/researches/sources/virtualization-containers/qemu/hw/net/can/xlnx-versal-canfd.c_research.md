# Research: sources/virtualization-containers/qemu/hw/net/can/xlnx-versal-canfd.c

Source group: `group-036290-b031ced27403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/net/can/can_kvaser_pci.c`
- **Purpose:** Emulates a Kvaser PCI CAN card around one SJA1000 core, with legacy S5920/Xilinx side registers and PCI I/O BAR exposure.
- **Important symbols/config:** `TYPE_CAN_PCI_DEV="kvaser_pci"`, vendor/device IDs `0x10e8/0x8406`, BAR0=`s5920_io`, BAR1=`sja_io`, BAR2=`xilinx_io`; interrupt gate via `S5920_INTCSR_ADDON_INTENABLE_M`.
- **Dependencies:** PCI/QOM (`PCIDevice`, `pci_register_bar`), CAN core (`can_sja_*`), CAN bus link property (`canbus`), migration (`vmstate_can_sja`).
- **Integration role:** Bridges guest PCI register accesses to `can_sja_mem_read/write`; exports IRQ from SJA to PCI INTx through S5920 control semantics.
- **Risks:** Xilinx area is mostly stubbed (version nibble read only); limited register modeling may break drivers expecting fuller board behavior.
- **Study notes:** VMState explicitly loads `s5920_intcsr` before `sja_state` to restore IRQ behavior correctly after migration.

### `sources/virtualization-containers/qemu/hw/net/can/can_mioe3680_pci.c`
- **Purpose:** Emulates MIOe-3680 dual-channel PCI CAN board (two SJA1000 channels).
- **Important symbols/config:** `TYPE_CAN_PCI_DEV="mioe3680_pci"`, IDs `0x13fe/0xc302`, 2 channels, each BAR-mapped I/O region `0x400`, register stride conversion `addr >> 2`.
- **Dependencies:** Shared IRQ via `pci_allocate_irq`, two CAN bus links (`canbus0`, `canbus1`), SJA core/migration support.
- **Integration role:** Presents two independent SJA controllers to guest, both connected to QEMU CAN backends.
- **Risks:** Channel mapping uses byte address shifted by 2; drivers with different register spacing assumptions can misbehave.
- **Study notes:** Both SJA instances are serialized separately in VMState (`sja_state[0]`, `sja_state[1]`).

### `sources/virtualization-containers/qemu/hw/net/can/can_pcm3680_pci.c`
- **Purpose:** Emulates PCM-3680i dual-channel PCI CAN board using two SJA1000 cores.
- **Important symbols/config:** `TYPE_CAN_PCI_DEV="pcm3680_pci"`, IDs `0x13fe/0xc002`, 2 channels, per-channel I/O range `0x100`, direct register addressing (no `>>2`).
- **Dependencies:** PCI + CAN emulation stack identical to Mioe model, with `canbus0/1` links.
- **Integration role:** Second dual-SJA board variant with different BAR/register geometry for driver compatibility.
- **Risks:** Close structural duplication with Mioe variant can drift over time; bug fixes may be applied to one file but missed in the other.
- **Study notes:** Class/subsystem IDs are set to `0x000c09` and same vendor/device as subsystem IDs, suggesting OS driver matching intent.

### `sources/virtualization-containers/qemu/hw/net/can/can_sja1000.c`
- **Purpose:** Core SJA1000 controller emulation: register map, TX/RX path, filtering, IRQ, and migration state.
- **Important symbols/config:** PeliCAN vs BasicCAN mode switch via `clock & 0x80`; RX FIFO bookkeeping (`rx_buff`, `rx_ptr`, `rx_cnt`, `rxmsg_cnt`); acceptance helpers (`can_sja_single_filter`, `can_sja_dual_filter`).
- **Dependencies:** `qemu_can_frame` + CAN bus client API (`can_bus_client_send`, filter install), QEMU IRQ API, VMState.
- **Integration role:** Backend logic consumed by PCI wrappers (Kvaser/Mioe/PCM); converts memory-mapped register operations into CAN bus traffic.
- **Risks:** Boundary checks use `addr > CAN_SJA_MEM_SIZE` (not `>=`), so edge address handling is subtle; FD/error frames are intentionally unsupported paths in some conversions.
- **Study notes:** Read of interrupt register clears latched bits and reasserts RX-pending bit if FIFO still non-empty; this is key for guest ISR behavior fidelity.

### `sources/virtualization-containers/qemu/hw/net/can/can_sja1000.h`
- **Purpose:** Declares SJA1000 state layout, register enums, constants, and public API for wrappers.
- **Important symbols/config:** `CAN_SJA_MEM_SIZE=128`, `SJA_MSG_MAX_LEN=13`, `SJA_RCV_BUF_LEN=64`; mixed PeliCAN/BasicCAN register enums; `CanSJA1000State` includes both mode register sets and CAN bus client.
- **Dependencies:** `net/can_emu.h`, `hwaddr`, VMState symbol exposure.
- **Integration role:** Contract shared by SJA core and all SJA-based board emulations.
- **Risks:** One struct carries both mode representations; contributors must preserve mode-conditional semantics to avoid cross-mode regressions.
- **Study notes:** Comments map fields to datasheet register addresses, useful when validating guest driver interactions.

### `sources/virtualization-containers/qemu/hw/net/can/ctu_can_fd_frame.h`
- **Purpose:** Auto-generated frame-format register/bitfield definitions for CTU CAN FD message layout.
- **Important symbols/config:** Offsets like `CTU_CAN_FD_FRAME_FORM_W`, `IDENTIFIER_W`, data words up to `DATA_61_64_W`; unions expose bitfields for DLC/IDE/FDF/BRS/ESI.
- **Dependencies:** Endianness-guarded bitfield layouts (`__LITTLE_ENDIAN_BITFIELD`).
- **Integration role:** Used by CTU core serializer/deserializer (`ctucan_core.c`) to map raw memory to `qemu_can_frame`.
- **Risks:** Autogenerated file; manual edits should be avoided, and generator/version mismatches can silently break wire-format assumptions.
- **Study notes:** Distinguishes base vs extended identifiers in a single packed identifier union.

### `sources/virtualization-containers/qemu/hw/net/can/ctu_can_fd_regs.h`
- **Purpose:** Auto-generated CTU CAN FD register map and bitfield unions/enums.
- **Important symbols/config:** Full MMIO map (`DEVICE_ID` through TX buffer windows), interrupt/mode/filter/tx/rx field unions, constant `CTU_CAN_FD_ID=0xcafd`.
- **Dependencies:** Same bitfield/endianness assumptions as frame header.
- **Integration role:** Provides typed register view for `CtuCanCoreState` and CTU core register handling logic.
- **Risks:** Large generated surface; stale generation against RTL/spec can cause broad behavioral mismatches.
- **Study notes:** Includes both control registers and runtime counters/status, matching what VMState persists in `ctucan_core.c`.

### `sources/virtualization-containers/qemu/hw/net/can/ctucan_core.c`
- **Purpose:** Implements CTU CAN FD core behavior: MMIO register handling, TX arbitration, RX FIFO, IRQ generation, CAN bus client integration.
- **Important symbols/config:** `ctucan_frame2buff/ctucan_buff2frame`, `ctucan_update_irq`, `ctucan_send_ready_buffers`, TX buffer status states (`TXT_*`), RX circular buffer fields (`rx_tail_pos`, `rx_cnt`, `rx_frame_rem`).
- **Dependencies:** CTU generated headers, QEMU CAN bus API, VMState framework.
- **Integration role:** Device-agnostic CTU logic reused by PCI wrapper (`ctucan_pci.c`).
- **Risks:** No RX acceptance-filter enforcement in this core path; behavior is simplified versus full hardware feature set. Address bound checks (`> CTUCAN_CORE_MEM_SIZE`) are easy to misread.
- **Study notes:** `mode_settings.s.ena` gates both TX and RX acceptance, and reset initializes all TX buffers to `TXT_ETY`.

### `sources/virtualization-containers/qemu/hw/net/can/ctucan_core.h`
- **Purpose:** Defines `CtuCanCoreState`, constants, and API for CTU CAN FD core emulation.
- **Important symbols/config:** `CTUCAN_CORE_MEM_SIZE=0x500`, `CTUCAN_RCV_BUF_LEN=8192`, `CTUCAN_CORE_TXBUF_NUM=4`, register unions embedded directly in state.
- **Dependencies:** Generated register/frame headers plus CAN emulation interfaces.
- **Integration role:** Shared contract between CTU core implementation and transport wrapper(s).
- **Risks:** Two receive-buffer-size macros (`CTUCAN_RCV_BUF_LEN`, `CTUCAN_CORE_RCV_BUF_LEN`) can confuse maintainers.
- **Study notes:** Endianness macro definition is local (`__LITTLE_ENDIAN_BITFIELD` on non-big-endian hosts), affecting generated bitfield layout use.

### `sources/virtualization-containers/qemu/hw/net/can/ctucan_pci.c`
- **Purpose:** Exposes two CTU CAN FD cores as a PCI device with two BARs.
- **Important symbols/config:** `TYPE_CTUCAN_PCI_DEV`, vendor/device `0x1760/0xff00`, core count 2, BAR0 ID/CRA window, BAR1 core register window, per-core offset stride `0x4000`.
- **Dependencies:** PCI framework, `ctucan_core.*`, CAN bus links (`canbus0/1`), VMState for nested cores.
- **Integration role:** Board-level glue: IRQ allocation, bus connection, BAR dispatch to core `mem_read/mem_write`.
- **Risks:** BAR0 ID/CRA region is minimally modeled (fixed read, no write behavior), which may limit software expecting fuller bridge semantics.
- **Study notes:** Uses shared INTx line for both cores; guest-side interrupt demux must rely on per-core status registers.

### `sources/virtualization-containers/qemu/hw/net/can/meson.build`
- **Purpose:** Build wiring for CAN device sources in QEMU.
- **Important symbols/config:** Feature flags `CONFIG_CAN_SJA1000`, `CONFIG_CAN_PCI`, `CONFIG_CAN_CTUCANFD`, `CONFIG_CAN_CTUCANFD_PCI`, `CONFIG_XLNX_ZYNQMP`, `CONFIG_XLNX_VERSAL`.
- **Dependencies:** Meson conditional source inclusion.
- **Integration role:** Determines which CAN emulation modules are compiled per target config.
- **Risks:** Mis-set config symbols can silently omit dependent models (e.g., CTU PCI without core).
- **Study notes:** SJA core is independent flag; PCI wrappers assume CAN PCI config and link against it.

### `sources/virtualization-containers/qemu/hw/net/can/trace-events`
- **Purpose:** Declares tracepoints for Xilinx CAN/CANFD models.
- **Important symbols/config:** Events for IRQ updates, reset, filter rejects, TX/RX data, and discard conditions.
- **Dependencies:** QEMU trace backend generation (`trace/trace-hw_net_can.h`).
- **Integration role:** Observability hooks used in `xlnx-zynqmp-can.c` and `xlnx-versal-canfd.c`.
- **Risks:** No trace events for SJA/CTU paths here; debugging coverage is asymmetric across CAN devices.
- **Study notes:** Versal events include device path strings, helpful in multi-instance systems.

### `sources/virtualization-containers/qemu/hw/net/can/trace.h`
- **Purpose:** Local include shim for generated trace header.
- **Important symbols/config:** `#include "trace/trace-hw_net_can.h"`.
- **Dependencies:** QEMU trace generation pipeline.
- **Integration role:** Standardized trace include used by CAN device C files.
- **Risks:** Build breaks if trace event generation is misconfigured.
- **Study notes:** No logic; purely glue.

### `sources/virtualization-containers/qemu/hw/net/can/xlnx-versal-canfd.c`
- **Purpose:** Full QEMU model of Xilinx Versal CANFD sysbus device with large register file, dual RX FIFOs, TX event FIFO, acceptance filters, and timer-backed timestamps.
- **Important symbols/config:** Extensive `REG32/FIELD` map; mode transitions via `SOFTWARE_RESET_REGISTER` and `MODE_SELECT_REGISTER`; register API callbacks (`pre_write`/`post_write`) enforce behavior; dynamic FIFO sizing from properties (`rx-fifo0`, `rx-fifo1`, `tx-fifo`).
- **Dependencies:** QEMU register framework, sysbus/MMIO, ptimer, CAN bus client API, tracepoints.
- **Integration role:** High-fidelity CAN FD controller model for SoC-level emulation; communicates over QEMU CAN bus and raises IRQ via `irq_canfd_int`.
- **Risks:** Complex address decode + banked register handling is error-prone; many guest-error paths log but continue, so edge-case software may see permissive behavior.
- **Study notes:** Uses acceptance-filter banks (32 entries) and filter partitioning (`RXFP`) to route accepted frames into RX0 vs RX1 FIFOs.

### `sources/virtualization-containers/qemu/hw/net/can/xlnx-zynqmp-can.c`
- **Purpose:** QEMU model of ZynqMP classic CAN controller (non-FD), with TX FIFO/HPB, RX FIFO, acceptance filters, and timer.
- **Important symbols/config:** Register API table `can_regs_info`; FIFO-backed data path (`fifo32`); mode/reset transitions through `can_srr_pre_write` and `can_msr_pre_write`; interrupts synthesized in `can_update_irq`.
- **Dependencies:** Sysbus + register framework, `fifo32`, ptimer, CAN bus APIs, trace hooks, migration.
- **Integration role:** SoC peripheral model for ZynqMP platforms; bridges guest register programming to CAN bus traffic and inbound frame buffering.
- **Risks:** Incomplete TX frame writes are tolerated by filling missing words from previous register contents, which can hide guest bugs but produce surprising traffic.
- **Study notes:** Filter registers are write-protected while corresponding UAF bit is enabled; this mimics hardware programming discipline.

