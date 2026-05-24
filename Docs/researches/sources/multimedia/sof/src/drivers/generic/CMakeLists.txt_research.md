# Research: sources/multimedia/sof/src/drivers/generic/CMakeLists.txt

Source group: `group-025839-4fa8124a2551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/drivers/generic/CMakeLists.txt`

### Purpose
Build-gates the generic dummy DMA driver so it is only compiled when `CONFIG_DUMMY_DMA` is enabled.

### Important symbols/configuration
- `CONFIG_DUMMY_DMA`: feature toggle.
- `add_local_sources(sof dummy-dma.c)`: wires the implementation into the `sof` target.

### Dependencies
- CMake build system and Kconfig-driven config export.

### Integration role
- Acts as the entry point connecting Kconfig to source inclusion for this driver.

### Risks
- If `CONFIG_DUMMY_DMA` is disabled on a platform that relies on software DMA fallback, no generic dummy DMA implementation is linked.

### Study notes
- Verify where `CONFIG_DUMMY_DMA` is selected in platform/Kconfig to understand when this fallback is active.

---

## FILE: `sources/multimedia/sof/src/drivers/generic/dummy-dma.c`

### Purpose
Implements a software DMA controller that performs synchronous memcpy-based transfers across scatter-gather (SG) elements, intended for platforms where DSP can directly access host buffers.

### Important symbols/configuration
- `struct dma_chan_pdata`: per-channel runtime state (`elems`, SG index/progress, `r_pos/w_pos`, `cyclic`).
- `dummy_dma_copy_crt_elem()`: copies from current SG element with cache maintenance.
- `dummy_dma_do_copies()`: loops element copies to satisfy requested bytes.
- `dummy_dma_set_config()`: validates direction and binds SG descriptor array.
- `dummy_dma_ops`: exported vtable integrating with SOF DMA framework.
- `DUMMY_DMA_BUFFER_PERIOD_COUNT` and `dummy_dma_get_attribute()`: reports DMA attributes.
- Directions enforced: `SOF_DMA_DIR_HMEM_TO_LMEM` / `SOF_DMA_DIR_LMEM_TO_HMEM`.

### Dependencies
- SOF DMA abstractions: `struct dma`, `struct dma_chan_data`, `dma_ops`, notifier API.
- RTOS primitives: spinlocks, atomics, allocators.
- Cache APIs: `dcache_invalidate_region()`, `dcache_writeback_region()`.
- Secure memcpy: `memcpy_s`.
- Timing/logging: `sof_cycle_get_64()`, trace module/UUID macros.

### Integration role
- Registered as a DMA backend via `dummy_dma_ops`.
- Channel lifecycle: `probe` allocates channel array + private data, `channel_get/put` manage allocation state, `remove` frees resources.
- Transfer notification: `dummy_dma_copy()` emits `NOTIFIER_ID_DMA_COPY` after synchronous copy so higher layers (e.g., host path) can consume progress.

### Risks
- No real IRQ context: callbacks run in process context, which may differ from timing/locking assumptions of hardware DMA users.
- `r_pos`/`w_pos` are exposed in status but never updated here, so status positions may be stale/non-informative.
- `dummy_dma_get_data_size()` sets only one of `*avail`/`*free` based on direction; caller must not assume both are written.
- Relies on SG `src/dest` being valid physical-accessible addresses; comments explicitly tie correctness to host page-table setup.
- `ch->elems` stores pointer to `config->elem_array`; correctness depends on descriptor lifetime contract outside this file.

### Study notes
- Cross-check DMA contract in SOF core (`dma_copy`, `get_data_size`, status semantics) to confirm expected `r_pos/w_pos` behavior.
- Review host DMA users to confirm output parameter initialization expectations for `get_data_size()`.
- Validate how/where `CONFIG_HOST_PTABLE` and SG descriptor lifetimes are guaranteed.

