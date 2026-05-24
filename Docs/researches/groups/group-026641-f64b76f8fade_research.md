### `sources/security/gnutls/lib/accelerated/x86/coff/sha512-ssse3-x86_64.s`

**Purpose**
- Auto-generated COFF/x86_64 assembly implementing SHA-512 compression (`sha512_block_data_order`) with multiple CPU-specific fast paths.
- Processes SHA-512 message blocks and updates the 8-word hash state in place.

**Important symbols / configuration**
- Entry/variants:
  - `sha512_block_data_order` (dispatcher + scalar core)
  - `sha512_block_data_order_xop`
  - `sha512_block_data_order_avx`
  - `sha512_block_data_order_avx2`
- Runtime CPU dispatch uses `GNUTLS_x86_cpuid_s` bitfields to jump to XOP/AVX/AVX2 shortcuts.
- `K512` table contains SHA-512 round constants (duplicated layout for vectorized schedules), plus endian-shuffle masks used by SIMD paths.
- Windows unwind metadata is explicitly defined:
  - `se_handler`
  - `.pdata` / `.xdata` records for all four routines.

**Dependencies**
- External/global:
  - `GNUTLS_x86_cpuid_s` (capability detection state)
  - `__imp_RtlVirtualUnwind` (SEH unwinding)
- ISA dependencies by path:
  - Scalar path: baseline x86_64 integer ops.
  - XOP path: XMM + XOP encodings (some emitted via `.byte`).
  - AVX path: AVX/SSE vector ops.
  - AVX2 path: YMM + BMI2-style ops (`rorx`, `andn`) and AVX2 schedule machinery.

**Integration role**
- Low-level acceleration backend under GnuTLS `lib/accelerated/x86/coff`.
- Serves the SHA-512 block transform used by higher-level digest/HMAC/TLS code; caller passes state pointer, input pointer, and block count (Windows x64 arg registers are remapped at function start).

**Risks / maintenance concerns**
- Very high complexity and auto-generated structure make manual modification/error review difficult.
- Correctness depends on exact CPUID mask logic; wrong feature gating could execute unsupported instructions.
- XOP path is legacy/rare on modern CPUs, increasing risk of untested code paths.
- ABI-sensitive code (nonvolatile GPR/XMM saves, stack alignment, unwind metadata) can fail catastrophically if altered.
- Timing is mostly data-independent at algorithm level, but this file is performance-first assembly, so side-channel review should still be explicit in security audits.

**Study notes**
- Track state words as rotating `rax,rbx,rcx,rdx,r8,r9,r10,r11` (SHA-512 `a..h` roles).
- Message schedule words are staged on stack (`0..120(%rsp)` lanes) and evolved in 16-word windows.
- AVX/AVX2 paths precompute schedule chunks in vectors; scalar rounds then consume words similarly to the base loop.
- `vzeroupper` boundaries and XMM save/restore are important for Win64 ABI correctness and mixed SSE/AVX call safety.
