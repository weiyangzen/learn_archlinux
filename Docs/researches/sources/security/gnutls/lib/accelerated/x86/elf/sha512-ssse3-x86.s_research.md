# Research: sources/security/gnutls/lib/accelerated/x86/elf/sha512-ssse3-x86.s

Source group: `group-026644-9da20e1015ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/accelerated/x86/elf/sha256-ssse3-x86.s`

**Purpose**
- 32-bit x86 ELF implementation of `sha256_block_data_order` (SHA-256 compression over N 64-byte blocks), auto-generated from CRYPTOGAMS/OpenSSL-style sources.
- Implements multiple internal loop forms in one symbol: classic rotate path (`rorl`), `shrdl` variant, and a large fully unrolled path.

**Important symbols/configuration**
- Exported entry: `sha256_block_data_order`.
- Constant table: `.L001K256` (64 SHA-256 round constants), byte-swap masks/metadata string.
- Core loop labels:
  - `.L002loop`, `.L00300_15`, `.L00416_63`
  - alternate: `.L005loop_shrd`, `.L00600_15_shrd`, `.L00716_63_shrd`
  - large unrolled path starts at `.L008unrolled` / `.L009grand_loop`.
- PIC setup via `.L000pic_point` and `%ebp`-relative constant addressing.

**Dependencies**
- Depends on caller/state layout matching SHA-256 state words at `ctx[0..7]`.
- No dynamic CPU feature dispatch in this 32-bit file; selection is compile/generated-code path internal only.
- Integrated by C wrappers in `sha-x86-ssse3.c` (calls symbol directly).

**Integration role**
- Performance backend for SHA-256 in GnuTLS accelerated x86 code paths.
- Consumes block-aligned input in 64-byte chunks; updates state in place.

**Risks**
- Extremely hard to audit/modify safely due to hand-scheduled register/stack choreography and auto-generated style.
- Side-channel profile is mostly data-independent in control flow, but microarchitectural behavior still platform-sensitive.
- Any ABI mismatch (calling convention, stack alignment assumptions) would be catastrophic and silent.

**Study notes**
- Read as three phases: message load+bswap, rounds 0..15, rounds 16..63 with schedule expansion.
- Sentinel constant comparisons (`cmp` against final K constants) terminate round loops.
- For maintainability, treat as generated artifact; verify behavior via known-answer tests rather than manual edits.

---

### `sources/security/gnutls/lib/accelerated/x86/elf/sha256-ssse3-x86_64.s`

**Purpose**
- 64-bit x86 SHA-256 compression implementation with **runtime dispatch** across scalar/SIMD/ISA-specialized backends:
  - generic scalar
  - SSSE3
  - AVX
  - AVX2
  - Intel SHA extensions (`sha256_block_data_order_shaext`)

**Important symbols/configuration**
- Entry: `sha256_block_data_order` loads `GNUTLS_x86_cpuid_s` and dispatches.
- Dispatch labels:
  - `_shaext_shortcut`
  - `.Lavx2_shortcut`
  - `.Lavx_shortcut`
  - `.Lssse3_shortcut`
- Additional implementations:
  - `sha256_block_data_order_shaext`
  - `sha256_block_data_order_ssse3`
  - `sha256_block_data_order_avx`
  - `sha256_block_data_order_avx2`
- Constants in `K256`, including duplicated round constants and shuffle masks.
- Uses `.cfi_*` unwind info and `vzeroupper` in AVX/AVX2 exits.

**Dependencies**
- **Hard dependency on** `GNUTLS_x86_cpuid_s` (from `x86-common.c`), whose layout is OpenSSL-compatible:
  - index 0: leaf1 EDX + GnuTLS Intel marker bit30
  - index 1: leaf1 ECX features (SSSE3/AVX/MOVBE/etc.)
  - index 2: leaf7 EBX features (SHA/AVX2/BMI bits).
- Dispatch constants align with that layout:
  - `536870912` = SHA bit (`bit_SHA`, for SHAEXT path)
  - `296` (`0x128`) = AVX2+BMI1+BMI2 gate used for AVX2 path
  - `1073741824` = Intel marker bit30
  - `268435968` (`0x10000200`) = AVX + SSSE3 mask portion used in AVX gating.
- Called from `sha-x86-ssse3.c` wrapper logic.

**Integration role**
- Primary high-performance SHA-256 block transform for x86_64.
- Centralizes feature probing at function entry, then executes per-ISA inner loops for each block.

**Risks**
- Dispatch correctness depends on `GNUTLS_x86_cpuid_s` initialization and OSXSAVE/XCR0 vetting done earlier in `x86-common.c`.
- Multiple backends increase test matrix burden (same digest output must hold across all dispatches).
- AVX/AVX2 code must preserve ABI + avoid AVX/SSE transition penalties (`vzeroupper` is correctly used).

**Study notes**
- Best read order: dispatch prologue -> scalar baseline -> SHAEXT -> SSSE3 -> AVX -> AVX2.
- SHAEXT section includes raw opcode bytes for SHA-NI instructions; assembler portability reason, not obfuscation.
- The K table duplicates constants to align/vectorize schedule operations and reduce shuffle overhead.

---

### `sources/security/gnutls/lib/accelerated/x86/elf/sha512-ssse3-x86.s`

**Purpose**
- 32-bit x86 ELF implementation of `sha512_block_data_order` (SHA-512 compression over N 128-byte blocks), auto-generated CRYPTOGAMS style.
- Handles 64-bit SHA-512 arithmetic via paired 32-bit words and explicit carry chains.

**Important symbols/configuration**
- Exported symbol: `sha512_block_data_order`.
- Constant table: `.L001K512` (80 SHA-512 round constants as hi/lo 32-bit pairs).
- Main labels:
  - `.L002loop_x86` (block loop/load path)
  - `.L00300_15_x86` (early rounds/schedule seed)
  - `.L00416_79_x86` (remaining rounds with schedule expansion).
- PIC constant addressing via `.L000pic_point` and `%ebp`.

**Dependencies**
- Depends on SHA-512 state layout as 8 x 64-bit words (stored/accessed as 16 x 32-bit halves).
- No runtime CPU-feature dispatch in this file; pure x86 integer path.
- Invoked by SHA wrapper layer (`sha-x86-ssse3.c` declaration and transform call sites).

**Integration role**
- 32-bit accelerated SHA-512 compression backend when x86 accelerated path is selected.
- Processes 128-byte blocks, updates state in place.

**Risks**
- 64-bit operations emulated through `addl/adcl` chains are fragile to any edit; easy to introduce carry bugs.
- Large stack frame and manual scheduling reduce readability and auditability.
- Being auto-generated, hand-fixing should be avoided; regenerate from upstream script/source when possible.

**Study notes**
- Track each 64-bit value as `(lo, hi)` pair through the round macros.
- The schedule sigma and round sigma are decomposed into multiple shifts/xors on split words.
- Verify with cross-arch test vectors (same input across x86 scalar/x86_64/SHAEXT backends) to catch carry/schedule regressions quickly.

