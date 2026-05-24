## `sources/security/openssl/crypto/poly1305/asm/poly1305-x86.pl`

- **Purpose**
  - Perl perlasm generator for 32-bit x86 Poly1305 assembly, emitting scalar (`IALU`) plus SIMD backends (`SSE2`, optional `AVX2`) and runtime dispatch stubs.
  - Implements core entrypoints: `poly1305_init`, `poly1305_blocks`, `poly1305_emit`, plus SIMD-specialized variants.

- **Important symbols/config**
  - Build-time feature probing sets `$sse2` and `$avx` from compiler/assembler versions and flags (`-DOPENSSL_IA32_SSE2`, GNU as/NASM/clang checks).
  - Runtime CPU dispatch uses `OPENSSL_ia32cap_P` and fills function table (`blocks`, `emit`) in `poly1305_init`.
  - Context layout is explicitly encoded and switches between radix forms:
    - scalar path uses base-2^32 limbs for hash/key,
    - SSE2/AVX2 path uses base-2^26 and precomputed key powers table (`r^1..r^4` plus `5*r` variants).
  - Key internal helpers/macros: `pmuladd`, `pmuladd_alt`, `lazy_reduction`, input splat/load helpers.

- **Dependencies**
  - `x86asm.pl` perlasm framework and assembler toolchain behavior.
  - OpenSSL CPU capability global `OPENSSL_ia32cap_P`.
  - Calling convention glue from perlasm macros (`wparam`, PIC helpers, labels).

- **Integration role**
  - Provides high-performance Poly1305 block processing used by higher-level OpenSSL AEAD/MAC code on 32-bit x86.
  - Keeps ABI-stable top-level symbols while internally selecting best backend by CPU capability and message length.

- **Risks / maintenance hotspots**
  - Extremely stateful mixed-radix logic (`is_base2_26`) can break correctness if transitions are changed.
  - Toolchain feature detection is heuristic; false negatives/positives can route to slower or incompatible codegen.
  - SIMD paths rely on strict stack alignment and carefully arranged scratch layouts; subtle edits can cause crashes/corruption.
  - High complexity of reduction/multiplication scheduling makes review difficult and regression-prone.

- **Study notes**
  - Read in order: `poly1305_init` dispatch → scalar `poly1305_blocks`/`emit` baseline → `_poly1305_init_sse2` table construction → `_poly1305_blocks_sse2`/`_avx2`.
  - Track radix conversion points and where `padbit` is injected; those are key correctness anchors.


## `sources/security/openssl/crypto/poly1305/asm/poly1305-x86_64.pl`

- **Purpose**
  - Perl generator for x86_64 Poly1305 assembly with multiple optimized backends: scalar, AVX, AVX2, AVX-512, and (non-Windows) IFMA/VPMADD52 base-2^44 path.
  - Also emits helper routines `xor128_encrypt_n_pad` / `xor128_decrypt_n_pad` used by ChaCha20-Poly1305 style flows.

- **Important symbols/config**
  - Build-time capability gating via `$avx` from assembler/compiler/NASM/ML64 probes determines which code paths are emitted.
  - Runtime dispatch in `poly1305_init` selects `poly1305_blocks*`/`emit*` via `OPENSSL_ia32cap_P`.
  - Core scalar routine uses 3-limb base-2^64 representation; AVX-family paths switch to base-2^26 with precomputed power tables.
  - Advanced path:
    - `poly1305_blocks_avx512` for wide parallel lanes,
    - `poly1305_blocks_vpmadd52*` + `poly1305_emit_base2_44` for IFMA (base-2^44) processing.
  - Windows-specific SEH metadata/handlers (`se_handler`, `avx_handler`, `.pdata/.xdata`) are generated for unwind safety.

- **Dependencies**
  - `x86_64-xlate.pl` translation backend, assembler feature level, platform ABI flavor (`elf`, `nasm`, `masm`, `mingw`).
  - OpenSSL CPU capability vector `OPENSSL_ia32cap_P`.
  - ABI/calling-convention split logic for Win64 vs SysV throughout.

- **Integration role**
  - Primary x86_64 Poly1305 engine in OpenSSL, feeding MAC/AEAD implementations with architecture-specific acceleration and transparent runtime dispatch.
  - Unifies many microarchitectural strategies behind stable exported symbols (`poly1305_init/blocks/emit`).

- **Risks / maintenance hotspots**
  - Large multi-path file with nested feature gates; easy to introduce path-specific bugs not exercised on all CPUs/assemblers.
  - Base conversion boundaries (2^64↔2^26 and 2^44 IFMA path) are correctness-critical and hard to validate by inspection.
  - Windows unwind tables must stay synchronized with prologue/epilogue labels; mismatches can break exception handling.
  - Heavy use of manual instruction scheduling and lane permutations raises regression risk during refactors/toolchain updates.

- **Study notes**
  - Start from dispatch flow in `poly1305_init`, then inspect scalar `poly1305_blocks` as reference semantics.
  - Next, read AVX/AVX2 loops for data-lane strategy, then AVX-512 and VPMADD52 sections as incremental specialization.
  - Keep a map of context layouts per path; this file intentionally reuses fields differently across representations.
