# Research: sources/multimedia/sof/src/platform/qemu_xtensa/include/platform/platform.h

Source group: `group-026078-541f9c07dacf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/qemu_xtensa/include/platform/platform.h`

**Purpose**
- Provides a minimal/dummy platform definition for the `qemu_xtensa` target in SOF.
- Supplies required platform macros and a platform IPC hook so generic code can compile for this emulated platform.

**Important symbols / configuration**
- `PLATFORM_CORE_COUNT 1`: single-core assumption.
- `PLATFORM_MAX_CHANNELS 8`: channel-cap limit.
- `PLATFORM_MAX_STREAMS 8`: stream-cap limit.
- `HW_CFG_VERSION 0x010000`: hardware config version constant.
- `DMA_TRACE_LOCAL_SIZE HOST_PAGE_SIZE`: trace buffer size bound to host page size macro.
- `ipc_platform_send_msg_direct(const struct ipc_msg *msg)`: inline stub, intentionally empty (no direct-send behavior).
- `struct ipc_msg;`: forward declaration only.

**Dependencies**
- Relies on `HOST_PAGE_SIZE` being defined elsewhere in included build headers.
- Assumes `struct ipc_msg` full definition is available where needed (only pointer used here).
- Standard include-guard pattern; no other local includes.

**Integration role**
- Acts as a platform adaptation shim for `qemu_xtensa`, satisfying expected platform API surface with placeholder behavior.
- Likely used by common IPC/DMA/stream code paths during emulation/testing where real hardware mechanisms are unavailable.

**Risks**
- `ipc_platform_send_msg_direct()` is a silent no-op: direct IPC send attempts may appear successful but do nothing.
- Hardcoded limits (`1` core, `8` channels/streams) may diverge from real or future emulation configs.
- `DMA_TRACE_LOCAL_SIZE` correctness depends on external `HOST_PAGE_SIZE`; mismatch can affect trace buffering behavior.

**Study notes**
- Treat this header as a stub contract, not a hardware-accurate implementation.
- When debugging IPC behavior on `qemu_xtensa`, verify whether callers expect side effects from direct-send.
- Cross-check where `HOST_PAGE_SIZE` is defined for this target to confirm effective `DMA_TRACE_LOCAL_SIZE`.

