# Research: sources/base-system/btrfs-progs/crypto/crc32c-pcl-intel-asm_64.S

## Purpose
x86_64 assembly implementation of fast CRC32C using interleaved `crc32*` plus PCLMUL reduction.

## Important symbols/config
- Exported symbol: `crc_pcl`.
- `SMALL_SIZE` threshold (200 bytes) routes short buffers to scalar tail logic.
- Algorithm stages: align input to 8-byte, process 3 lanes in parallel, combine with `pclmulqdq` and `K_table`, finish remainder by scalar instructions.
- Large `.rodata` `K_table` holds polynomial reduction constants.

## Dependencies
- x86_64 ISA with CRC instructions and PCLMULQDQ.
- Called from C wrapper in `crc32c.c`.

## Integration role
- Highest-performance CRC32C backend selected when `CPU_FLAG_PCLMUL` is present.

## Risks
- Assembly portability and toolchain syntax compatibility are narrow.
- Any ABI/register convention regression will corrupt results silently.

## Study notes
- Keep whitepaper-derived constants and lane-combine math unchanged unless re-deriving polynomial folding formally.
