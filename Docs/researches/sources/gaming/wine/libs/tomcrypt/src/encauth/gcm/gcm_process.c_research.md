# Research: sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_process.c

Source group: `group-020203-28208b50844e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_add_aad.c`
- **Purpose:** Feeds AAD into GHASH and also finalizes IV handling when state is still in `LTC_GCM_MODE_IV`.
- **Important symbols/config:** `gcm_add_aad`, mode transitions `IV -> AAD`, `gcm->X` (GHASH accumulator), `gcm->Y/Y_0` (counter/J0), `gcm->totlen` (AAD/IV bit length), `LTC_FAST` block path.
- **Dependencies:** `cipher_is_valid`, `gcm_mult_h`, `STORE64H`, `zeromem`, `XMEMCPY`, `tomcrypt` mode constants.
- **Integration role:** Bridges setup and text processing; if IV wasn’t the 96-bit fast case, computes J0 via GHASH(IV||len), otherwise uses `IV||0x00000001`.
- **Risks:** State-machine sensitive; wrong call order yields `CRYPT_INVALID_ARG`. `buflen < 0` checks suggest legacy signedness assumptions. Fast-path casting relies on alignment/aliasing macros.
- **Study notes:** This function does two jobs: IV finalization and AAD absorb. Understand this before tracing `gcm_process`/`gcm_done`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_add_iv.c`
- **Purpose:** Streams IV bytes into GCM state before AAD/text.
- **Important symbols/config:** `gcm_add_iv`, `gcm->ivmode` flag set when IV length exceeds 12 bytes total, `gcm->buf`, `gcm->X`, `gcm->totlen`, `LTC_FAST`.
- **Dependencies:** `cipher_is_valid`, `gcm_mult_h`, `LTC_GCM_MODE_IV`.
- **Integration role:** Prepares IV material so `gcm_add_aad` can finalize J0 correctly for either 96-bit fast path or general GHASH-IV path.
- **Risks:** Must be called only in IV mode. Large/non-12-byte IV forces GHASH path; misuse can break nonce handling.
- **Study notes:** Directly stores IV into `buf`; full 16-byte chunks are folded into `X` and multiplied by `H`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_done.c`
- **Purpose:** Finalizes GHASH and emits authentication tag.
- **Important symbols/config:** `gcm_done`, implicit mode completion (`IV->AAD->TEXT`), length block `{totlen, pttotlen}`, `Y_0` encryption, tag truncation via `*taglen`.
- **Dependencies:** `gcm_add_aad`, `gcm_process`, `gcm_mult_h`, cipher `ecb_encrypt`, cipher `done`.
- **Integration role:** Terminal step for both encrypt and decrypt flows; closes cipher context and outputs MAC.
- **Risks:** If caller forgets to process all data or mismanages state, tag is wrong. Tag output length is clipped to requested `*taglen` (caller policy-critical).
- **Study notes:** Matches GCM spec structure: GHASH finalize with lengths, then XOR with `E(K, J0)`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_gf_mult.c`
- **Purpose:** Implements core GF(2^128) multiplication used by GHASH.
- **Important symbols/config:** `gcm_shift_table`, `gcm_gf_mult`, compile-time variants: bit-serial (`!LTC_FAST`) vs word/nibble-table (`LTC_FAST`), `ENDIAN_32BITWORD`.
- **Dependencies:** `tomcrypt` macros (`LOAD/STORE32/64`, `zeromem`, `XMEMCPY`, type macros).
- **Integration role:** Low-level primitive called by `gcm_mult_h` (directly or indirectly via precompute).
- **Risks:** Highly macro/endianness dependent; portability and correctness rely on exact macro semantics. Performance path is complex and harder to audit.
- **Study notes:** Fast implementation precomputes nibble multiples and reduces 256-bit intermediate via `gcm_shift_table`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_init.c`
- **Purpose:** Initializes GCM state from cipher + key and computes hash subkey `H = E(K,0^128)`.
- **Important symbols/config:** `gcm_init`, cipher block-size check (`==16`), state reset fields (`mode=IV`, lengths zeroed), optional `LTC_GCM_TABLES` precompute `PC[16][256][16]`.
- **Dependencies:** `cipher_is_valid`, cipher descriptor `setup/ecb_encrypt`, `gcm_gf_mult`, `gcm_shift_table`.
- **Integration role:** Entry point for streaming API and one-shot `gcm_memory`.
- **Risks:** Incorrect cipher descriptor behavior or non-128-bit block cipher rejection; table precompute increases init cost/memory.
- **Study notes:** Precompute mode trades startup time/memory for faster per-block `gcm_mult_h`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_memory.c`
- **Purpose:** One-shot helper to run full GCM operation (init, IV, AAD, text, done).
- **Important symbols/config:** `gcm_memory`, optional hardware-accelerated hook `accel_gcm_memory`, dynamic allocation of `gcm_state`, `LTC_GCM_TABLES_SSE2` alignment fix-up.
- **Dependencies:** `cipher_descriptor`, `XMALLOC/XFREE`, `gcm_init`, `gcm_add_iv`, `gcm_add_aad`, `gcm_process`, `gcm_done`.
- **Integration role:** Convenience API wrapping full streaming lifecycle and cleanup.
- **Risks:** Heap allocation failure path returns `CRYPT_MEM`; SSE2 alignment logic is non-portable by design; caller must verify tag separately in decrypt use cases outside this function.
- **Study notes:** Good map of canonical call order for manual streaming usage.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_mult_h.c`
- **Purpose:** Multiplies a 16-byte block by hash subkey `H` (GHASH step), using selected backend.
- **Important symbols/config:** `gcm_mult_h`, backend choice: `LTC_GCM_TABLES` lookup/XOR, optional `LTC_GCM_TABLES_SSE2` inline asm, fallback `gcm_gf_mult`.
- **Dependencies:** `gcm->PC` tables from `gcm_init` or `gcm_gf_mult` routine.
- **Integration role:** Hot path called throughout IV/AAD/text/tag finalization.
- **Risks:** Inline assembly path is architecture/compiler sensitive; table correctness is critical and derived from init-time precompute.
- **Study notes:** Conceptually isolates GHASH multiply so higher-level code just updates `X` then calls this.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_process.c`
- **Purpose:** Processes plaintext/ciphertext stream with CTR encryption/decryption plus GHASH authentication.
- **Important symbols/config:** `gcm_process`, `direction` (`GCM_ENCRYPT`/decrypt), mode transition `AAD -> TEXT`, counter increment on `Y[12..15]`, limit check against GCM max payload.
- **Dependencies:** `gcm_add_aad`, `gcm_mult_h`, cipher `ecb_encrypt`, `LTC_FAST`.
- **Integration role:** Main data path; updates both output bytes and auth state (`X`, `pttotlen`).
- **Risks:** Caller must pass correct buffers per direction semantics (`pt`/`ct` roles can be confusing). Mode/order misuse returns error. 32-bit/64-bit size interactions rely on `ulong64`.
- **Study notes:** Encrypt path GHASHes ciphertext bytes; decrypt path GHASHes input ciphertext before XOR, matching GCM spec.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/gcm/gcm_reset.c`
- **Purpose:** Resets an initialized GCM state for reuse with a new IV/message without re-key setup.
- **Important symbols/config:** `gcm_reset`, clears `buf`/`X`, resets mode/flags/length counters.
- **Dependencies:** Existing initialized `gcm_state` with retained cipher key schedule and `H`/tables.
- **Integration role:** Performance optimization for repeated operations under same key.
- **Risks:** Reuse under same key increases nonce-management burden; caller must ensure unique IV policy externally.
- **Study notes:** Equivalent to post-`gcm_init` state except it does not rerun key schedule/precompute.

