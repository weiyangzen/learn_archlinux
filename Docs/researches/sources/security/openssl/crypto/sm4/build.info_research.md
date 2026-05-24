# Research: sources/security/openssl/crypto/sm4/build.info

Source group: `group-026927-3716c2c175d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/sm4/build.info`

**Purpose**
- OpenSSL build recipe for SM4: selects portable C plus optional arch-specific assembly, and propagates feature defines across crypto/provider libraries.

**Important symbols / configuration**
- `LIBS=../../libcrypto`: binds this directory’s objects to `libcrypto`.
- `IF[{- !$disabled{asm} -}]`: enables asm path only when asm is not disabled.
- Arch mappings:
- `$SM4DEF_aarch64=SM4_ASM VPSM4_ASM`, `$SM4ASM_aarch64=...`
- `$SM4DEF_riscv64=SM4_ASM`, `$SM4ASM_riscv64=...`
- `$SM4DEF_x86_64=SM4_ASM`, `$SM4ASM_x86_64=...`
- `IF[$SM4ASM_{- $target{asm_arch} -}]`: picks asm sources/defines for the active target arch.
- `SOURCE[../../libcrypto]= $SM4ASM sm4.c`: always builds `sm4.c`; adds asm when selected.
- `DEFINE[...]=$SM4DEF` for `libcrypto`, `libfips.a`, `libdefault.a`, and conditionally `liblegacy.a` when `module && shared`.
- `GENERATE[...] = asm/*.pl`: Perl generators produce final assembler files.

**Dependencies**
- OpenSSL unified build system variable expansion/conditionals.
- Perl asm generators under `asm/`.
- Target assembler/toolchain support per arch.

**Integration role**
- Keeps SM4 capability flags consistent across core crypto and providers, avoiding provider/libcrypto feature skew.
- Controls whether optimized asm objects are compiled and which macros gate asm-dependent code paths.

**Risks**
- If `asm_arch` naming mismatches expected keys, asm silently drops to C path.
- Define propagation bugs can cause provider/libcrypto behavior mismatch or missing asm codepaths.
- `liblegacy.a` conditional is subtle; wrong `module/shared` combination could duplicate or omit needed defines.
- Generated asm adds build-time dependency on Perl scripts and assembler feature availability.

**Study notes**
- Trace how `SM4_ASM`/`VPSM4_ASM` are consumed in SM4 dispatch code (outside this file).
- Validate builds across `no-asm`, `shared+module`, and static-only configurations.
- Check target matrix for aarch64 SVE/crypto extension assumptions behind `VPSM4_ASM`.

---

## FILE: `sources/security/openssl/crypto/sm4/sm4.c`

**Purpose**
- Portable C implementation of SM4 key schedule, block encryption, and block decryption.

**Important symbols / configuration**
- Core constants/tables:
- `SM4_S[256]`: S-box.
- `SM4_SBOX_T0..T3[256]`: precomputed combined substitution/linear-transform tables for faster rounds.
- Helpers:
- `rotl`, `load_u32_be`, `store_u32_be` (big-endian block word I/O).
- `SM4_T_non_lin_sub`, `SM4_T_slow`, `SM4_T`, `SM4_key_sub`.
- Key schedule:
- `ossl_sm4_set_key(const uint8_t *key, SM4_KEY *ks)`.
- Uses SM4 `FK` and `CK` constants; fills `ks->rk[32]` (`SM4_KEY_SCHEDULE` rounds).
- Round macro:
- `SM4_RNDS(...)` performs 4 rounds at a time.
- Block ops:
- `ossl_sm4_encrypt(...)` and `ossl_sm4_decrypt(...)`.
- First/last 4-round groups use `SM4_T_slow`; middle groups use table-based `SM4_T`.

**Dependencies**
- Headers: `<openssl/e_os2.h>`, `"crypto/sm4.h"`.
- Types/macros from `sm4.h`: `SM4_KEY`, `SM4_KEY_SCHEDULE`, public/internal prototypes.

**Integration role**
- Acts as baseline/portable SM4 engine in `libcrypto`.
- Coexists with optional asm implementations selected at build time; provides correctness fallback and shared API symbols.

**Risks**
- Table lookups (`SM4_T`) are generally not fully constant-time; only first/last groups use slower byte-wise path for partial cache side-channel hardening.
- No local null-pointer/length checks; relies on callers to provide valid 16-byte block/key buffers and initialized `SM4_KEY`.
- Macro-heavy round code is performant but harder to audit for subtle ordering mistakes.

**Study notes**
- Verify against official SM4 test vectors for both encrypt/decrypt and round-key generation.
- Compare timing/side-channel properties between `SM4_T_slow` and `SM4_T` rationale.
- Confirm expected endian behavior via `load/store_u32_be` and final word reversal (`B3..B0`) semantics.

