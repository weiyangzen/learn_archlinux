# Research: sources/multimedia/sof/src/platform/imx95/include/platform/lib/mailbox.h

Source group: `group-026000-6f44e7d60b15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/imx95/include/platform/lib/clk.h`

**Purpose**
Platform clock configuration surface for i.MX95 SOF port: exposes CPU clock limits and clock init entrypoint.

**Important symbols / configuration**
- `CLK_MAX_CPU_HZ 800000000`: hard upper CPU frequency cap (800 MHz).
- `CPU_DEFAULT_IDX 0`, `NUM_CPU_FREQ 1`: only one CPU frequency profile currently defined.
- `NUM_CLOCKS 1`: single clock domain exposed at this layer.
- `void platform_clock_init(struct sof *sof);`: platform hook for clock setup during bring-up.

**Dependencies**
- Forward declaration `struct sof;` avoids pulling larger headers.
- Enforced include contract: only valid when included via `sof/lib/clk.h` (`__SOF_LIB_CLK_H__` gate).

**Integration role**
- Feeds generic SOF clock subsystem with platform constants and init implementation contract.
- Signals a minimal/early-stage port with fixed clocking assumptions.

**Risks**
- Single-frequency model may block DVFS/power tuning features expected by common SOF paths.
- Hardcoded max/default values can drift from silicon/firmware clock tree reality.

**Study notes**
- Locate `platform_clock_init()` implementation and confirm actual programmed PLL/divider state matches these constants.
- Check whether other SOF components assume `NUM_CPU_FREQ > 1`.

---

### FILE: `sources/multimedia/sof/src/platform/imx95/include/platform/lib/dma.h`

**Purpose**
Placeholder platform DMA header for i.MX95.

**Important symbols / configuration**
- No DMA symbols defined; only a TODO comment: `/* TODO: remove me whenever possible */`.
- Include guard requires inclusion through `sof/lib/dma.h` (`__SOF_LIB_DMA_H__`).

**Dependencies**
- Depends on higher-level SOF include flow; no direct type/function dependencies yet.

**Integration role**
- Satisfies expected platform header presence for SOF build structure, even without platform-specific DMA content.

**Risks**
- Empty platform DMA contract can hide missing platform specialization until runtime/feature expansion.
- TODO indicates technical debt and potential future include-path churn.

**Study notes**
- Verify whether DMA config is inherited entirely from common code or another i.MX95-specific location.
- Track callers expecting platform DMA macros/types that may currently be absent.

---

### FILE: `sources/multimedia/sof/src/platform/imx95/include/platform/lib/mailbox.h`

**Purpose**
Defines i.MX95 mailbox memory map (host inbox, DSP outbox, stream region) for host-DSP message exchange.

**Important symbols / configuration**
- Inbox: `MAILBOX_HOSTBOX_BASE 0x86000000`, `MAILBOX_HOSTBOX_SIZE 0x1000`, offset `0`.
- Outbox: `MAILBOX_DSPBOX_BASE 0x86001000`, `MAILBOX_DSPBOX_SIZE 0x1000`, offset chained from hostbox.
- Stream: `MAILBOX_STREAM_BASE 0x86002000`, `MAILBOX_STREAM_SIZE 0x1000`, offset chained from dspbox.
- Alignment requirement documented: all regions 32-byte aligned for cache maintenance safety.
- Include contract enforced via `__SOF_LIB_MAILBOX_H__`.

**Dependencies**
- Consumed by generic SOF mailbox logic via platform include indirection.
- Coupled to cache-line operations behavior (alignment note).

**Integration role**
- Supplies platform-specific shared-memory layout used by IPC paths and stream data exchange.

**Risks**
- Header comment table lists older/different base addresses (`0x8fffd000` range) than macros (`0x86000000` range): documentation/config mismatch risk.
- Hardcoded physical addresses require strict consistency with linker/MMU/firmware memory map.

**Study notes**
- Validate runtime memory map source of truth (DT, ROM config, linker script, platform init code).
- Confirm cache maintenance granularity matches 32-byte alignment assumption on target core.

---

### FILE: `sources/multimedia/sof/src/platform/imx95/include/platform/lib/memory.h`

**Purpose**
Defines platform memory/cache translation behavior and small memory constants for i.MX95 SOF.

**Important symbols / configuration**
- `PLATFORM_DCACHE_ALIGN DCACHE_LINE_SIZE` (from `<rtos/cache.h>`).
- Address conversion macros are identity:
  - `uncache_to_cache`, `cache_to_uncache`, `cache_to_uncache_init`
  - `host_to_local`, `local_to_host`
- `is_uncached(address) 0`: no uncached region classification via this macro.
- `HEAPMEM_SIZE 0x00010000` (64 KiB heap memory size constant).
- `MU_BASE 0x42440000UL`: Message Unit base (comment: “WAKEUP domain MU7 side B”).
- `platform_shared_get(void *ptr, int bytes)` returns `ptr` unchanged.

**Dependencies**
- Requires `<rtos/cache.h>` for cache line size.
- Included through `sof/lib/memory.h` only (`__SOF_LIB_MEMORY_H__`).

**Integration role**
- Declares a flat/no-translation memory model to upper SOF layers.
- Provides base constants used by shared-memory and inter-processor communication setup.

**Risks**
- Identity mapping assumptions can break if MMU/cache policy changes or host/DSP address spaces diverge.
- `is_uncached` always false may be unsafe if uncached windows are introduced later.
- `platform_shared_get` ignores `bytes`, so no bounds/sanity behavior at this layer.

**Study notes**
- Cross-check with MPU/MMU setup and linker memory regions to ensure identity macros are valid.
- Trace `HEAPMEM_SIZE` consumer paths for memory pressure/fragmentation sensitivity.
- Verify `MU_BASE` consistency with low-level IPC driver register map.

