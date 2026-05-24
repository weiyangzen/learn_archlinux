# Research: sources/virtualization-containers/qemu/hw/i3c/mock-i3c-target.c

Source group: `group-036254-6d592889523b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/hw/i3c/Kconfig`
- **Purpose:** Defines build-time feature flags for QEMU I3C support.
- **Important symbols/config:**
  - `I3C`: base toggle.
  - `DW_I3C`: DesignWare controller model toggle.
  - `I3C_DEVICES`: grouping knob for user-pluggable I3C targets.
  - `MOCK_I3C_TARGET`: mock target device; `select I3C`, default `y` when `I3C_DEVICES=y`.
- **Integration role:** Drives which source files are compiled and device types exposed.
- **Risk/study notes:** `DW_I3C` does not visibly `select I3C` here; verify higher-level Kconfig enables consistent dependency closure.

### FILE: `sources/virtualization-containers/qemu/hw/i3c/aspeed_i3c.c`
- **Purpose:** Models ASPEED I3C top-level controller block that hosts multiple DW I3C controller instances.
- **Important symbols/config:**
  - Register definitions for `I3C1..I3C6_REG0/REG1`.
  - `ast2600_i3c_controller_ro[]`: per-register read-only bit masks.
  - `AspeedI3CState.regs`, `devices[]`, MMIO container mapping.
- **Dependencies:** QOM/sysbus, `TYPE_DW_I3C`, `vmstate_dw_i3c`, trace framework, registerfields macros.
- **Integration role:**
  - Exposes global/register-window MMIO.
  - Instantiates 6 DW child controllers and maps them at `0x2000 + i*0x1000`.
  - Saves/restores own regs + child controller VM state.
- **Risks:**
  - Unsupported `I2C_MODE` / `SA_EN` writes only log `LOG_UNIMP`; behavior is partial vs hardware.
  - `aspeed_i3c_read/write` index `regs[addr>>2]` without explicit range checks (depends on memory-region sizing discipline).
- **Study notes:** This file is mainly a wrapper/aggregator; protocol behavior is in `dw-i3c.c` and `core.c`.

### FILE: `sources/virtualization-containers/qemu/hw/i3c/core.c`
- **Purpose:** Core I3C bus/target framework: bus init, address matching, START/STOP flow, CCC handling, IBI hooks, and legacy I2C bridge.
- **Important symbols/config:**
  - `I3CBus` state flags: `broadcast`, `in_entdaa`, `in_ccc`.
  - Target properties: `static-address`, `dcr`, `bcr`, `pid`.
  - CCC handling in `i3c_target_handle_ccc_write/read` (ENTDAA, SETDASA/SETAASA/RSTDAA/SETNEWDA, ENTTM, GETPID/BCR/DCR).
  - `TEST_MODE_PROVISIONED_ID` used during ENTTM+ENTDAA.
- **Dependencies:** QEMU bus/qdev/hotplug APIs, I2C core, trace/logging, I3C type/class contracts from headers.
- **Integration role:**
  - Serves as protocol layer used by controller models (notably DW I3C).
  - Provides helper APIs for creating/realizing targets and routing IBI events via bus class callbacks.
  - Offers legacy I2C passthrough (`legacy_i2c_*`) for mixed-bus behavior.
- **Risks:**
  - Bus scan returns after first matching child, so broadcast/ENTDAA participation is effectively serialized by child order; check fidelity vs spec arbitration behavior.
  - Reserved-address creation only logs guest error; does not block object creation.
- **Study notes:** Key place to understand CCC state machine and where per-target overrides plug in.

### FILE: `sources/virtualization-containers/qemu/hw/i3c/dw-i3c.c`
- **Purpose:** Full DesignWare I3C controller emulation: register model, FIFOs, command/response engine, transfer execution, interrupts, IBI handling, and DAA flows.
- **Important symbols/config:**
  - Large `REG32/FIELD` map for controller CSRs.
  - `dw_i3c_resets[]` and `dw_i3c_ro[]` define reset values and writable masks.
  - FIFO-backed queues: `cmd_queue`, `resp_queue`, `tx_queue`, `rx_queue`, `ibi_queue`, plus `ibi_intermediate_queue`.
  - Command paths: `dw_i3c_transfer_cmd`, `dw_i3c_short_transfer`, `dw_i3c_transfer`, `dw_i3c_addr_assign_cmd`.
  - IBI policy paths: `dw_i3c_handle_hj`, `dw_i3c_handle_ctlr_req`, `dw_i3c_handle_targ_irq`, `dw_i3c_send_disec`.
- **Dependencies:** Core I3C APIs (`i3c_*`, `legacy_i2c_*`), QOM/sysbus/IRQ, migration VMState, FIFO helpers, registerfields/trace.
- **Integration role:**
  - Acts as the active controller connected to `I3CBus`.
  - Exposes IRQ signaling from `INTR_STATUS & INTR_SIGNAL_EN`.
  - Implements command queue protocol (arg+cmd packets) and maps completions/errors into response queue entries.
- **Risks:**
  - `dw_i3c_ibi_queue_reset` and `dw_i3c_rx_queue_reset` update status fields using `resp_queue` depth; likely copy/paste bug (should use respective queue).
  - `dw_i3c_fifo_threshold_from_reg` uses assignment in return expression; works but obscures intent.
  - Multiple reset paths (`dw_i3c_reset` and `dw_i3c_reset_enter`) duplicate initialization logic; divergence risk.
  - Some error paths set HALT/RESUME bits aggressively; guest software compatibility depends on exact hardware semantics.
- **Study notes:** This is the behavioral center for controller-side execution; pair with `core.c` to follow bus-level effects.

### FILE: `sources/virtualization-containers/qemu/hw/i3c/meson.build`
- **Purpose:** Build wiring for I3C sources.
- **Important symbols/config:**
  - Adds `core.c` under `CONFIG_I3C`.
  - Adds `aspeed_i3c.c` under `CONFIG_ASPEED_SOC`.
  - Adds `dw-i3c.c` under `CONFIG_DW_I3C`.
  - Adds mock target under `CONFIG_MOCK_I3C_TARGET`.
  - Final inclusion gated by `CONFIG_I3C`.
- **Integration role:** Ensures only enabled models are compiled/linked into system emulation.
- **Risk/study notes:** Verify Kconfig combinations where `CONFIG_DW_I3C` is set without `CONFIG_I3C`; this file expects `CONFIG_I3C` for final inclusion.

### FILE: `sources/virtualization-containers/qemu/hw/i3c/mock-i3c-target.c`
- **Purpose:** Test/mock I3C target emulating simple buffered storage plus optional IBI generation.
- **Important symbols/config:**
  - Properties: `buf-size`, `ibi-magic-num`.
  - Data path: `mock_i3c_target_tx/rx` with pointer `p_buf`, reset on STOP.
  - CCC subset handlers for common probe/control commands (ENEC/DISEC/GET* etc.).
  - Timer-driven IBI flow: receive magic byte -> schedule timer -> send IBI.
- **Dependencies:** I3C target class hooks, QEMU timers/clock, trace/logging/qdev properties.
- **Integration role:** Provides a deterministic software target for controller bring-up/testing, including IBI and CCC interaction.
- **Risks:**
  - `IBI_DELAY_NS` is `1 * 1000 * 1000` ns (1 ms), but comments say 1 second.
  - CCC read handlers set `*num_read` inconsistently (possible under/over-count semantics in some branches).
- **Study notes:** Good reference implementation for target callbacks (`event/send/recv/handle_ccc_*`) and IBI emission API usage.

### FILE: `sources/virtualization-containers/qemu/hw/i3c/trace-events`
- **Purpose:** Declares tracepoints for ASPEED wrapper, DW controller, I3C core, legacy I2C bridge, and mock target.
- **Important symbols/config:** Events cover MMIO read/write, queue operations, transfers, CCC handling, IBI lifecycle, resets.
- **Dependencies:** Consumed by QEMU trace codegen; referenced by `trace.h`.
- **Integration role:** Primary observability surface for runtime debugging/protocol validation.
- **Risk/study notes:** Section comments have minor naming typos (`dw-i3c,c`, `mock-target.c`) but event names align with source usage.

### FILE: `sources/virtualization-containers/qemu/hw/i3c/trace.h`
- **Purpose:** Local trace include shim.
- **Important symbols/config:** Includes generated header `trace/trace-hw_i3c.h`.
- **Dependencies:** QEMU tracing build pipeline.
- **Integration role:** Single include point used by I3C source files for trace macros.
- **Risk/study notes:** Minimal; correctness depends on trace-events code generation.

