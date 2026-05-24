# Research: sources/security/openssl/crypto/aes/asm/aesni-sha256-x86_64.pl

Source group: `group-026812-e800f794bf01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/aes/asm/aes-x86_64.pl`

**Purpose**
- Perl/perlasm generator for software AES on x86_64 (non-AESNI path), including block encrypt/decrypt, key schedule setup, and CBC mode.
- Emits table-driven assembly with multiple micro-optimized variants (`verticalspin`, compact rounds, fast/slow CBC paths).

**Important symbols/config**
- Dispatch/build knobs: `$flavour`, `$output`, `$win64`, `$verticalspin`, `$speed_limit`.
- Core routines: `_x86_64_AES_encrypt`, `_x86_64_AES_decrypt`, `AES_encrypt`, `AES_decrypt`.
- Key APIs: `AES_set_encrypt_key`, `AES_set_decrypt_key`.
- Mode API: `AES_cbc_encrypt` with fast path gated by `OPENSSL_ia32cap_P`, length/alignment checks.
- Large static tables: `.LAES_Te`, `.LAES_Td`, repeated `Te4`/`Td4` copies, `rcon`.

**Dependencies**
- Requires `x86_64-xlate.pl` (perlasm backend translator).
- Depends on OpenSSL ABI/layout assumptions (e.g., rounds at offset `240` in `AES_KEY`).
- Uses CPUID capability global `OPENSSL_ia32cap_P` in CBC path.
- Win64 path depends on SEH unwind data (`.pdata/.xdata`, `RtlVirtualUnwind`).

**Integration role**
- Backend implementation for legacy/table AES operations and CBC when AESNI or other accelerated paths are not used.
- Exposes public symbol names expected by OpenSSL core (`AES_encrypt`, `AES_decrypt`, key setup, CBC).

**Risks**
- Extremely architecture/ABI-sensitive: register allocation, stack alignment, and hardcoded offsets.
- Table-based AES can be more side-channel-sensitive than dedicated AES instructions.
- Fast/slow CBC split and aliasing-avoidance logic are complex and error-prone to modify.
- Win64 unwind metadata must stay in lockstep with prologue/epilogue edits.

**Study notes**
- Read in layers: `enc*/dec*` round builders -> wrapper entry points -> CBC fast/slow loops.
- Track stack frame comments; many locals are symbolic Perl vars mapped to fixed offsets.
- Repeated `Te4/Td4` copies are intentional for cache-alias avoidance, not duplication mistakes.

---

## FILE: `sources/security/openssl/crypto/aes/asm/aesfx-sparcv9.pl`

**Purpose**
- Generator for SPARCv9 AES using Fujitsu SPARC64 X/X+ crypto instructions (`faes*`), plus key setup, CBC, and CTR helpers.

**Important symbols/config**
- Block ops: `aes_fx_encrypt`, `aes_fx_decrypt`.
- Key schedule: `aes_fx_set_encrypt_key`, `aes_fx_set_decrypt_key` (decrypt key path uses reverse schedule direction via `inc=-1`).
- Modes: `aes_fx_cbc_encrypt`, `aes_fx_ctr32_encrypt_blocks`.
- Alignment helpers: `.Linp_align`, `.Lout_align`, `.Lone`.
- Opcode emitters: `unvis`, `unvis3`, `unfx`, `unfx3src` (manual encoding fallbacks).

**Dependencies**
- Includes `arch/sparc_arch.h`.
- Requires VIS/AES-capable SPARC64 X/X+ hardware semantics.
- Relies on explicit opcode encoding to avoid assembler feature flag requirements.

**Integration role**
- SPARC hardware-accelerated AES backend for OpenSSL on supported Fujitsu SPARC systems.
- Provides mode-specific routines used by higher-level EVP plumbing.

**Risks**
- Heavy misalignment handling (`fshiftorx`, partial stores) is subtle and easy to break.
- Manual opcode encoding helpers are correctness-critical; register constraints are strict.
- CBC/CTR “teaser” implementation is optimized but not fully parallelized in all theoretical cases.

**Study notes**
- Follow the data-alignment pipeline first (input/output alignment branches), then round loops.
- Understand `unfx*`/`unvis*` as portability machinery, not algorithm logic.
- Key setup code is concise but has distinct 128/192/256 expansion flows.

---

## FILE: `sources/security/openssl/crypto/aes/asm/aesni-mb-x86_64.pl`

**Purpose**
- Generator for multi-buffer AES-NI CBC encrypt/decrypt on x86_64, interleaving independent streams for throughput.

**Important symbols/config**
- Entry points: `aesni_multi_cbc_encrypt`, `aesni_multi_cbc_decrypt`.
- AVX fast paths: `aesni_multi_cbc_encrypt_avx`, `aesni_multi_cbc_decrypt_avx`.
- Runtime/build feature checks: `$avx` probing via toolchain + runtime `OPENSSL_ia32cap_P`.
- Input contract: array of stream descriptors (`inp`, `out`, `blocks`, `iv`), with `num` controlling groups.
- Counter/sink logic on stack cancels completed streams without branch-heavy divergence.

**Dependencies**
- Requires `x86_64-xlate.pl` and `x86_64-support.pl`.
- Depends on AES-NI instruction availability; AVX path gated by CPUID bit.
- Win64 path includes SEH handler and unwind tables.

**Integration role**
- High-throughput backend for parallel CBC workloads (e.g., TLS record batching/independent buffers).
- Complements single-buffer AES paths by exploiting inter-stream ILP.

**Risks**
- Complex pointer/counter/sink orchestration; easy to introduce silent memory-corruption bugs.
- Partial handling comments (“output iv FIX ME!”) indicate delicate caller-side IV expectations.
- Dual SSE/AVX implementations increase maintenance burden and parity risk.
- Toolchain-based `$avx` detection affects emitted code shape at build time.

**Study notes**
- Compare 4x (non-AVX) and 8x (AVX) loops side-by-side; same idea, different register pressure strategy.
- Trace one stream’s lifecycle through `counters`, `sink`, and distance/offload arrays.

---

## FILE: `sources/security/openssl/crypto/aes/asm/aesni-sha1-x86_64.pl`

**Purpose**
- “Stitched” AES-CBC encrypt + SHA1 implementation: interleaves AESNI and SHA1 work to increase pipeline utilization.

**Important symbols/config**
- Top dispatcher: `aesni_cbc_sha1_enc` -> selects `..._ssse3`, `..._avx`, or `..._shaext`.
- Feature flags: `$avx`, `$shaext`; optional `$stitched_decrypt` is disabled (`0`) by default.
- Uses generated SHA round bodies (`body_00_19`, `body_20_39`, `body_40_59`) with inserted AES steps (`$aesenc`).
- Constants in `K_XX_XX`: SHA1 K values + byte-swap mask.

**Dependencies**
- Requires `x86_64-xlate.pl`.
- Runtime dispatch via `OPENSSL_ia32cap_P` (AESNI/SSSE3/AVX/SHA extensions).
- Win64 SEH metadata and handler for each active code path.

**Integration role**
- Performance path for AES-CBC + SHA1 combined processing (historically TLS/HMAC-CBC workloads).
- Avoids separate AES + SHA passes where stitching gives better throughput.

**Risks**
- Very high coupling between SHA schedule mechanics and AES round insertion points.
- Hard to modify safely; small ordering changes can break both correctness and performance.
- Multiple ISA-specific paths must stay functionally equivalent.

**Study notes**
- First understand plain SHA1 loop construction, then inspect where `$aesenc` is injected.
- The file contains custom opcode emitters for SHA/AES mnemonics compatibility with older assemblers.

---

## FILE: `sources/security/openssl/crypto/aes/asm/aesni-sha256-x86_64.pl`

**Purpose**
- Stitched AES-CBC encrypt + SHA256 generator with multiple SIMD/ISA backends (XOP, AVX, AVX2/BMI, SHAEXT).

**Important symbols/config**
- Public entry: `aesni_cbc_sha256_enc`; probes CPU and dispatches to `${func}_xop`, `${func}_avx`, `${func}_avx2`, `${func}_shaext`.
- Build/runtime capability logic: `$avx` level detection from assembler/compiler; runtime bits from `OPENSSL_ia32cap_P`.
- Core tables: `K256` duplicated/layout-optimized for vector schedule updates; includes byte-swap masks and selector masks.
- Complex generated SHA256 body macros (`body_00_15`, `bodyx_00_15`) with woven AES round block (`@aesni_cbc_block`).

**Dependencies**
- Requires `x86_64-xlate.pl`.
- Strong dependence on AESNI + chosen SIMD path support (XOP/AVX/AVX2/SHAEXT).
- Win64 SEH support for all emitted accelerated paths.

**Integration role**
- Optimized combined AES-CBC+SHA256 backend for cipher+MAC style workloads.
- Provides architecture-tuned alternatives to separate AES and SHA passes.

**Risks**
- Most complex of the set: deep macro generation, moving stack frames, and path-specific frame-unwind behavior.
- AVX2 path uses aggressive stack/index choreography; fragile under refactors.
- Feature-gating split between build-time emit decisions and runtime dispatch can complicate portability/debugging.

**Study notes**
- Start with top-level dispatch and one path (AVX) before AVX2/XOP.
- Track `@aesni_cbc_block` injection points to understand AES/SHA overlap scheduling.
- Verify unwind/prologue blocks whenever touching register save/stack layout logic.

