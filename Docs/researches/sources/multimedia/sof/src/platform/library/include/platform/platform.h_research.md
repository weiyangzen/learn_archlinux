# Research: sources/multimedia/sof/src/platform/library/include/platform/platform.h

Source group: `group-026015-4ebe9df52cc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/library/include/platform/platform.h`

**Purpose**
- Platform-level SOF header that defines baseline constants and platform hooks for clocking, IPC send path, idle/wait behavior, panic behavior, and tracing timing/buffer sizes.
- Appears to be a generic/stub implementation under platform library include, guarded to only be included via `sof/platform.h`.

**Important symbols / configuration**
- `PLATFORM_DEFAULT_CLOCK`: defaults audio pipeline clock source to `CLK_CPU(0)`.
- Capacity/time constants:
  - `HOST_PAGE_SIZE = 4096`
  - `PLATFORM_MAX_CHANNELS = 8`
  - `PLATFORM_MAX_STREAMS = 16`
  - `PLATFORM_IPC_DMA_TIMEOUT = 2000`
  - `PLATFORM_DEFAULT_DELAY = 12`
- Trace/DMA behavior:
  - `DMA_TRACE_LOCAL_SIZE = HOST_PAGE_SIZE`
  - `DMA_FLUSH_TRACE_SIZE = (MAILBOX_TRACE_SIZE >> 2)`
  - `DMA_TRACE_PERIOD = 500000`
  - `DMA_TRACE_RESCHEDULE_TIME = 100`
- `HW_CFG_VERSION = 0`
- Inline platform hooks are no-op/stub:
  - `platform_panic(uint32_t)`
  - `platform_wait_for_interrupt(int level)`
  - `ipc_platform_send_msg(const struct ipc_msg *)` returns `0`
  - `ipc_platform_send_msg_direct(const struct ipc_msg *)` no-op

**Dependencies**
- Includes: `<rtos/wait.h>`, `<rtos/clk.h>`, `<sof/lib/mailbox.h>`, `<stdint.h>`.
- Forward declarations: `struct ipc_msg`, `struct timer`.
- Relies on `MAILBOX_TRACE_SIZE` and `CLK_CPU()` macro from included headers.

**Integration role**
- Acts as a platform abstraction boundary: common SOF code can call these names without platform-specific conditionals.
- Inclusion guard pattern enforces include path discipline (`__SOF_PLATFORM_H__` must already be defined).

**Risks / gotchas**
- Stubbed inline functions can silently mask missing platform implementation if this header is used where real platform overrides are expected.
- Hard-coded limits (`MAX_CHANNELS`, `MAX_STREAMS`, timeout/period values) may diverge from actual hardware capability.
- `DMA_FLUSH_TRACE_SIZE` depends on `MAILBOX_TRACE_SIZE` semantics; mismatches could affect panic-trace completeness.

**Study notes**
- Verify where real platform-specific replacements are provided (if any) and how this header is selected in build variants.
- Trace all references to `ipc_platform_send_msg*` and `platform_wait_for_interrupt` to confirm whether stubs are acceptable in this target.
- Cross-check these constants against SoC-specific platform headers/config to identify override points.

