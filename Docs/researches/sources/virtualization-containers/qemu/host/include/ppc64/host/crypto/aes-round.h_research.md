# Research: sources/virtualization-containers/qemu/host/include/ppc64/host/crypto/aes-round.h

Source group: `group-036201-a7f1cab2e876`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/host/include/ppc64/host/crypto/aes-round.h`

**Purpose**
- Provides PPC64 (Power ISA v2.07+) AES round acceleration helpers using AltiVec/VSX inline assembly.
- Implements low-level load/store and AES round primitives, then composes them into higher-level AES transform helpers used by host crypto code paths.
- Falls back to generic AES round header when `__ALTIVEC__` is unavailable.

**Important symbols/configuration**
- `HAVE_AES_ACCEL`: compile/runtime capability gate.
  - `true` when `__CRYPTO__` is enabled at compile time.
  - `likely(cpuinfo & CPUINFO_CRYPTO)` otherwise (runtime feature check).
- `ATTR_AES_ACCEL`: defined (empty here), likely used for annotation consistency across architectures.
- Endianness-sensitive I/O:
  - `aes_accel_ld(const AESState *p, bool be)`
  - `aes_accel_st(AESState *p, AESStateVec r, bool be)`
  - Handles host endianness and requested byte order (`be`) with `vperm`/`xxpermdi`/`lxvb16x`/`stxvb16x` variants.
- AES vector op wrappers:
  - `aes_accel_vcipher`, `aes_accel_vncipher`, `aes_accel_vcipherlast`, `aes_accel_vncipherlast`.
- Composite AES helpers:
  - Encrypt-side: `aesenc_MC_accel`, `aesenc_SB_SR_AK_accel`, `aesenc_SB_SR_MC_AK_accel`.
  - Decrypt-side: `aesdec_IMC_accel`, `aesdec_ISB_ISR_AK_accel`, `aesdec_ISB_ISR_AK_IMC_accel`, `aesdec_ISB_ISR_IMC_AK_accel`.

**Dependencies**
- Requires `__ALTIVEC__`; otherwise includes `host/include/generic/host/crypto/aes-round.h`.
- Includes `host/cpuinfo.h` for runtime crypto feature probing.
- Relies on types/macros defined elsewhere: `AESState`, `AESStateVec`, `HOST_BIG_ENDIAN`, `likely`, `CPUINFO_CRYPTO`.
- Optional instruction selection via `__POWER9_VECTOR__`.

**Integration role**
- Architecture-specific backend for AES round operations in QEMU host crypto layer.
- Exposes same conceptual operations as generic implementation but mapped to PPC crypto instructions for performance.
- The `be` flag provides caller-controlled register byte-order semantics, enabling reuse across paths that expect different state layouts.

**Risks / correctness sensitivities**
- Endianness handling is subtle; wrong `be` usage or incorrect byte permutation would silently break ciphertext correctness.
- Inline asm constraints and instruction availability are compiler/CPU-feature sensitive; portability depends on correct preprocessor gating.
- Runtime gating (`cpuinfo & CPUINFO_CRYPTO`) must align with actual instruction usage to avoid illegal instruction faults.
- Multiple load/store code paths (`POWER9` vs older VSX sequences) increase maintenance and verification burden.

**Study notes**
- The zero vector (`z = {}`) is intentionally used with `vcipher*`/`vncipher*` to realize specific AES sub-transform combinations (e.g., MC/IMC derivation tricks).
- `aesdec_ISB_ISR_IMC_AK_accel` differs by doing IMC-like step then XORing with round key outside instruction, unlike other helpers that pass key directly into `vncipher*`.
- Comment explains explicit avoidance of `<altivec.h>` due to compiler endianness behavior differences; inline asm is chosen for deterministic semantics.

