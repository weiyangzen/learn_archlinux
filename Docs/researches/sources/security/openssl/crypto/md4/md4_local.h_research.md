# Research: sources/security/openssl/crypto/md4/md4_local.h

Source group: `group-026884-2b936ce49e37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/md4/build.info`

- **Purpose:** Declares how MD4 sources are compiled and linked in OpenSSL’s build system.
- **Important symbols/config:**  
  - `LIBS=../../libcrypto` ties this unit to `libcrypto`.  
  - `SOURCE[../../libcrypto]=md4_dgst.c md4_one.c` adds MD4 core + one-shot wrapper to `libcrypto`.  
  - Conditional `IF[{- $disabled{'deprecated-3.0'} && !$disabled{module} && !$disabled{shared} -}]` also adds these files to `../../providers/liblegacy.a`.
- **Dependencies:** Build-time feature flags `deprecated-3.0`, `module`, `shared`; target archives `libcrypto` and `liblegacy.a`.
- **Integration role:** Ensures MD4 code remains available in legacy/static-provider configurations even when normal deprecated exports are removed from `libcrypto`.
- **Risks:** Mis-set build flags can unintentionally drop MD4 symbols or duplicate availability assumptions across provider vs core library.
- **Study notes:** This file is the policy bridge between deprecation strategy and actual symbol presence at link time.

## FILE: `sources/security/openssl/crypto/md4/md4_dgst.c`

- **Purpose:** Implements MD4 state initialization and block compression routine.
- **Important symbols/config:**  
  - `MD4_Init()` zeroes `MD4_CTX` and loads RFC-style IV constants (`INIT_DATA_A..D`).  
  - `md4_block_data_order()` processes `num` blocks, performs 3 MD4 rounds via `R0/R1/R2`, and accumulates into `c->A..D`.  
  - Compile guard `#ifndef md4_block_data_order` allows alternate/arch-specific override elsewhere.
- **Dependencies:** `internal/deprecated.h`, `md4_local.h`, `HOST_c2l`, `MD32_REG_T`, round macros and rotate logic from shared MD32 framework.
- **Integration role:** This is the low-level transform engine used by higher-level `MD4_Update`/`MD4_Final` plumbing.
- **Risks:** MD4 is cryptographically broken; this code should only exist for compatibility. Macro-heavy code is performance-oriented but harder to audit and easier to misuse if reused outside intended API path.
- **Study notes:** Compare this against RFC1186 round schedule/constants to verify correctness; focus on message word load order and final state accumulation semantics.

## FILE: `sources/security/openssl/crypto/md4/md4_local.h`

- **Purpose:** Internal MD4 wiring header that maps generic MD32 hashing template machinery to MD4-specific types/functions.
- **Important symbols/config:**  
  - Type/function mappings: `HASH_LONG`, `HASH_CTX`, `HASH_UPDATE`, `HASH_FINAL`, etc.  
  - `HASH_MAKE_STRING` serializes `A/B/C/D` to output bytes with `HOST_l2c`.  
  - `DATA_ORDER_IS_LITTLE_ENDIAN` sets digest word ordering.  
  - Includes `crypto/md32_common.inc` to generate common update/final/transform scaffolding.  
  - Defines MD4 boolean functions `F/G/H` and round macros `R0/R1/R2`.
- **Dependencies:** `<openssl/md4.h>`, `<openssl/opensslconf.h>`, shared internal include `md32_common.inc`.
- **Integration role:** Central contract between MD4-specific math and OpenSSL’s generic 32-bit digest framework.
- **Risks:** Macro indirection can obscure control flow; accidental macro conflicts or template changes in `md32_common.inc` can affect behavior across multiple digests.
- **Study notes:** This header is the key to understanding how little MD4-specific C is needed once the MD32 template is in place.

## FILE: `sources/security/openssl/crypto/md4/md4_one.c`

- **Purpose:** Provides one-shot convenience API `MD4(d, n, md)` wrapping init/update/final.
- **Important symbols/config:**  
  - Uses local `MD4_CTX c`; returns digest into caller buffer or static fallback `m[MD4_DIGEST_LENGTH]` when `md == NULL`.  
  - Optional `CHARSET_EBCDIC` path converts chunks via `ebcdic2ascii` before hashing.  
  - Calls `OPENSSL_cleanse(&c, sizeof(c))` after finalization.
- **Dependencies:** `<openssl/md4.h>`, `<openssl/crypto.h>`, optional `<openssl/ebcdic.h>`, and low-level MD4 APIs.
- **Integration role:** Legacy ergonomic entry point for callers that do not want streaming API usage.
- **Risks:** Static fallback buffer is shared and not thread-safe/reentrant. Continued exposure of MD4 one-shot API may encourage insecure usage in downstream code.
- **Study notes:** Good example of OpenSSL’s historical one-shot digest pattern, including compatibility handling (EBCDIC) and explicit context cleansing.

