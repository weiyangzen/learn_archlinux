# Research: sources/multimedia/sof/src/platform/mt8365/include/platform/lib/pm_runtime.h

Source group: `group-026060-4ccd4b6d5bdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/mt8365/include/platform/lib/clk.h`
- **Purpose:** MT8365 platform clock definitions for SOF: CPU frequency limits/defaults, clock mux selections, PLL register addresses, and clock-init API.
- **Important symbols/config:** `CPU_DEFAULT_IDX=4`, `CLK_DEFAULT_CPU_HZ=600000000`, `CLK_SUSPEND_CPU_HZ=26000000`, `NUM_CPU_FREQ=5`, `platform_clock_init(struct sof *sof)`. Register map constants: `REG_APMIXDSYS_BASE`, `REG_TOPCKGEN_BASE`, `DSPPLL_CON*`, `ULPLL_CON*`, `CLK_CFG_*`. Mux enums: `mux_id_t`, `mux_26m_t`, `DSP_HW_DSP_CLK`.
- **Dependencies:** `<stdint.h>`, `struct sof` forward declaration, and `BIT()` macro from broader SOF headers (not defined here).
- **Integration role:** Supplies platform values used by generic SOF clock framework (`sof/lib/clk.h`) and low-level clock-control code for MT8365 boot/perf/suspend transitions.
- **Risks:** Hardcoded MMIO addresses and frequencies can desync from silicon/bootloader settings; `NUM_CPU_FREQ`/indices must match any frequency tables in implementation; misuse outside wrapper include is blocked via `__SOF_LIB_CLK_H__`.
- **Study notes:** Confirm where `platform_clock_init()` and actual mux/PLL programming live; verify mapping from `DSPPLL_*MHZ` selectors to real rates and divider states.

### FILE: `sources/multimedia/sof/src/platform/mt8365/include/platform/lib/cpu.h`
- **Purpose:** Minimal CPU platform header defining primary DSP core identity.
- **Important symbols/config:** `PLATFORM_PRIMARY_CORE_ID 0`.
- **Dependencies:** Only inclusion contract via `__SOF_LIB_CPU_H__`.
- **Integration role:** Lets generic SOF CPU/core logic know MT8365 boot/owner core ID.
- **Risks:** Assumes single-core boot model; if SMP/topology changes, this constant alone is insufficient.
- **Study notes:** Check other MT8365 core-topology headers/runtime code for SMP assumptions consistency.

### FILE: `sources/multimedia/sof/src/platform/mt8365/include/platform/lib/dai.h`
- **Purpose:** Placeholder MT8365 DAI platform header (currently no platform-specific DAI definitions).
- **Important symbols/config:** None beyond include guards.
- **Dependencies:** Only wrapper include contract `__SOF_LIB_DAI_H__`.
- **Integration role:** Satisfies platform header structure expected by SOF, likely relying on common DAI definitions elsewhere.
- **Risks:** Empty header may hide missing MT8365-specific DAI tuning/macros if future code expects them.
- **Study notes:** Trace DAI implementation path for MT8365 to ensure all required platform constants are defined in other files.

### FILE: `sources/multimedia/sof/src/platform/mt8365/include/platform/lib/dma.h`
- **Purpose:** MT8365 DMA platform constants and IRQ helper macros.
- **Important symbols/config:** `PLATFORM_NUM_DMACS=2`, `PLATFORM_MAX_DMA_CHAN=32`, DMA IDs `DMA_ID_AFE_MEMIF=0`, `DMA_ID_HOST=1`, channel IRQ aliases `dma_chan_irq()`/`dma_chan_irq_name()` forwarding to DMA-level IRQ.
- **Dependencies:** Expects `dma_irq()` and `dma_irq_name()` from common DMA framework.
- **Integration role:** Connects platform DMA inventory/IDs to generic SOF DMA scheduling and interrupt handling.
- **Risks:** Channel IRQ macros ignore `chan`, implying per-controller IRQ model; wrong assumption would break per-channel interrupt logic.
- **Study notes:** Verify MT8365 DMA driver uses shared IRQ per DMA device and aligns IDs with probe/registration order.

### FILE: `sources/multimedia/sof/src/platform/mt8365/include/platform/lib/mailbox.h`
- **Purpose:** Mailbox memory mapping (inbox/outbox/debug/trace/exception/stream) plus debug software register read/write helpers and host IRQ trigger APIs.
- **Important symbols/config:** Mailbox aliases to SRAM layout (`MAILBOX_*` macros), inline MMIO-like accessors `mailbox_sw_reg_write/read`, IPI op tags `ADSP_IPI_OP_REQ=0x1`, `ADSP_IPI_OP_RSP=0x2`, APIs `trigger_irq_to_host_req/rsp`.
- **Dependencies:** `<sof/lib/memory.h>` for `SRAM_*` bases/sizes, `<stddef.h>`, `<stdint.h>`.
- **Integration role:** Defines firmware-host shared window contract and debug exchange points used by IPC/trace/exception flows.
- **Risks:** No bounds checking in `mailbox_sw_reg_*`; bad offsets can corrupt adjacent regions. Correctness depends tightly on `memory.h` layout consistency with host driver expectations.
- **Study notes:** Validate host-side mailbox offsets/sizes match these constants; locate implementations of IRQ trigger functions for transport details.

### FILE: `sources/multimedia/sof/src/platform/mt8365/include/platform/lib/memory.h`
- **Purpose:** Core MT8365 memory map and heap/mailbox/stack layout definitions for SOF firmware, including DRAM-boot model and address translation stubs.
- **Important symbols/config:** `BOOT_WITH_DRAM`, DRAM/SRAM partitioning (`DRAM_BASE`, `SRAM0_BASE/SIZE`, `SRAM1_BASE/SIZE`), ELF reserved regions (`UUID_ENTRY_ELF_*`, `LOG_ENTRY_ELF_*`, `EXT_MANIFEST_ELF_*`), mailbox regions (`SRAM_OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE`), heap sizing/counts (`HEAP_*`), stack (`SOF_STACK_*`), cache/address helpers (`uncache_to_cache`, `host_to_local`, etc.), `platform_init_memmap()`.
- **Dependencies:** `<rtos/cache.h>`, `<xtensa/config/core-isa.h>`, `struct sof`, and broader SOF config symbols (e.g., `CONFIG_COMP_GOOGLE_RTC_AUDIO_PROCESSING`).
- **Integration role:** Central contract for linker/runtime allocators, IPC mailbox placement, module buffer sizing, and platform memory init.
- **Risks:** Many derived sizes are compile-time arithmetic; any mismatch with linker script or host expectations causes overlap/corruption. Comment inconsistencies exist (e.g., stack comment says 4KB while `SOF_STACK_SIZE` is `0x8000` = 32KB). `SHARED_DATA`/cache stubs assume no SMP/coherency work.
- **Study notes:** Cross-check with linker script and host ABI docs; verify total `SRAM1` consumption margins; audit stale comments referencing other platforms (`mt8195`) for copy-paste drift.

### FILE: `sources/multimedia/sof/src/platform/mt8365/include/platform/lib/pm_runtime.h`
- **Purpose:** Platform PM runtime hooks for MT8365, currently implemented as no-op stubs.
- **Important symbols/config:** Inline APIs `platform_pm_runtime_init/get/put/enable/disable/is_active`; `is_active` always returns `false`.
- **Dependencies:** `<stdint.h>`, `struct pm_runtime_data`; uses `bool` return type (likely provided transitively by the wrapper header context).
- **Integration role:** Satisfies SOF PM runtime interface while effectively disabling platform-specific runtime PM behavior.
- **Risks:** Callers may assume reference counting or active-state semantics that do not exist here; always-false `is_active` can alter power-policy decisions.
- **Study notes:** Check whether MT8365 intentionally lacks runtime PM or this is a bring-up placeholder; inspect generic PM code paths for behavior when platform hooks are inert.

