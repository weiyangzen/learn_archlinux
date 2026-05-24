# Research: sources/security/openssl/crypto/siphash/build.info

Source group: `group-026922-0d36bf530c46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/siphash/build.info`
- **Purpose:** Registers SipHash implementation sources into OpenSSL’s `libcrypto` build.
- **Important configuration/symbols:**  
  - `LIBS=../../libcrypto` links this module into `libcrypto`.  
  - `SOURCE[../../libcrypto]= siphash.c` adds `siphash.c` as the only source in this submodule.
- **Dependencies:** Build-system level dependency on OpenSSL’s `build.info` aggregation flow.
- **Integration role:** This file is the integration point that makes the SipHash implementation available to the broader crypto library.
- **Risks:** Mis-editing paths here silently drops SipHash from build outputs or breaks platform-specific build generation.
- **Study notes:** Track this file when auditing “why symbol exists/doesn’t exist” in a given OpenSSL build artifact.

## `sources/security/openssl/crypto/siphash/siphash.c`
- **Purpose:** Stateful SipHash implementation (keyed short-input hash/MAC style primitive), including init/update/final and hash-size control.
- **Important symbols/configuration:**  
  - Macros: `ROTL`, `U8TO64_LE`, `U64TO8_LE`, `SIPROUND` implement core round operations and little-endian packing.  
  - API: `SipHash_ctx_size`, `SipHash_hash_size`, `SipHash_set_hash_size`, `SipHash_Init`, `SipHash_Update`, `SipHash_Final`.  
  - Defaults: `crounds==0` / `drounds==0` map to `SIPHASH_C_ROUNDS` / `SIPHASH_D_ROUNDS` (SipHash-2-4 behavior by default).  
  - Output size policy: `siphash_adjust_hash_size()` treats `0` as max digest size; only min/max sizes are accepted.
- **Dependencies:**  
  - Standard C: `<stdlib.h>`, `<string.h>` (`memcpy`).  
  - OpenSSL: `<openssl/crypto.h>` and internal `"crypto/siphash.h"` for `SIPHASH` struct and constants.
- **Integration role:** Provides libcrypto’s internal SipHash engine used where a keyed hash is needed with incremental processing and configurable digest length.
- **Risks:**  
  - `SipHash_Final` fails if `outlen` mismatches configured `hash_size`; callers must coordinate `set_hash_size/init/final` correctly.  
  - `ctx->total_inlen << 56` intentionally encodes only the low 8 bits of length into final block (SipHash design), but readers may misinterpret as full-length encoding.  
  - `SipHash_set_hash_size` mutates `v1` if size changes after key setup; call-order mistakes can produce unexpected digests.  
  - Context is mutable and not thread-safe for concurrent updates/finalization.
- **Study notes:**  
  - Code follows reference-style flow: absorb 8-byte blocks, buffer tail (`leavings`), finalize with length byte packing and domain-separation tweaks (`0xee`, `0xff`, `0xdd`).  
  - Distinguish 8-byte vs 16-byte output path: first 64-bit result always written; second block only for max digest size.

