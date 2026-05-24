# Research: sources/security/gnutls/lib/accelerated/x86/macosx/sha256-ssse3-x86.s

Source group: `group-026648-fd0c3b7c164d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/lib/accelerated/x86/macosx/sha256-ssse3-x86.s`
- **Purpose**: 32-bit macOS x86 SHA-256 compression routine (`_sha256_block_data_order`) for processing message blocks and updating the 8-word state.
- **Important symbols/config**:  
  - Entry: `_sha256_block_data_order`.  
  - Constant table: `L001K256` (64 SHA-256 round constants + shuffle helpers + ASCII signature).  
  - Multiple internal round styles are present (`L00300_15`, `L00416_63`, `..._shrd`, `L008unrolled`), indicating generated alternatives for rotate/schedule/throughput tuning.
- **Dependencies**: pure hand-written/generated assembly, AT&T syntax, x86 integer instructions (`rorl`, `bswap`, `shrdl`, `adcl`-style carry behavior via paired ops), System V/macOS underscore symbol naming.
- **Integration role**: low-level backend called by higher SHA-256 code in GnuTLS accelerated path; consumes block stream and mutates chaining state in place.
- **Risks**: extremely hard to audit/modify; stack-offset-heavy logic is fragile; correctness bugs are catastrophic for digest interoperability; legacy 32-bit path may receive less testing.
- **Study notes**: loop termination uses known K constants as sentinels (`3248222580`, `3329325298`); code performs explicit big-endian load conversion (`bswap`) and keeps a circular message schedule on stack.

### FILE: `sources/security/gnutls/lib/accelerated/x86/macosx/sha256-ssse3-x86_64.s`
- **Purpose**: 64-bit macOS SHA-256 block compressor with runtime CPU dispatch across scalar, SSSE3, AVX, AVX2, and SHA extensions.
- **Important symbols/config**:  
  - Entry: `_sha256_block_data_order`.  
  - CPU feature source: `_GNUTLS_x86_cpuid_s`.  
  - Dispatch targets: `_shaext_shortcut`, `L$avx2_shortcut`, `L$avx_shortcut`, `L$ssse3_shortcut`, plus scalar fallback.  
  - Constant table `K256` includes duplicated vectors and byte-shuffle masks used by SIMD paths.
- **Dependencies**: x86_64 ISA variants (SSSE3/AVX/AVX2/SHA-NI), vector instructions (`pshufb`, `vpaddd`, `sha256rnds2` via encoded bytes), ABI-compliant callee-save handling, `vzeroupper` for AVX transitions.
- **Integration role**: primary high-performance SHA-256 backend on x86_64 macOS; central dispatch point for selecting best available implementation at runtime.
- **Risks**: CPUID mask logic must stay correct across CPUs/virtualized environments; many codepaths increase verification burden; encoded opcodes (`.byte`) reduce readability/tooling support; AVX state handling bugs can hurt performance/correctness.
- **Study notes**: constants are laid out for vectorized message schedule/round batching; SHAEXT path is compact and structurally distinct from SSSE3/AVX2 macro-unrolled scalar-mixed loops.

### FILE: `sources/security/gnutls/lib/accelerated/x86/macosx/sha512-ssse3-x86.s`
- **Purpose**: 32-bit macOS x86 SHA-512 compression routine (`_sha512_block_data_order`) processing 128-byte blocks.
- **Important symbols/config**:  
  - Entry: `_sha512_block_data_order`.  
  - Constant table: `L001K512` (80 SHA-512 round constants split into 32-bit halves + shuffle helpers + ASCII signature).  
  - Main loops: `L002loop_x86`, `L00300_15_x86`, `L00416_79_x86`.
- **Dependencies**: 32-bit integer core using paired 32-bit words to emulate 64-bit SHA-512 math (`addl`/`adcl`, split rotates/shifts), explicit endian swaps, heavy stack workspace.
- **Integration role**: accelerated SHA-512 block transform for legacy x86 builds; updates 512-bit hash state in place.
- **Risks**: high complexity from 64-bit emulation on 32-bit ISA; carry/rotate bugs are subtle; maintenance cost is very high; likely low execution coverage on modern systems.
- **Study notes**: this is a good reference for how SHA-512’s 64-bit schedule/round functions are decomposed into 32-bit operations; constants and control flow are generator-shaped, not human-optimized for readability.

