# Research: sources/security/openssl/crypto/aria/build.info

Source group: `group-026817-b2dc268f437f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/aria/aria.c`

**Purpose**
- Implements ARIA block cipher core for OpenSSL `libcrypto`: block encrypt routine plus key schedule generation for encryption/decryption keys.
- Contains two implementations selected at compile time:
  - `#ifndef OPENSSL_SMALL_FOOTPRINT`: table-heavy, 32-bit optimized path.
  - `#else`: smaller-footprint byte-oriented path.

**Important symbols / configuration**
- Public entry points:
  - `ossl_aria_encrypt(...)`
  - `ossl_aria_set_encrypt_key(...)`
  - `ossl_aria_set_decrypt_key(...)`
- Core constants/tables:
  - Round constants: `Key_RC` (or `c1/c2/c3` in small-footprint path).
  - S-box material: `S1/S2/X1/X2` (optimized) or `sb1..sb4` (compact).
- Round/transform macros/functions:
  - Optimized path macros for substitution/diffusion/key mixing (`ARIA_SUBST_DIFF_ODD/EVEN`, `ARIA_DIFF_WORD`, `ARIA_GSRK`, etc.).
  - Compact path functions (`sl1`, `sl2`, `a`, `FO`, `FE`, `rotnr` + rotation wrappers).
- Key-size handling:
  - Supports 128/192/256-bit keys; rounds are 12/14/16.
  - Invalid key size returns `-2`; null args return `-1` in key setup.

**Dependencies**
- Internal header: `crypto/aria.h` (types like `ARIA_KEY`, `ARIA_u128`, `ARIA_BLOCK_SIZE`).
- OpenSSL platform header: `<openssl/e_os2.h>`.
- C runtime: `<assert.h>`, `<string.h>` (`memcpy`, `memset`).

**Integration role**
- Provides algorithm implementation behind OpenSSL ARIA cipher methods.
- `ossl_aria_set_*_key` prepares `ARIA_KEY.rd_key` schedule consumed by `ossl_aria_encrypt`.
- Decrypt-key setup is derived from encrypt schedule by key-order reversal + diffusion transform (implementation differs by branch but same role).

**Risks / audit points**
- Macro-heavy optimized path is fast but harder to reason about; easy to introduce subtle breakage when editing.
- Table lookups are data-dependent; timing/cache side-channel posture should be reviewed in threat models requiring constant-time software behavior.
- Code divergence between optimized and small-footprint branches increases maintenance/test burden.
- Reliance on exact round-count/key-schedule math means regression tests must cover all key sizes and both compile-time branches.

**Study notes**
- Read as two parallel implementations of the same cipher spec; verify semantic equivalence by tracing one encrypt round and key schedule stage in each branch.
- For comprehension, map ARIA spec terms to code:
  - substitution layers (`sl1/sl2` or S-box macros),
  - diffusion (`a` or `ARIA_DIFF_*`),
  - round keys (`rot*`/`GSRK` generation).
- Useful validation target: known-answer tests for 128/192/256-bit keys plus encrypt/decrypt round-trip.

## `sources/security/openssl/crypto/aria/build.info`

**Purpose**
- Build manifest fragment wiring ARIA implementation into `libcrypto`.

**Important symbols / configuration**
- `LIBS=../../libcrypto`
- `SOURCE[../../libcrypto]= aria.c`

**Dependencies**
- Build-system level dependency on `aria.c` in the same directory.

**Integration role**
- Ensures ARIA source is compiled and linked into OpenSSL’s `libcrypto` target.

**Risks / audit points**
- Minimal file; primary risk is omission/misreference causing ARIA not to be built.

**Study notes**
- Confirm this entry is active in the selected OpenSSL build configuration and not excluded by higher-level feature gates/options.

