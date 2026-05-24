# Research: sources/gaming/wine/libs/tomcrypt/src/mac/omac/omac_memory_multi.c

Source group: `group-020210-1cc360f00c40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/omac/omac_done.c`
- **Purpose:** Finalizes an incremental OMAC/CMAC computation, applies final-block rule (complete vs padded), encrypts final block, and emits tag bytes.
- **Important symbols/config:** `omac_done`, `omac_state` fields (`buflen`, `blklen`, `block`, `prev`, `Lu`, `cipher_idx`, `key`), compile guards `LTC_OMAC` and optional wipe `LTC_CLEAN_STACK`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[*].ecb_encrypt`, `cipher_descriptor[*].done`, `LTC_ARGCHK`, `zeromem`.
- **Integration role:** Terminal step after `omac_init` + one/more `omac_process` calls; also used by one-shot helpers (`omac_memory`, `omac_memory_multi`).
- **Risks/edge cases:** Tag is silently truncated to caller-provided `*outlen`; invalid internal lengths return `CRYPT_INVALID_ARG`; key cleanup (`done`) only runs after successful final encrypt.
- **Study notes:** Confirms CMAC-style subkey choice via `Lu[0]/Lu[1]` based on whether last block is full.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/omac/omac_init.c`
- **Purpose:** Initializes OMAC state, schedules cipher key, computes subkeys (`Lu`, `Lu^2`) from `L = E_k(0)`, and zeroes running buffers.
- **Important symbols/config:** `omac_init`, `mask` selection (`0x1B` for 64-bit block, `0x87` for 128-bit block), `LTC_FAST` alignment/block-size check, `LTC_OMAC`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[*].setup`, `ecb_encrypt`, `zeromem`, `XMEMCPY`.
- **Integration role:** Required first step for streaming and multi-buffer paths; defines `omac->blklen` and subkeys consumed by `omac_process`/`omac_done`.
- **Risks/edge cases:** Only supports block lengths 8 or 16; other block ciphers rejected with `CRYPT_INVALID_ARG`. Fast-path compile mode can reject ciphers whose block size is not multiple of `LTC_FAST_TYPE`.
- **Study notes:** Subkey derivation is done in-place with carry (`msb`) and reduction mask, matching finite-field doubling logic.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/omac/omac_memory.c`
- **Purpose:** One-shot OMAC API over a contiguous buffer.
- **Important symbols/config:** `omac_memory`, optional accelerator hook `cipher_descriptor[cipher].omac_memory`, `XMALLOC/XFREE`, `LTC_CLEAN_STACK`.
- **Dependencies:** `cipher_is_valid`, `omac_init`, `omac_process`, `omac_done`, memory macros.
- **Integration role:** Convenience wrapper over streaming API; prefers cipher-specific optimized implementation when available.
- **Risks/edge cases:** Requires non-NULL `in` even if `inlen==0` (API strictness may surprise callers); heap allocation failure returns `CRYPT_MEM`.
- **Study notes:** Good reference for expected call order and error propagation semantics (`goto LBL_ERR` cleanup pattern).

### FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/omac/omac_memory_multi.c`
- **Purpose:** One-shot OMAC over multiple discontiguous buffers using varargs `(ptr,len)` pairs terminated by `(NULL, x)`.
- **Important symbols/config:** `omac_memory_multi`, `va_list` flow (`va_start`, `va_arg`, `va_end`), `XMALLOC/XFREE`, `LTC_CLEAN_STACK`.
- **Dependencies:** `omac_init`, repeated `omac_process`, `omac_done`, stdarg APIs.
- **Integration role:** Avoids caller-side concatenation; reuses same state machine as streaming path.
- **Risks/edge cases:** `va_end(args)` is executed even if `va_start` was never called (when `omac_init` fails), which is undefined behavior in C. Also no accelerator dispatch unlike `omac_memory`.
- **Study notes:** Varargs protocol is strict; incorrect terminator or missing length argument can corrupt processing.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/mac/omac/omac_process.c`
- **Purpose:** Incrementally absorbs input into OMAC state, processing full intermediate blocks and retaining final block for `omac_done`.
- **Important symbols/config:** `omac_process`, buffer fields (`block`, `prev`, `buflen`, `blklen`), optional `LTC_FAST` XOR/encrypt loop, `MIN`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[*].ecb_encrypt`, `XMEMCPY`, `LTC_FAST_TYPE` casting helpers.
- **Integration role:** Core update routine used by both streaming users and one-shot wrappers; bridges init and finalize.
- **Risks/edge cases:** Strict non-NULL `in` check may reject zero-length update with NULL pointer; fast path relies on block-size/alignment invariants established in init.
- **Study notes:** Fast path intentionally leaves the final block unfinalized (`inlen - blklen` bound) so `omac_done` can apply correct subkey/padding rule.

