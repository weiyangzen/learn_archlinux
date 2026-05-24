# Research: sources/multimedia/sof/src/include/sof/probe/probe.h

Source group: `group-025898-ba1637a53376`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/sof/probe/probe.h`

### Purpose
Public interface for SOF firmware probe subsystem: manages probe lifecycle, probe DMA endpoints (injection/extraction), probe points, and optional log-backend export via probe transport.

### Important symbols and configuration
- `probe_logging_hook_t`: callback signature for consuming emitted log bytes (`uint8_t *buffer`, `size_t length`) and returning `ssize_t`.
- `CONFIG_LOG_BACKEND_SOF_PROBE` (compile-time gate):
  - `log_backend_probe_get(void)`: retrieves probe log backend.
  - `probe_is_backend_configured(void)`: reports backend readiness/configuration.
- `probe_logging_init(probe_logging_hook_t hook)`: initializes logging path through probe backend with a consumer hook.
- Core lifecycle:
  - `probe_init(const struct probe_dma *extraction_probe_dma)`
  - `probe_deinit(void)` (documents `-EINVAL` if probes still active)
- DMA control:
  - `probe_dma_add(uint32_t count, const struct probe_dma *probe_dma)`
  - `probe_dma_info(struct sof_ipc_probe_info_params *data, uint32_t max_size)`
  - `probe_dma_remove(uint32_t count, const uint32_t *stream_tag)`
- Probe point control:
  - `probe_point_add(uint32_t count, const struct probe_point *probe)`
  - `probe_point_info(struct sof_ipc_probe_info_params *data, uint32_t max_size)`
  - `probe_point_remove(uint32_t count, const uint32_t *buffer_id)`
- `probe_get()` inline accessor returns global `struct probe_pdata *` via `sof_get()->probe`.

### Dependencies
- Includes:
  - `<ipc/probe.h>` for IPC data contracts (`probe_dma`, `probe_point`, `sof_ipc_probe_info_params`).
  - `<sys/types.h>` for `ssize_t`, size-related types.
- Implicit dependency on SOF global context (`sof_get()`) and `probe_pdata` definition from other headers.

### Integration role
- Sits at boundary between IPC-driven control plane and internal probe runtime state.
- Exposes APIs likely used by IPC handlers/debug tooling to dynamically attach/detach data taps.
- Bridges logging infrastructure with probe transport when enabled by Kconfig.

### Risks / edge cases
- Ordering/state risks: `probe_deinit()` can fail if resources still in use.
- Optional extraction DMA in `probe_init()` means feature availability is runtime-conditional.
- Caller-owned buffer sizing in `*_info(..., max_size)` can cause truncation/partial replies if mis-sized.
- Count+array APIs require strict validation; mismatch can lead to invalid memory access in implementations.
- Global accessor (`probe_get`) implies shared mutable state and potential concurrency concerns outside this header.

### Study notes
- Next files to inspect for behavior and invariants: probe implementation (`probe.c`), IPC probe handlers, and `ipc/probe.h` structure layouts.
- Verify exact error-code matrix and locking model in implementation, since header documents only partial return semantics.

