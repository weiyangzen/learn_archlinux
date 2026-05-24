# Research: sources/security/openssl/crypto/aes/asm/vpaes-loongarch64.pl

Source group: `group-026816-6961d32d6597`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/aes/asm/bsaes-x86_64.pl`
**Purpose**
- Perl/perlasm generator for SSSE3 bit-sliced AES on x86_64 (`bsaes`), optimized for 8-block parallel processing.
- Implements encrypt/decrypt cores plus mode wrappers (CBC decrypt path, CTR32 blocks, XTS enc/dec; optional ECB code is compiled out via `$ecb=0`).

**Important symbols/configuration**
- Front-end config: `$flavour`, `$output`, `$win64`, translator lookup (`x86_64-xlate.pl`).
- Core primitives: `Sbox`, `InvSbox`, `Inv_GF256`, `ShiftRows`, `MixColumns`, `InvMixColumns`, `bitslice`, `swapmove*`.
- Key conversion: `_bsaes_key_convert` transforms conventional `AES_KEY` round keys into bit-sliced layout.
- Main inner kernels: `_bsaes_encrypt8`, `_bsaes_decrypt8`.
- Exported OpenSSL-facing symbols: `ossl_bsaes_cbc_encrypt`, `ossl_bsaes_ctr32_encrypt_blocks`, `ossl_bsaes_xts_encrypt`, `ossl_bsaes_xts_decrypt`.
- Constant tables under `_bsaes_const` (`.LBS*`, `.LSR*`, `.LADD*`, tweak constants, masks).
- Win64-only SEH/unwind handler `se_handler` + `.pdata/.xdata`.

**Dependencies**
- SSSE3/SSE shuffle and logic instructions.
- External fallbacks/helpers: `asm_AES_encrypt`, `asm_AES_decrypt`, `asm_AES_cbc_encrypt`.
- Assumes OpenSSL `AES_KEY` layout (`rounds` at offset `240`).

**Integration role**
- High-throughput software AES backend for systems without AES-NI (or for specific mode paths), integrated into OpenSSL’s asm dispatch layer.
- Bridges OpenSSL’s standard key schedule to bit-sliced execution at call time.

**Risks / study notes**
- Very ABI- and layout-sensitive (stack frames, register saves, Win64 unwind metadata, `AES_KEY` offsets).
- Large amount of lane reordering; correctness depends on exact permutation conventions between rounds/modes.
- Variable-length tail handling in CBC/CTR/XTS is complex and easy to regress.
- Good study path: `_bsaes_key_convert` → `_bsaes_encrypt8/_decrypt8` → one wrapper (CTR or XTS) → constants table mapping.

---

### `sources/security/openssl/crypto/aes/asm/vpaes-armv8.pl`
**Purpose**
- ARMv8 NEON adaptation of VPAES (vector-permutation AES), constant-time software AES for CPUs lacking crypto extensions.

**Important symbols/configuration**
- Translator setup via `arm-xlate.pl`; includes `arch/arm_arch.h`.
- Preheat/load routines: `_vpaes_encrypt_preheat`, `_vpaes_decrypt_preheat`.
- Core round engines: `_vpaes_encrypt_core`, `_vpaes_decrypt_core` and 2-block variants (`*_2x`).
- Key schedule pipeline: `_vpaes_key_preheat`, `_vpaes_schedule_core`, `_vpaes_schedule_round`, `_vpaes_schedule_mangle`, `_vpaes_schedule_transform`.
- Public APIs: `vpaes_encrypt/decrypt`, `vpaes_set_encrypt_key`, `vpaes_set_decrypt_key`, `vpaes_cbc_encrypt`, `vpaes_ecb_encrypt`.
- Large constant block `_vpaes_consts` (`Lk_*` tables for transforms, S-box decomposition, decryption mix terms, key schedule).

**Dependencies**
- AArch64 NEON table-lookup ops (`tbl`) and byte-lane ops.
- OpenSSL ABI macros (`AARCH64_SIGN_LINK_REGISTER`, `AARCH64_VALIDATE_LINK_REGISTER`).
- Assumes `AES_KEY->rounds` at offset `240`.

**Integration role**
- Software constant-time AES backend in OpenSSL for ARM64 targets where AES instructions are unavailable or not selected.

**Risks / study notes**
- Heavy register pressure and hand-optimized scheduling; fragile to edits.
- Correctness hinges on table consistency across encrypt/decrypt and key schedule transforms.
- Wrapper branching (`cbc` direction, 1x/2x paths) adds edge-case surface.
- Study path: constants (`Lk_*`) → preheat registers → encrypt core top/middle/last round pattern.

---

### `sources/security/openssl/crypto/aes/asm/vpaes-loongarch64.pl`
**Purpose**
- LoongArch64 LSX vector adaptation of VPAES, generating assembly directly from Perl text templates.

**Important symbols/configuration**
- Register naming maps for GPR/VR upfront; output file chosen from final arg.
- Core functions: `_vpaes_encrypt_core`, `_vpaes_decrypt_core`.
- Key schedule: `_vpaes_schedule_core`, `_vpaes_schedule_round`, `_vpaes_schedule_mangle`, `_vpaes_schedule_transform`, `_vpaes_schedule_192_smear`.
- Setup/helper: `_vpaes_preheat`.
- Public interfaces: `vpaes_set_encrypt_key`, `vpaes_set_decrypt_key`, `vpaes_encrypt`, `vpaes_decrypt`, `vpaes_cbc_encrypt`.
- Constants section defines full VPAES tables (`Lk_*`).

**Dependencies**
- LoongArch64 LSX vector instruction set (`vshuf.b`, `vxor.v`, etc.).
- OpenSSL `AES_KEY` rounds-offset convention (`240`).

**Integration role**
- Architecture-specific constant-time software AES backend for LoongArch64 builds of OpenSSL.

**Risks / study notes**
- Manual stack/register save/restore and calling conventions are dense; ABI mistakes are high-risk.
- Many `la.local`/offset-based table loads; relocation/alignment assumptions matter.
- CBC path only handles full blocks (`len` reduced by 16 loop), as expected for EVP-style callers.
- Study path: `_vpaes_preheat` register contract → core encrypt/decrypt flow → schedule generation.

---

### `sources/security/openssl/crypto/aes/asm/vpaes-ppc.pl`
**Purpose**
- Perlasm generator for PowerPC AltiVec VPAES (constant-time), with 32/64-bit and endian-aware emission logic.

**Important symbols/configuration**
- `$flavour` controls 32 vs 64 ABI (`$SIZE_T`, save/restore ops), and endianness transformations.
- Uses `ppc-xlate.pl`; builds constants table with tagged conversion hints (`?inv`, `?rev`, `?asis`).
- Core funcs: `_vpaes_encrypt_core`, `_vpaes_decrypt_core`, schedule helpers, `_vpaes_preheat`.
- Public symbols: `.vpaes_encrypt`, `.vpaes_decrypt`, `.vpaes_set_encrypt_key`, `.vpaes_set_decrypt_key`, `.vpaes_cbc_encrypt`.
- Unaligned input/output handling is explicit (permute masks, byte stores).

**Dependencies**
- AltiVec/VMX instructions and PPC ABI variants.
- Endianness-specific instruction rewrites in Perl post-processing.
- OpenSSL key layout (`rounds` field use).

**Integration role**
- PPC software constant-time AES implementation plugged into OpenSSL’s low-level AES asm path.

**Risks / study notes**
- Endian rewrite machinery is subtle; small template changes can break LE/BE symmetry.
- Extensive manual state spilling (v20-v31, `vrsave`) raises portability/maintenance risk.
- CBC unaligned path is intricate and worth targeted validation.
- Study path: inspect post-processing rules (`?` prefixes) before reading emitted logic.

---

### `sources/security/openssl/crypto/aes/asm/vpaes-x86.pl`
**Purpose**
- 32-bit x86 SSSE3 VPAES perlasm generator, intended as near drop-in replacement for older `aes-586` path.

**Important symbols/configuration**
- Uses `x86asm.pl` framework (`asm_init`, label/data emit helpers).
- Defines static VPAES tables via offsets (`$k_*`) anchored at `_vpaes_consts`.
- Core primitives: `_vpaes_preheat`, `_vpaes_encrypt_core`, `_vpaes_decrypt_core`, schedule helpers.
- Exposed APIs: `vpaes_set_encrypt_key`, `vpaes_set_decrypt_key`, `vpaes_encrypt`, `vpaes_decrypt`, `vpaes_cbc_encrypt`.
- Handles unaligned loads/stores with shuffle masks; per-call stack realignment/allocation.

**Dependencies**
- SSSE3 (`pshufb`) availability.
- x86asm/perlasm toolchain and OpenSSL build glue.
- `AES_KEY` structure convention (round count/offset usage in generated code paths).

**Integration role**
- Constant-time software AES backend for 32-bit x86 builds when hardware AES is absent/unselected.

**Risks / study notes**
- CBC comment notes partial-vector behavior differences (EVP calling assumptions).
- PIC-style constant addressing and manual stack juggling are easy regression points.
- Alignment/permutation correctness is central; tail cases should be tested carefully.

---

### `sources/security/openssl/crypto/aes/asm/vpaes-x86_64.pl`
**Purpose**
- x86_64 SSSE3 VPAES perlasm generator for OpenSSL, optimized constant-time software AES.

**Important symbols/configuration**
- Translator setup via `x86_64-xlate.pl`; `$flavour/$output` parsing; `$win64` gates ABI-specific code.
- Core: `_vpaes_preheat`, `_vpaes_encrypt_core`, `_vpaes_decrypt_core`.
- Key schedule: `_vpaes_schedule_core`, `_vpaes_schedule_round`, `_vpaes_schedule_mangle`, `_vpaes_schedule_transform`, `_vpaes_schedule_192_smear`.
- Public APIs: `vpaes_set_encrypt_key`, `vpaes_set_decrypt_key`, `vpaes_encrypt`, `vpaes_decrypt`, `vpaes_cbc_encrypt`.
- Embedded constants `_vpaes_consts` (`.Lk_*` families for forward/decrypt/key schedule transforms).
- Win64 adds SEH metadata and `se_handler` with `.pdata/.xdata`.

**Dependencies**
- SSSE3 on x86_64.
- External perlasm translator and platform ABI (SysV vs Win64 save/restore paths).
- Assumes `AES_KEY->rounds` at offset `240`.

**Integration role**
- Main software constant-time AES fallback/alternative backend for 64-bit x86 OpenSSL.

**Risks / study notes**
- Separate Win64 prologue/epilogue + unwind tables are fragile and must stay synchronized with code layout.
- CBC wrapper only full-block loop semantics (as noted in file header context).
- Dense table-driven algebra; best reviewed alongside the original VPAES paper mapping (`inv/ipt/sb*/mc/sr` stages).

