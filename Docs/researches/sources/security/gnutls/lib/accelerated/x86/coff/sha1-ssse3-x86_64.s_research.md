# Research: sources/security/gnutls/lib/accelerated/x86/coff/sha1-ssse3-x86_64.s

Source group: `group-026639-99620b0274f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/accelerated/x86/coff/e_padlock-x86_64.s`
- **Purpose**: VIA PadLock hardware acceleration backend (AES modes, RNG `xstore`, SHA helpers) for Win64/COFF.
- **Key symbols/config**:
  - Capability/context: `padlock_capability`, `padlock_verify_context`, `_padlock_verify_ctx`, `padlock_reload_key`, `.Lpadlock_saved_context`.
  - AES/RNG/hash ops: `padlock_aes_block`, `padlock_xstore`, `padlock_sha{1,256,512}_{oneshot,blocks}`.
  - Cipher modes: `padlock_{ecb,cbc,cfb,ofb,ctr32}_encrypt`.
  - Uses hardcoded CPUID vendor/leaf constants and raw opcode bytes for PadLock instructions.
- **Dependencies**: Win64 calling convention, VIA CPU features, fixed context layout offsets, COFF SEH labels.
- **Integration role**: Optional fast path selected only on supported VIA CPUs; otherwise higher-level code should use generic/SSE paths.
- **Risks**:
  - Very hardware-specific and rare today.
  - Complex alignment/page-boundary/staging-buffer logic in mode functions.
  - Context/key reload behavior depends on subtle flag/context checks.
- **Study notes**: Start with `padlock_capability` and `padlock_ctr32_encrypt` (most complex mode path), then compare simpler `padlock_aes_block`.

### `sources/security/gnutls/lib/accelerated/x86/coff/ghash-x86_64.s`
- **Purpose**: GHASH core for GCM with multiple implementations: table-based (`4bit`) and carryless-multiply (`clmul`/`avx`).
- **Key symbols/config**:
  - Table path: `gcm_gmult_4bit`, `gcm_ghash_4bit`.
  - CLMUL path: `gcm_init_clmul`, `gcm_gmult_clmul`, `gcm_ghash_clmul`.
  - AVX path: `gcm_init_avx`, `gcm_gmult_avx` (jumps to clmul core), `gcm_ghash_avx`.
  - Constants: `.Lbswap_mask`, `.L0x1c2_polynomial`, `.Lrem_4bit`, `.Lrem_8bit`, `.L7_mask*`.
  - Uses `GNUTLS_x86_cpuid_s` to gate optimized loops.
- **Dependencies**: PCLMULQDQ/AVX CPU features, global CPUID cache, Win64 SEH (`se_handler`, `.pdata/.xdata`).
- **Integration role**: Authentication subroutine for AES-GCM; init builds multiplication tables/powers of H used by gmult/ghash.
- **Risks**:
  - Table-based fallback has data-dependent table accesses (timing-sensitivity concern on some targets).
  - Very complex SIMD/loop structure and unwind metadata coupling.
- **Study notes**: Read in order `gcm_init_*` → `gcm_gmult_*` → `gcm_ghash_*`; constants section explains reduction math.

### `sources/security/gnutls/lib/accelerated/x86/coff/sha1-ssse3-x86.s`
- **Purpose**: 32-bit SHA-1 compression function (`_sha1_block_data_order`) for COFF.
- **Key symbols/config**:
  - Single exported function `_sha1_block_data_order`.
  - Fully unrolled 80-round scalar integer schedule/rounds (uses `bswap`, rotates, constants inline via immediates).
- **Dependencies**: 32-bit x86 ABI stack arguments/state layout.
- **Integration role**: Legacy x86 SHA-1 block transform backend.
- **Risks**:
  - No runtime SIMD dispatch here despite filename.
  - Large hand-unrolled scalar code is hard to audit/modify.
  - SHA-1 is cryptographically deprecated (still used for legacy protocol pieces only).
- **Study notes**: Map the comment markers (`00_15`, `16_19`, `20_39`, `40_59`) to standard SHA-1 round groups.

### `sources/security/gnutls/lib/accelerated/x86/coff/sha1-ssse3-x86_64.s`
- **Purpose**: Main Win64 SHA-1 backend with runtime dispatch across scalar/SHAEXT/SSSE3/AVX/AVX2 implementations.
- **Key symbols/config**:
  - Entry dispatcher: `sha1_block_data_order`.
  - Variant cores: `sha1_block_data_order_shaext`, `_ssse3`, `_avx`, `_avx2`, plus scalar `.Lialu`.
  - Feature selection via `GNUTLS_x86_cpuid_s` bit tests/masks.
  - Constants table `K_XX_XX` includes SHA-1 K values and byte-shuffle masks.
  - SEH handlers: `se_handler`, `shaext_handler`, `ssse3_handler` + unwind sections.
- **Dependencies**: CPUID cache globals; CPU support for SHA-NI/SSSE3/AVX/AVX2; Win64 unwind conventions.
- **Integration role**: High-performance SHA-1 compression path automatically picking best ISA at runtime.
- **Risks**:
  - Dispatch correctness depends on magic mask values.
  - Multiple prologue/epilogue shapes tied to custom unwind handlers.
  - Higher maintenance/debug cost due to many codepaths.
- **Study notes**: Validate dispatch conditions first, then inspect one vector path (`_ssse3` or `_avx2`) against scalar output invariants.

### `sources/security/gnutls/lib/accelerated/x86/coff/sha256-avx-x86_64.s`
- **Purpose**: `sha256_multi_block` multi-buffer SHA-256 compression for Win64, processing up to 4 streams in SIMD lanes.
- **Key symbols/config**:
  - Export: `sha256_multi_block`.
  - Uses lane-packed message words (`movd`+`punpck*`+`pshufb`) and shared round constants in `K256`.
  - `.Lpbswap` for endian conversion.
  - Scheduler-style loop loads per-lane pointers/lengths from a fixed job layout in `rsi`.
- **Dependencies**: Win64 ABI, SIMD integer instructions (notably `pshufb`), fixed descriptor layout assumptions.
- **Integration role**: Throughput path for parallel SHA-256 workloads (e.g., batching independent blocks).
- **Risks**:
  - Hardcoded structure offsets and lane bookkeeping are brittle.
  - Very large hand-optimized loop with many interdependent state registers.
  - Error-prone to refactor without exhaustive vector/scalar equivalence tests.
- **Study notes**: Understand input descriptor layout first, then follow `Loop_grande` (job selection) separately from `Loop`/`Loop_16_xx` (compression math).

