# Research: sources/gaming/wine/libs/tomcrypt/src/mac/hmac/hmac_memory_multi.c

Source group: `group-020209-58b2147e46cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/mac/hmac/hmac_done.c`
- **Purpose:** Finalizes a streaming HMAC computation, producing the tag and tearing down sensitive state.
- **Important symbols/config:**
  - `LTC_HMAC_BLOCKSIZE` -> `hash_descriptor[hash].blocksize`.
  - Uses HMAC outer pad constant `0x5C`.
  - `LTC_CLEAN_STACK` gates zeroization of temporary buffers and `hmac_state`.
- **Dependencies:** `hash_is_valid`, `hash_descriptor[...].{init,process,done}`, allocator macros `XMALLOC/XFREE`, `zeromem`.
- **Integration role:** Completes the `hmac_init` + `hmac_process` pipeline; `hmac_memory*` wrappers rely on this for final output.
- **Risks/edge cases:**
  - No `LTC_ARGCHK(outlen != NULL)` but dereferences `*outlen`.
  - Truncates output to caller-provided `*outlen` without signaling truncation as error (intentional API behavior, but easy to misuse).
  - `hmac->key` is freed here; state is not reusable after `done`.
  - `zeromem(buf, hashsize)` assumes `hashsize <= blocksize`; true for common hashes but implicit.
- **Study notes:** Implements standard HMAC outer hash: `H((K xor opad) || inner_hash)` after inner hash was accumulated in prior phases.

### `sources/gaming/wine/libs/tomcrypt/src/mac/hmac/hmac_init.c`
- **Purpose:** Initializes HMAC state, normalizes key, and primes inner hash with `(K xor ipad)`.
- **Important symbols/config:**
  - Rejects `keylen == 0` (`CRYPT_INVALID_KEYSIZE`).
  - If `keylen > blocksize`, compresses key via `hash_memory`.
  - Uses inner pad constant `0x36`.
  - `hmac->hash` and `hmac->key` become core state.
- **Dependencies:** Same hash descriptor API plus `hash_memory`, memory macros, `zeromem` under `LTC_CLEAN_STACK`.
- **Integration role:** Entry point for streaming and one-shot APIs; `hmac_process` and `hmac_done` assume successful init.
- **Risks/edge cases:**
  - Stores expanded/padded key in heap state until `hmac_done`.
  - Error path frees `hmac->key`, but caller must treat context as failed/invalid.
- **Study notes:** This file maps directly to RFC 2104 step prep: key shortening/zero-padding and ipad preloading.

### `sources/gaming/wine/libs/tomcrypt/src/mac/hmac/hmac_memory.c`
- **Purpose:** One-shot HMAC over a single contiguous buffer.
- **Important symbols/config:**
  - Fast path: `hash_descriptor[hash].hmac_block` if algorithm provides specialized implementation.
  - Fallback path: allocate `hmac_state`, call `hmac_init` -> `hmac_process` -> `hmac_done`.
- **Dependencies:** `hmac_*` streaming functions, hash descriptor table, allocator/zeroization macros.
- **Integration role:** Convenience API for callers that do not need streaming.
- **Risks/edge cases:**
  - Behavior depends on whether hash-specific `hmac_block` exists; timing/perf differences possible across hashes.
  - Cleanup relies on `LTC_CLEAN_STACK` for explicit struct wiping.
- **Study notes:** Good reference for canonical control flow and error propagation in LibTomCrypt MAC helpers.

### `sources/gaming/wine/libs/tomcrypt/src/mac/hmac/hmac_memory_multi.c`
- **Purpose:** One-shot HMAC across multiple non-contiguous buffers via varargs.
- **Important symbols/config:**
  - Vararg contract: `(ptr,len)` pairs terminated by `(NULL, x)`.
  - Internally still uses streaming API (`init/process/done`).
- **Dependencies:** `stdarg.h`, `hmac_init`, `hmac_process`, `hmac_done`, allocator macros.
- **Integration role:** Avoids caller-side manual concatenation for multipart inputs.
- **Risks/edge cases:**
  - Varargs are type/order fragile; mismatched pair types or missing terminator can cause UB.
  - No early explicit `hash_is_valid`; validation occurs in `hmac_init`.
- **Study notes:** Semantically equivalent to repeated `hmac_process` over segments in order.

### `sources/gaming/wine/libs/tomcrypt/src/mac/hmac/hmac_process.c`
- **Purpose:** Feeds input bytes into an initialized HMAC state.
- **Important symbols/config:**
  - Validates `hmac` and `in`.
  - Revalidates `hmac->hash` each call.
- **Dependencies:** `hash_is_valid`, `hash_descriptor[hash].process`.
- **Integration role:** Streaming update primitive used by direct callers and wrapper APIs.
- **Risks/edge cases:**
  - `in == NULL` is rejected even when `inlen == 0`; callers must pass a non-null pointer.
  - Assumes `hmac_init` already set a valid `md` context.
- **Study notes:** Thin adapter layer; most behavior is delegated to selected hash implementation.

