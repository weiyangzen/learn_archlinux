### `sources/security/gnutls/lib/accelerated/x86/elf/sha512-ssse3-x86_64.s`

**Purpose**
- Auto-generated x86_64 assembly implementing SHA-512 block compression (`sha512_block_data_order`) with multiple CPU-specific fast paths.
- Processes message blocks and updates the 8-word SHA-512 state in place.

**Important symbols / configuration**
- `sha512_block_data_order`: public entry point; does runtime feature dispatch.
- `sha512_block_data_order_xop`, `_avx`, `_avx2`: specialized implementations.
- `K512`: SHA-512 round constants table, duplicated/arranged for vectorized lanes; also contains byte-shuffle mask used for endian swap.
- `GNUTLS_x86_cpuid_s` (global data): precomputed CPU capability flags used by hardcoded bitmask checks (`2048`, `296`, `1073741824`, `268435968`, etc.) to select code path.
- Uses `vzeroupper` in vector paths to avoid AVX/SSE transition penalties.

**Dependencies**
- GNU assembler AT&T syntax, SysV x86_64 calling convention.
- Requires external CPUID feature initialization (`GNUTLS_x86_cpuid_s`) from elsewhere in GnuTLS.
- Relies on x86 ISA extensions depending on path: scalar baseline, XOP, AVX, AVX2 (and AVX2 path uses `rorx`/BMI2-style ops).

**Integration role**
- Low-level hot-path primitive for SHA-512 hashing in GnuTLS accelerated crypto backend.
- Likely called by higher-level digest/HMAC/TLS transcript code via the exported symbol, with CPU dispatch hidden inside this routine.

**Risks**
- Very high maintenance/debug cost: huge auto-generated assembly with opaque control flow and magic constants.
- Portability risk: tight coupling to specific assembler/ABI/CPU-feature assumptions.
- Correctness risk if CPUID flags are miscomputed upstream (wrong path selection can crash on unsupported instructions).
- Reviewability risk: difficult manual auditing for subtle arithmetic/state bugs.

**Study notes**
- State words map to GPRs (`rax, rbx, rcx, rdx, r8-r11`) and are accumulated back into context each block.
- Message schedule words are staged on stack (`0..120(%rsp)` windows); later rounds derive `W[t]` from prior words with rotate/shift mixes.
- AVX/XOP paths vectorize schedule generation and byte-swapping (`vpshufb`), while scalar GPR logic still performs core round state updates.
- AVX2 path is the most complex: dual-lane scheduling with large aligned stack workspace and heavy unrolling for throughput.
