# Research: sources/multimedia/sof/src/platform/tigerlake/include/platform/lib/mailbox.h

Source group: `group-026082-750adf494505`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/tigerlake/include/platform/lib/mailbox.h`

**Purpose**  
Tiger Lake platform shim header for mailbox support. It does not define mailbox layout itself; it forwards to `cavs/lib/mailbox.h`.

**Important symbols/configuration**  
- Inclusion contract: only valid when `__SOF_LIB_MAILBOX_H__` is already defined.
- Local include guard: `__PLATFORM_LIB_MAILBOX_H__`.
- Hard failure path: `#error "This file shouldn't be included from outside of sof/lib/mailbox.h"`.

**Dependencies**  
- `#include <cavs/lib/mailbox.h>`.

**Integration role**  
Acts as a platform-level indirection layer so common SOF mailbox API (`sof/lib/mailbox.h`) can pull the correct hardware-family backend (cAVS here).

**Risks**  
- Direct include from arbitrary code will intentionally break build.
- Very thin wrapper means any platform mismatch must be handled in `cavs/lib/mailbox.h`, not here.

**Study notes**  
- Read together with `sof/lib/mailbox.h` to understand include flow.
- Treat this file as policy/guard glue, not implementation.

---

### FILE: `sources/multimedia/sof/src/platform/tigerlake/include/platform/lib/memory.h`

**Purpose**  
Primary Tiger Lake DSP memory map/config header: MMIO base addresses, SRAM windows, firmware placement, heap/stack sizing, boot-loader regions, and L1 cache/memory control constants.

**Important symbols/configuration**  
- Inclusion contract: requires `__SOF_LIB_MEMORY_H__`; guarded by `__PLATFORM_LIB_MEMORY_H__`.
- Backend/OS layering:
  - Includes `cavs/lib/memory.h` and `sof/lib/cpu.h`.
  - Under `__ZEPHYR__`, prefers SoC definitions via `adsp_memory.h`.
- Major address domains:
  - Control/MMIO blocks (`SHIM_BASE`, `IPC_HOST_BASE`, `IRQ_BASE`, DMA/SSP/DMIC/ALH ranges).
  - HP SRAM layout (`HP_SRAM_BASE`, windowed regions: SW_REG/OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE).
  - LP SRAM layout and multicore alt-reset vector handling.
  - Firmware and ELF marker regions (`SOF_FW_START`, `UUID_ENTRY_ELF_BASE`, `LOG_ENTRY_ELF_BASE`).
  - Boot loader IMR regions and temporary stack placement.
  - L1 memory/cache register addresses and masks.
- Heap/stack policy is heavily compile-time-configured:
  - Depends on `CONFIG_TRACE`, `CONFIG_CORE_COUNT`, `CONFIG_MULTICORE`, `CONFIG_LP_MEMORY_BANKS`, `CONFIG_COMP_RTNR`, `CONFIG_COMP_GOOGLE_RTC_AUDIO_PROCESSING`, SRAM sizes, etc.
  - Runtime and shared heap sizes are computed from block-count macros.
- Address translation helpers are identity on this platform:
  - `host_to_local(addr)` and `local_to_host(addr)` both return `addr`.

**Dependencies**  
- cAVS base memory definitions (likely provides `HP_SRAM_SIZE`, `LP_SRAM_SIZE`, etc.).
- SOF config system (`CONFIG_*`) and Xtensa ISA/cache macros (`XCHAL_*`, `BIT()`).

**Integration role**  
Central platform contract used by allocators, linker/layout logic, IPC/mailbox windows, DMA drivers, boot flow, and low-level cache/memory init code.

**Risks**  
- High coupling to compile-time config: wrong `CONFIG_*` set can silently distort heap/stack budgets.
- Macro arithmetic chains make overlap/exhaustion bugs possible if upstream sizes change.
- Zephyr/non-Zephyr split can diverge if `adsp_memory.h` and this file drift.
- Identity translation macros are platform-assumptive; reuse on non-identity platforms would be unsafe.

**Study notes**  
- Validate memory-region arithmetic end-to-end with linker script and map file.
- Trace where `HP_SRAM_SIZE`/`LP_SRAM_SIZE` are defined (from included cAVS/SoC headers).
- Cross-check window/base macros against IPC/DMA driver register usage.
- Review config paths (`CONFIG_TRACE`, RTNR options, multicore) to understand actual built layout.

