# Research: sources/multimedia/sof/src/platform/intel/cavs/include/cavs/drivers/sideband-ipc.h

Source group: `group-026011-06f43e2df609`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/drivers/mn.h`

- **Purpose**: Register offset/bitfield macros for cAVS M/N divider control (MCLK/BCLK clock divider programming).
- **Important symbols/config**:
  - `MN_MDIVCTRL` control register offset.
  - `MN_MDIVCTRL_M_DIV_ENABLE(x)` per-divider enable bit.
  - `MN_MDIVR(x)` MCLK divider ratio register offset.
  - `MN_MDIV_M_VAL(x)` / `MN_MDIV_N_VAL(x)` BCLK M/N value register offsets.
  - `MCDSS(x)` and `MNDSS(x)` source-select bitfield writers.
  - `MN_SOURCE_CLKS_MASK` (`0x3`) for source-clock clearing in control register.
- **Dependencies**: `#include <rtos/bit.h>` for `BIT`/`SET_BITS`.
- **Integration role**:
  - Low-level platform driver header consumed by a higher wrapper (`platform/drivers/mn.h`), enforced by `__PLATFORM_DRIVERS_MN_H__`.
  - Used where firmware configures audio clocks and divider routing.
- **Risks**:
  - Wrong `x` index can target wrong register stride (`0x4` / `0x8` spacing).
  - `MN_SOURCE_CLKS_MASK` is narrow; misuse outside intended bit positions can clear wrong fields if not shifted properly by caller logic.
  - Direct inclusion triggers compile error by design.
- **Study notes**:
  - Map these offsets to the cAVS clocking block register map before modifying.
  - Trace callsites that combine `MCDSS/MNDSS` with read-modify-write sequences for correctness.

## `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/drivers/sideband-ipc.h`

- **Purpose**: Bit definitions for sideband IPC register layout on cAVS platforms.
- **Important symbols/config**:
  - Busy/done flags: `IPC_DIPCTDR_BUSY`, `IPC_DIPCTDA_DONE`, `IPC_DIPCIDA_DONE`, `IPC_DIPCIDR_BUSY`.
  - Message masks for transport/data registers:
    - Mostly `MASK(30, 0)` for 31-bit payload with top status bit.
    - `IPC_DIPCIDD_MSG_MASK` uses full `MASK(31, 0)`.
  - Interrupt enable bits in `DIPCCTL`: `IPC_DIPCCTL_IPCIDIE`, `IPC_DIPCCTL_IPCTBIE`.
- **Dependencies**: `#include <rtos/bit.h>` for `BIT`/`MASK`.
- **Integration role**:
  - Shared constants for host↔DSP sideband IPC handshake, message extraction, and interrupt control.
  - Central to ack/busy protocol implementation in IPC driver paths.
- **Risks**:
  - Confusing initiator/target direction (`DIPCT*` vs `DIPCI*`) can invert handshake handling.
  - Mixing 31-bit and 32-bit message masks may cause data truncation/flag corruption if applied to wrong register.
- **Study notes**:
  - Review read/write order and barrier usage in IPC handlers where these flags are polled/cleared.
  - Verify how status bit (`bit31`) is preserved/stripped in packing utilities.

## `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/drivers/timestamp.h`

- **Purpose**: Bitfield helpers for local timestamp control/offset fields on cAVS.
- **Important symbols/config**:
  - Control bits: `TS_LOCAL_TSCTRL_NTK_BIT`, `IONTE`, `SIP`, `HHTSE`, `ODTS`.
  - DMA selector field writer: `TS_LOCAL_TSCTRL_CDMAS(x)` (`SET_BITS(4,0,x)`).
  - Offset extractors: `TS_LOCAL_OFFS_FRM` (`GET_BITS(15,12)`), `TS_LOCAL_OFFS_CLK` (`GET_BITS(11,0)`).
- **Dependencies**: `#include <rtos/bit.h>` for `BIT`/`SET_BITS`/`GET_BITS`.
- **Integration role**:
  - Internal platform-driver interface for configuring timestamp source behavior and decoding local offset fields.
  - Inclusion restricted to wrapper (`platform/drivers/timestamp.h`) via `__PLATFORM_DRIVERS_TIMESTAMP_H__`.
- **Risks**:
  - Misinterpreting `GET_BITS` usage pattern (macro-as-mask/extractor style) can break field decode at callsites.
  - Bit toggles likely affect timing observability; incorrect settings can silently skew diagnostics/sync behavior.
- **Study notes**:
  - Confirm actual `GET_BITS` macro semantics in `rtos/bit.h` before refactoring.
  - Cross-check these fields with timestamp register documentation and users in trace/timing code.

