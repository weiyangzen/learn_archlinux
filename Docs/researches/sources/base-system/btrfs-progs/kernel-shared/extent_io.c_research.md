# Research: `sources/base-system/btrfs-progs/kernel-shared/extent_io.c`

## Purpose
Provides userspace extent-buffer memory/cache management plus logical-to-physical disk I/O helpers (including RAID56 recovery/write parity paths) and buffer dirty-state tracking.

## Important Symbols / Config
- Cache lifecycle: `extent_buffer_init_cache()`, `extent_buffer_free_cache()`, `trim_extent_buffer_cache()`.
- Allocation/free paths: `alloc_extent_buffer()`, `alloc_dummy_extent_buffer()`, `free_extent_buffer*()`.
- I/O: `read_data_from_disk()`, `write_data_to_disk()`, `read_raid56()`.
- Dirty tracking: `set_extent_buffer_dirty()`, `btrfs_clear_buffer_dirty()`.
- Byte/bit operations: `extent_buffer_bitmap_set()`, `extent_buffer_bitmap_clear()`, `extent_buffer_test_bit()`.
- Utility copy/mem routines over extent buffers: `read_extent_buffer()`, `write_extent_buffer()`, `copy_extent_buffer*()`, `memmove_extent_buffer()`.

## Dependencies
- Depends on block mapping (`btrfs_map_block`), device IO wrappers (`btrfs_pread/pwrite`), RAID56 library (`raid56_recov`, `write_raid56_with_parity`), and extent-cache tree infra.

## Integration Role
- Shared foundation used by tree/item manipulation code; most metadata reads/writes flow through `extent_buffer` abstractions.
- Connects filesystem logical addresses to stripe/device offsets and handles mirror/parity repair semantics.

## Risks
- Refcount/cache handling can leak or underflow if callers misuse `extent_buffer_get/free` symmetry.
- RAID56 recovery assumes repair context (`mirror > 1`) and full-stripe rebuild behavior.
- Dirty-bit handling must match transaction lifetime, otherwise dirty-eb leak warnings appear.

## Study Notes
- `alloc_dummy_extent_buffer()` intentionally avoids cache insertion for superblock-style operations and fuzz safety.
- Read/write loops carefully adjust mapped length and chunk across multiple stripes.
