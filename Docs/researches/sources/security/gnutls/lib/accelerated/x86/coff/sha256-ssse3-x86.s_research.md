# Research: sources/security/gnutls/lib/accelerated/x86/coff/sha256-ssse3-x86.s

Source group: `group-026640-705578e8f656`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/accelerated/x86/coff/sha256-ssse3-x86.s`

- **Purpose**: 32-bit COFF x86 implementation of SHA-256 block compression (`_sha256_block_data_order`), optimized and auto-generated from Andy Polyakov/OpenSSL-style perlasm.
- **Important symbols/config**:
  - Entry: `_sha256_block_data_order`.
  - Constant table: `.L001K256` (64 SHA-256 round constants), plus byte-shuffle helpers and an identifying string.
  - Multiple round-body labels exist: `.L002loop`, `.L005loop_shrd`, `.L008unrolled` (different scheduling/rotation strategies in the generated output).
  - Stack is force-aligned to 64 bytes (`andl $-64,%esp`), with custom frame layout.
- **Dependencies**:
  - GNU assembler AT&T syntax with COFF directives (`.def`, `.scl`, `.type`).
  - Caller must pass standard SHA-256 state pointer + input pointer + block count semantics used by GnuTLS/OpenSSL-compatible glue.
- **Integration role**: low-level backend routine used by x86 accelerated hashing path; updates 8-word SHA-256 state in place for each 64-byte block.
- **Risks**:
  - Extremely fragile to manual edits (auto-generated, heavy stack/register aliasing).
  - Hard to audit correctness due non-obvious loop controls (e.g., round progress inferred via constant comparisons instead of simple counters in some paths).
  - Potential ABI/alignment breakage if surrounding call conventions change.
- **Study notes**:
  - Track state words (`a..h`) through `%eax/%ebx/%ecx/%edx/...` reuse.
  - Message words are byte-swapped on load (`bswap`) then expanded on stack.
  - Compare `rorl` and `shrdl` variants to understand how generator emits alternative rotate implementations.

---

### `sources/security/gnutls/lib/accelerated/x86/coff/sha256-ssse3-x86_64.s`

- **Purpose**: 64-bit COFF SHA-256 dispatcher + implementations for scalar, SSSE3, AVX, AVX2, and SHA-NI (`sha256_block_data_order` family).
- **Important symbols/config**:
  - Main entry: `sha256_block_data_order`.
  - Variant entries: `sha256_block_data_order_shaext`, `_ssse3`, `_avx`, `_avx2`.
  - Runtime dispatch reads `GNUTLS_x86_cpuid_s` and jumps to best available path (`_shaext_shortcut`, `.Lavx2_shortcut`, `.Lavx_shortcut`, `.Lssse3_shortcut`).
  - Shared constant table `K256` includes SHA-256 constants, shuffle masks, and marker bytes used by SIMD loops.
  - Windows SEH metadata and handlers: `se_handler`, `shaext_handler`, `.pdata`, `.xdata`.
- **Dependencies**:
  - GnuTLS CPU feature detection state (`GNUTLS_x86_cpuid_s`).
  - x86_64 Windows ABI/SEH conventions (saved non-volatiles + unwind tables must match exact prologue/epilogue).
  - SIMD/ISA availability (SSSE3/AVX/AVX2/SHA extensions).
- **Integration role**: primary high-performance SHA-256 compression engine on x86_64 COFF targets; single symbol dispatches to ISA-tuned backend at runtime.
- **Risks**:
  - CPUID mis-detection can cause illegal instruction faults (especially AVX/AVX2/SHA paths).
  - Unwind metadata mismatch would break exception unwinding/debugging on Windows.
  - Very high maintenance cost due size/complexity and mixed scalar/SIMD code in one generated unit.
- **Study notes**:
  - Start from dispatch logic and CPUID bit masks, then inspect one path at a time.
  - SHAEXT path uses SHA-NI opcodes encoded partly as `.byte`; SSSE3/AVX/AVX2 paths build message schedule with shuffle/align ops and run scalar state updates.
  - `vzeroupper` placement is intentional around AVX-family code to avoid transition penalties.

---

### `sources/security/gnutls/lib/accelerated/x86/coff/sha512-ssse3-x86.s`

- **Purpose**: 32-bit COFF x86 SHA-512 block compression (`_sha512_block_data_order`) using 64-bit arithmetic emulated with 32-bit register pairs.
- **Important symbols/config**:
  - Entry: `_sha512_block_data_order`.
  - Constant table: `.L001K512` contains 80 SHA-512 64-bit constants split as two `.long` words each, plus helper constants and signature bytes.
  - Processes 128-byte blocks (`shll $7,%eax`), with large temporary stack workspace for schedule/state.
  - Round loops: `.L00300_15_x86` then `.L00416_79_x86` (first 16 rounds + expanded rounds).
- **Dependencies**:
  - GNU as AT&T + COFF symbol directives.
  - External caller contracts for SHA-512 state/input/block count.
- **Integration role**: x86 accelerated SHA-512 compression primitive for GnuTLS hashing/MAC internals on 32-bit COFF builds.
- **Risks**:
  - Pairwise 32-bit emulation of 64-bit rotates/add-with-carry is error-prone and difficult to verify manually.
  - Loop control uses table-byte sentinels (`cmpb` against constant bytes), which is compact but opaque.
  - Performance/compatibility sensitive to stack alignment and calling convention assumptions.
- **Study notes**:
  - Treat each 64-bit value as `(hi, lo)` register pair and follow `addl/adcl` chains.
  - Message block is loaded as big-endian via repeated `bswap` on 32-bit limbs.
  - Mapping constants to rounds is easiest by indexing `.L001K512` entries in pairs.

