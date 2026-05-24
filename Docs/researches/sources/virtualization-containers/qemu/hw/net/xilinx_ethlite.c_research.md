# Research: sources/virtualization-containers/qemu/hw/net/xilinx_ethlite.c

Source group: `group-036289-15f7dac69210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/net/xen_nic.c`
- **Purpose:** Implements QEMU Xen paravirtual NIC backend (`qnic` / `vif`) using Xen shared rings + event channels, bridging guest frontend traffic to QEMU `NICState`.
- **Important symbols/config:**
  - `XenNetDev`: core state (grant refs, tx/rx rings, event channel, `NICConf`, `NICState`).
  - TX path: `net_tx_packets()`, `net_tx_response()`, `net_tx_error()`.
  - RX path: `net_rx_packet()`, `net_rx_response()`, `NET_IP_ALIGN=2`.
  - Lifecycle/state: `xen_netdev_realize()`, `xen_netdev_connect()/disconnect()`, `xen_netdev_frontend_changed()`.
  - Backend registration: `xen_net_backend_info` with `create/destroy`; QOM type `TYPE_XEN_NET_DEVICE`.
  - Properties: NIC properties + `idx` (`dev`) override.
- **Dependencies:**
  - Xen backend/bus helpers (`xen-backend.h`, `xen-bus-helper.h`), Xen netif ring ABI (`interface/io/netif.h`).
  - QEMU net core (`qemu_new_nic`, `qemu_send_packet`, queue flush).
  - Grant-table map/unmap helpers and event-channel bind/notify.
- **Integration role:** Acts as Xen backend endpoint for frontend states (`Connected/Closing/Closed`), maps frontend ring pages from xenstore refs, consumes TX requests, posts RX responses, and signals frontend via event channel.
- **Risks/limitations:**
  - Explicitly does **not** support `NETTXF_extra_info` / `NETTXF_more_data` (logs `LOG_UNIMP`, returns error).
  - Single-page packet assumption (`offset + size <= XEN_PAGE_SIZE`); no SG/GSO/TSO flow.
  - `xen_netdev_get_name()` scans vif indices only up to `<100`.
  - RX drops if backend not `XenbusStateConnected`; large packet constraints are page-based.
- **Study notes:** Tracepoints (`trace_xen_netdev_*`) are useful to follow handshake and ring behavior; BQL assertions indicate most datapath/lifecycle operations expect global QEMU lock context.

### `sources/virtualization-containers/qemu/hw/net/xilinx_axienet.c`
- **Purpose:** Emulates Xilinx AXI Ethernet MAC as a SysBus MMIO device with AXI-stream TX/RX interfaces and an emulated PHY/MDIO block.
- **Important symbols/config:**
  - `XilinxAXIEnet` state: MMIO regs, IRQ, NIC, stream links, RX/TX buffers, stats, filters.
  - Register model: `R_*` offsets/bitfields (`R_RAF`, `R_IS`, `R_IE`, `R_RCW1`, `R_TC`, `R_MCR`, etc.).
  - PHY/MDIO emulation: `PHY`, `MDIOBus`, `tdk_*`, `mdio_*`.
  - Net ingress: `eth_rx()` filtering, checksum metadata generation, control payload (`CONTROL_PAYLOAD_WORDS=5`).
  - Net egress: `xilinx_axienet_data_stream_push()` with optional checksum writeback from control header.
- **Dependencies:**
  - QEMU net core + checksum helpers.
  - QEMU stream framework (`StreamSink`, `stream_push`, `stream_can_push`) for AXI-style channels.
  - SysBus/MMIO/IRQ/QOM infrastructure.
- **Integration role:** Sits between guest software-visible MAC registers and external stream endpoints; packets from host NIC are converted into AXI data+control stream output, and AXI input stream is assembled/sent via QEMU NIC backend.
- **Risks/limitations:**
  - `control_stream_push` hard-fails (`hw_error`) if control payload length != fixed 20 bytes.
  - TX checksum writeback trusts header offsets (`start_off`, `write_off`) with no explicit bounds checks.
  - PHY behavior is simplified (always-ready semantics, fixed-ish link behavior).
  - Filtering behavior is intentionally model-specific and may not match all hardware corner cases.
- **Study notes:** RX backpressure is handled with `need_flush` + deferred `qemu_flush_queued_packets`; IRQ line is derived from `R_IS & R_IE` via `enet_update_irq()`.

### `sources/virtualization-containers/qemu/hw/net/xilinx_ethlite.c`
- **Purpose:** Emulates Xilinx XPS Ethernet Lite MAC with memory-mapped TX/RX buffers, minimal control registers, and optional ping-pong receive behavior.
- **Important symbols/config:**
  - `XlnxXpsEthLite` + per-port `XlnxXpsEthLitePort` register/buffer state.
  - Address map constants (`A_TX_BASE*`, `A_RX_BASE*`, `A_MDIO_BASE`) and `BUFSZ_MAX`.
  - Control bits: `CTRL_S` (status/start), `CTRL_P` (program MAC), `CTRL_I` (interrupt enable), `GIE_GIE`.
  - TX logic: `port_tx_write()` sends frame or updates MAC from TX buffer.
  - RX logic: `eth_can_rx()`, `eth_rx()` DA filter + buffer write + status/IRQ.
- **Dependencies:**
  - SysBus/MMIO/IRQ/QOM + NIC APIs.
  - Uses `TYPE_UNIMPLEMENTED_DEVICE` placeholders for reserved region and MDIO window.
- **Integration role:** Provides a lightweight MAC model for SoC platforms expecting Ethernet Lite register/buffer semantics, including endian-selectable register access and dual-port RAM layout.
- **Risks/limitations:**
  - MDIO block is unimplemented placeholder (no real PHY management path).
  - `tx-ping-pong` property exists but is not actively used in TX datapath logic.
  - IRQ gating comment indicates only port0 GIE is effective.
  - Frame handling is basic (size checks, simple DA filter, no advanced offloads/features).
- **Study notes:** Endianness property is mandatory (`big`/`little`) and selects MMIO ops tables; RX ping-pong is implemented by flipping `port_index` with `c_rx_pingpong` after each accepted frame.

