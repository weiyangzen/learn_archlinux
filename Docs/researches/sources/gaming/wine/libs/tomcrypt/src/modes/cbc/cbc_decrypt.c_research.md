# Research: sources/gaming/wine/libs/tomcrypt/src/modes/cbc/cbc_decrypt.c

Source group: `group-020219-aee48e800f52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cbc/cbc_decrypt.c`
- **Purpose:** Implements streaming CBC decryption over whole blocks, updating `cbc->IV` as chaining state.
- **Important symbols/config:** `cbc_decrypt(...)`, `LTC_CBC_MODE`, optional `LTC_FAST`, local `tmp[16]`, `cipher_descriptor[*].ecb_decrypt`, optional `accel_cbc_decrypt`.
- **Dependencies:** `tomcrypt.h`; `symmetric_CBC`; cipher registry (`cipher_is_valid`, `cipher_descriptor`); memory-cast macros for fast-path word ops.
- **Integration role:** Core data-path function used after `cbc_start` and before `cbc_done`; supports both generic ECB-based CBC and cipher-provided acceleration hook.
- **Risks:** `tmp[16]` hard-limits block size to 16 bytes in this routine; larger block ciphers are rejected via runtime check. IV is mutated in-place, so context reuse/reset discipline matters. No padding handling here (`len` must be block-aligned).
- **Study notes:** Decrypt flow is standard CBC: `P_i = D_k(C_i) XOR IV_prev`, then `IV_prev = C_i`. Fast path additionally enforces blocklen alignment to `sizeof(LTC_FAST_TYPE)`.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cbc/cbc_done.c`
- **Purpose:** Finalizes CBC context by delegating to underlying block cipher `done`.
- **Important symbols/config:** `cbc_done(...)`, `LTC_CBC_MODE`, `cipher_descriptor[cbc->cipher].done`.
- **Dependencies:** Valid cipher index via `cipher_is_valid`; `symmetric_CBC` containing initialized `key`.
- **Integration role:** Lifecycle terminator paired with `cbc_start`; releases/cleans cipher-key schedule resources.
- **Risks:** Assumes `cbc->cipher` and `cbc->key` are coherent; no explicit zeroization of `cbc->IV` or struct fields here.
- **Study notes:** Very thin wrapper; behavior mostly determined by each cipher implementation’s `done` callback.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cbc/cbc_encrypt.c`
- **Purpose:** Implements streaming CBC encryption over whole blocks, updating chaining IV to last ciphertext block.
- **Important symbols/config:** `cbc_encrypt(...)`, `LTC_CBC_MODE`, optional `LTC_FAST`, `cipher_descriptor[*].ecb_encrypt`, optional `accel_cbc_encrypt`.
- **Dependencies:** `tomcrypt.h`; `symmetric_CBC`; cipher registry and callbacks.
- **Integration role:** Main CBC encryption path used between `cbc_start` and `cbc_done`; can route to hardware/optimized accelerator when available.
- **Risks:** Requires `len % blocklen == 0`; no padding. IV is stateful and mutated, so caller must reset with `cbc_setiv`/`cbc_start` for independent messages. Fast-path requires word-size alignment constraint.
- **Study notes:** Standard CBC encrypt sequence: `IV = IV XOR P_i`, `C_i = E_k(IV)`, `IV = C_i`.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cbc/cbc_getiv.c`
- **Purpose:** Exposes current CBC IV/chaining value to caller.
- **Important symbols/config:** `cbc_getiv(unsigned char *IV, unsigned long *len, symmetric_CBC *cbc)`, `CRYPT_BUFFER_OVERFLOW`.
- **Dependencies:** `XMEMCPY`, `cbc->blocklen`, `cbc->IV`.
- **Integration role:** Utility for checkpointing or exporting chaining state between segmented operations.
- **Risks:** Caller-visible IV is live internal state; leaking it may be sensitive depending on protocol context. Buffer size negotiation is manual (`*len` in/out).
- **Study notes:** Pattern is “query required size then copy”; on short buffer it writes required size and returns overflow code.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cbc/cbc_setiv.c`
- **Purpose:** Replaces current CBC IV/chaining state.
- **Important symbols/config:** `cbc_setiv(const unsigned char *IV, unsigned long len, symmetric_CBC *cbc)`, strict `len == blocklen` check.
- **Dependencies:** `XMEMCPY`, initialized `cbc->blocklen`.
- **Integration role:** Enables reinitialization between messages without rebuilding key schedule.
- **Risks:** No cipher-validity check here; assumes `cbc` already initialized. Incorrect IV management by caller can break security properties.
- **Study notes:** Minimal setter; rejects non-exact IV sizes.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cbc/cbc_start.c`
- **Purpose:** Initializes CBC context: validates cipher, sets up key schedule, stores block length/cipher id, copies IV.
- **Important symbols/config:** `cbc_start(...)`, `cipher_is_valid`, `cipher_descriptor[cipher].setup`, fields `cbc->key`, `cbc->blocklen`, `cbc->cipher`, `cbc->IV`.
- **Dependencies:** Cipher descriptor table providing `setup` and `block_length`; `tomcrypt.h` types/macros.
- **Integration role:** Entry point for CBC lifecycle; must precede encrypt/decrypt/getiv/setiv/done calls.
- **Risks:** IV copy loop trusts descriptor block length fits `cbc->IV` capacity (not rechecked here). Key/round policy is delegated to underlying cipher `setup`.
- **Study notes:** Establishes all context invariants consumed by other CBC functions; errors propagate directly from cipher validation/setup.

