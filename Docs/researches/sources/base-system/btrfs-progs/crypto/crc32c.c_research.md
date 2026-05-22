# Research: sources/base-system/btrfs-progs/crypto/crc32c.c

## Purpose
CRC32C implementation hub: reference table path plus x86 runtime-accelerated backends.

## Important symbols/config
- Dispatch pointer: `crc32c_impl` initialized to `crc32c_ref`.
- x86 backends: `crc32c_sse42` (CRC instruction), `crc32c_pcl` wrapper around `crc_pcl`.
- Runtime selector: `crc32c_init_accel()` chooses PCLMUL, then SSE4.2, else reference.
- Public API: `crc32c_le(seed, data, length)` with unaligned-buffer fallback to reference.
- Static 256-entry `crc32c_table` for software fallback.

## Dependencies
- `crypto/crc32c.h`, `common/cpu-utils.h`, optional `crc_pcl` asm symbol.

## Integration role
- Used directly by hash abstraction (`hash_crc32c`) and performance/vector test tools.

## Risks
- Alignment check forces fallback for unaligned buffers, affecting benchmark interpretation.
- Architecture-conditional code path differences can complicate reproducibility.

## Study notes
- Dispatch depends on `cpu_detect_flags()` being called before use in test tools and app init flow.
