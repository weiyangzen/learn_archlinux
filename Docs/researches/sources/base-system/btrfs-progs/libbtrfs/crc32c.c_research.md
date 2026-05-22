# Research: sources/base-system/btrfs-progs/libbtrfs/crc32c.c

## Purpose
Implements CRC32C calculation used by libbtrfs, with a portable table-based path and an x86_64 SSE4.2 hardware-accelerated path selected at runtime.

## Important Symbols / Config
- `__crc32c_le(...)`: baseline software CRC32C (little-endian polynomial table).
- `crc32c_le(...)`: public entry that chooses software path for unaligned buffers, otherwise dispatches through `crc_function`.
- `crc32c_optimization_init()`: probes CPU capability and switches `crc_function` to hardware routine when available.
- `crc32c_intel_probe()`, `do_cpuid(...)`: detect SSE4.2 CRC instruction support (`ECX bit 20`).
- `crc32c_table[256]`: static precomputed reflected CRC32C lookup table.

## Dependencies
- Header: `libbtrfs/crc32c.h`.
- Standard: `<inttypes.h>`.
- Inline assembly and x86_64-only opcode sequences for hardware path.

## Integration Role
Foundational checksum primitive used by higher-level stream and metadata logic; notably `send-stream.c` uses `crc32c(...)` for send command integrity validation.

## Risks
- Runtime feature flags (`crc32c_probed`, `crc32c_intel_available`) are plain globals, not synchronized; benign for repeated init but not strongly thread-safe.
- Hardware path depends on architecture-specific inline asm and assumptions about `unsigned long` width (`SCALE_F`).
- Performance optimization is bypassed for unaligned buffers by design.

## Study Notes
- The implementation is copied from kernel logic and keeps reflected CRC behavior.
- Dispatch pattern is simple: default function pointer to software, optional upgrade after probe.
- Good entry points for debugging checksum mismatches: `read_cmd()` in send stream consumer + `crc32c_le()` here.
