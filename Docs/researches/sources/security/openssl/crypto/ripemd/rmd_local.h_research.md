# Research: sources/security/openssl/crypto/ripemd/rmd_local.h

Source group: `group-026912-6de82de27085`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ripemd/build.info`
- **Purpose:** Build recipe for RIPEMD-160 sources in OpenSSL’s `crypto/ripemd` module.
- **Key config/symbols:**  
  - `LIBS=../../libcrypto` ties objects to `libcrypto`.  
  - `RMD160_ASM` is conditionally enabled when `asm` is not disabled and arch-specific asm exists (`rmd-586.S` for x86).  
  - `DEFINE[...]=RMD160_ASM` propagates the asm feature macro to affected targets.
- **Dependencies:** Generates `rmd-586.S` from `asm/rmd-586.pl`; depends on `../perlasm/x86asm.pl`.
- **Integration role:**  
  - Adds `rmd_dgst.c`, `rmd_one.c`, and optional asm to `libcrypto`.  
  - Also injects same RIPEMD objects into `providers/liblegacy.a` when deprecated 3.0 symbols are removed and provider/shared/module conditions apply.
- **Risks:** Conditional logic is easy to misread; mismatched macro propagation could compile C fallback while expecting asm, or vice versa.
- **Study notes:** This file is the control point for where RIPEMD code lives after provider/lib split; review alongside OpenSSL provider/deprecation build flags.

## `sources/security/openssl/crypto/ripemd/rmd_dgst.c`
- **Purpose:** Core RIPEMD-160 digest state initialization and compression function implementation.
- **Key symbols/functions:**  
  - `RIPEMD160_Init` sets IV constants `RIPEMD160_A..E`.  
  - `ripemd160_block_data_order` performs block compression (dual-lane 80-round RIPEMD-160 schedule via `RIP1..RIP5` macros).  
  - Optional asm hook: `ripemd160_block_x86` when `RMD160_ASM` is defined.
- **Dependencies:** Uses `rmd_local.h` macros/constants (`RIP*`, `WL*/WR*`, `KL*/KR*`, `HOST_c2l`, `ROTATE`, types). Depends on OpenSSL md32 conventions.
- **Integration role:** This is the algorithmic engine called by generic update/final logic from `md32_common.inc` expansion in headers.
- **Risks:**  
  - Macro-heavy, unrolled rounds are hard to audit and modify safely.  
  - Correctness depends on endian/load macros and exact round ordering.  
  - Register/local variable assumptions may vary by compiler/arch performance-wise.
- **Study notes:** Verify against RIPEMD-160 spec test vectors after any change; treat order/constant edits as high-risk cryptographic regressions.

## `sources/security/openssl/crypto/ripemd/rmd_local.h`
- **Purpose:** Internal RIPEMD-160 wiring header: algorithm macros, constants, and md32 framework binding.
- **Key symbols/configuration:**  
  - `DATA_ORDER_IS_LITTLE_ENDIAN`.  
  - Hash framework mappings (`HASH_CTX`, `HASH_UPDATE`, `HASH_FINAL`, `HASH_BLOCK_DATA_ORDER`, etc.).  
  - `HASH_MAKE_STRING` serializes A..E into output bytes.  
  - Boolean functions `F1..F5`, IV constants `RIPEMD160_A..E`, round-step macros `RIP1..RIP5`.  
  - Optional asm alias for i386: `ripemd160_block_data_order -> ripemd160_block_asm_data_order`.
- **Dependencies:** Includes `<openssl/ripemd.h>`, `<openssl/opensslconf.h>`, `rmdconst.h`, and `crypto/md32_common.inc`.
- **Integration role:** Central abstraction layer that plugs RIPEMD-specific primitives into shared OpenSSL digest update/final scaffolding.
- **Risks:** Preprocessor indirection can hide behavior; wrong macro mapping breaks ABI/behavior silently.
- **Study notes:** Read with `crypto/md32_common.inc` to understand which APIs are generated vs hand-written.

## `sources/security/openssl/crypto/ripemd/rmd_one.c`
- **Purpose:** One-shot convenience API `RIPEMD160(d, n, md)` wrapper.
- **Key symbols/functions:**  
  - Uses `RIPEMD160_CTX` stack context.  
  - Returns static buffer `m` when caller passes `md == NULL`.  
  - Calls `RIPEMD160_Init/Update/Final`, then `OPENSSL_cleanse` on context.
- **Dependencies:** `<openssl/ripemd.h>`, `<openssl/crypto.h>`, low-level RIPEMD routines.
- **Integration role:** Legacy/simple interface on top of streaming hash API.
- **Risks:** Static fallback buffer is not thread-safe/reentrant for concurrent calls sharing `md == NULL`.
- **Study notes:** Prefer caller-provided output buffer in multithreaded code; this wrapper is convenience, not safest concurrency pattern.

## `sources/security/openssl/crypto/ripemd/rmdconst.h`
- **Purpose:** Defines RIPEMD-160 round constants, message word indices, and rotation counts for left/right lanes.
- **Key symbols:**  
  - Additive constants: `KL0..KL4`, `KR0..KR4`.  
  - Left lane schedules: `WL00..WL79`, `SL00..SL79`.  
  - Right lane schedules: `WR00..WR79`, `SR00..SR79`.
- **Dependencies:** Consumed by `rmd_local.h`/`rmd_dgst.c` macro rounds.
- **Integration role:** Encodes the full algorithm schedule as preprocessor constants, enabling unrolled compression in C/asm-aligned style.
- **Risks:** Any typo in index/rotation constants breaks hash correctness but may compile cleanly.
- **Study notes:** Best validated indirectly via known test vectors; manual review is error-prone due to dense constant tables.

