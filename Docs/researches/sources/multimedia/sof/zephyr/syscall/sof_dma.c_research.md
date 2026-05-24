# Research: sources/multimedia/sof/zephyr/syscall/sof_dma.c

Source group: `group-026238-cc2f1fa7698a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/zephyr/syscall/sof_dma.c`

### Purpose
User-space syscall verification layer for SOF DMA operations in Zephyr, compiled only when `CONFIG_SOF_USERSPACE_INTERFACE_DMA` is enabled. It wraps `z_impl_sof_dma_*` calls with pointer/object/permission checks and safe copying of user-provided DMA config data.

### Important symbols and configuration
- `CONFIG_SOF_USERSPACE_INTERFACE_DMA`: full file gated by this Kconfig option.
- `sof_dma_has_access(struct sof_dma *dma)`: checks DMA device object capability via `k_object_is_valid(..., K_OBJ_DRIVER_DMA)`.
- `sof_dma_is_valid(struct sof_dma *dma)`: validates pointer bounds/alignment against `dma_info_get()->dma_array` and enforces access permission.
- `z_vrfy_sof_dma_get(...)`: intentionally calls `z_impl_sof_dma_get()` first, then checks access; releases ref with `z_impl_sof_dma_put()` on denial.
- `deep_copy_dma_blk_cfg_list(struct dma_config *cfg)`: allocates kernel-side block list, copies each user block (`k_usermode_from_copy`), validates source/dest memory access based on `channel_direction`, rewires linked list to kernel memory.
- `z_vrfy_sof_dma_config(...)`: whitelists safe fields from user `dma_config`, deep-copies blocks, calls `z_impl_sof_dma_config`, then frees temporary kernel block array.
- Repeated verifier wrappers for: `put`, `get_attribute`, `request/release_channel`, `start/stop`, `get_status`, `reload`, `suspend/resume`.
- `K_OOPS(...)` used as syscall-failure enforcement path.
- Auto-generated marshalling glue included via `#include <zephyr/syscalls/*_mrsh.c>` per syscall.

### Dependencies
- SOF DMA API: `<sof/lib/dma.h>` (`z_impl_sof_dma_*`, `dma_info_get`, `struct sof_dma`).
- Zephyr kernel/syscall internals:
  - `<zephyr/kernel.h>`
  - `<zephyr/internal/syscall_handler.h>`
  - `K_OOPS`, `K_SYSCALL_MEMORY_READ/WRITE`, `k_usermode_from_copy`, `k_object_is_valid`.
- Memory allocators: `rmalloc`/`rfree` for kernel-side temporary copies.

### Integration role
Acts as the trust boundary between user threads and SOF DMA kernel implementation:
- Ensures user cannot pass arbitrary `sof_dma*` pointers.
- Enforces per-thread access permissions to DMA device objects.
- Converts user-linked DMA block structures into validated kernel-owned copies before hardware-facing config.

### Risks / edge cases
- `z_vrfy_sof_dma_get` deliberately executes lookup before argument validation; safe only if implementation remains robust to untrusted args.
- `deep_copy_dma_blk_cfg_list` relies on `block_count` coherence with linked-list length; loop has overrun guard (`i > block_count`) but malformed lists still trigger failure path.
- Memory access validation focuses on src/dst buffers; TODO notes missing FIFO/peripheral/host endpoint access checks.
- Direction-dependent checks assume `channel_direction` semantics are complete/stable; unknown direction fails closed.
- Temporary allocation uses contiguous array and manual next-pointer rewiring; bugs here could break transfer chaining.

### Study notes
- Good reference for Zephyr syscall verifier pattern: `z_vrfy_*` + `K_OOPS` + `_mrsh.c` includes.
- Security-relevant pattern: copy-in + field whitelisting + deep copy of nested user pointers.
- Compare with other SOF syscall files to see consistency of object validation and reference-release behavior.

