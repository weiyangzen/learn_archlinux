# Research: sources/gaming/wine/libs/tomcrypt/src/encauth/ccm/ccm_add_nonce.c

Source group: `group-020201-23f70e622d30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/encauth/ccm/ccm_add_aad.c`
- **Purpose**: Incrementally folds Additional Authenticated Data (AAD) into CBC-MAC state (`ccm->PAD`) for streaming CCM.
- **Important symbols/config**:
  - `ccm_add_aad(ccm_state*, adata, adatalen)`
  - State fields: `aadlen`, `current_aadlen`, `PAD[16]`, `x`, `cipher`, `K`
  - Guard: `#ifdef LTC_CCM_MODE`
- **Dependencies**:
  - `LTC_ARGCHK` validation
  - `cipher_descriptor[...].ecb_encrypt` for block MAC chaining
- **Integration role**:
  - Called after nonce setup and before payload processing.
  - Enforces declared AAD budget (`current_aadlen + adatalen <= aadlen`).
  - Finalizes partial AAD block when total AAD has been fully supplied.
- **Risks/edge cases**:
  - Order-sensitive API: calling out of sequence causes later `ccm_process` failure.
  - Relies on caller-declared lengths; mismatch returns `CRYPT_INVALID_ARG`.
- **Study notes**:
  - `PAD[x] ^= byte` is CBC-MAC accumulation.
  - Encrypt-on-full-block pattern mirrors payload MAC update logic.

## `sources/gaming/wine/libs/tomcrypt/src/encauth/ccm/ccm_add_nonce.c`
- **Purpose**: Builds CCM `B_0`, initializes MAC state from nonce/message length, encodes AAD length header, and initializes CTR counter block.
- **Important symbols/config**:
  - `ccm_add_nonce(ccm_state*, nonce, noncelen)`
  - `ccm->L`, `noncelen`, `ptlen`, `aadlen`, `PAD`, `ctr`, `CTRlen`
  - `B_0` flags include AAD-present bit, tag length encoding, `L-1`.
- **Dependencies**:
  - `cipher_descriptor[...].ecb_encrypt` for first MAC block.
  - CCM formatting constants hardcoded around 16-byte block structure.
- **Integration role**:
  - Must run before AAD/payload processing.
  - Prepares both authentication path (`PAD`) and encryption path (`ctr`).
- **Risks/edge cases**:
  - Length encoding comment says “only store 32-bits”; very large plaintext lengths are effectively truncated in this path.
  - Nonce may be shortened to satisfy `L + nonce_len = 15`.
- **Study notes**:
  - AAD length field uses short form (`2 bytes`) or extended marker (`0xFF,0xFE` + `4 bytes`).

## `sources/gaming/wine/libs/tomcrypt/src/encauth/ccm/ccm_done.c`
- **Purpose**: Finalizes CCM stream and emits authentication tag.
- **Important symbols/config**:
  - `ccm_done(ccm_state*, tag, taglen)`
  - Checks `ptlen == current_ptlen` before finishing.
  - Uses `ctr` with zero counter bytes to generate `S0` (`CTRPAD`) for tag masking.
- **Dependencies**:
  - `ecb_encrypt` for final MAC block and `S0`.
  - `cipher_descriptor[...].done` to release cipher key schedule.
- **Integration role**:
  - Terminal API call in streaming flow.
  - Produces truncated tag up to caller-provided `*taglen` (max 16 implied by earlier setup).
- **Risks/edge cases**:
  - Returns `CRYPT_ERROR` if total payload processed does not match declared length.
  - No tag verification here; verification logic is in decryption path of `ccm_memory` (and typically external compare in streaming users).
- **Study notes**:
  - Tag output is `T xor S0`, bytewise.

## `sources/gaming/wine/libs/tomcrypt/src/encauth/ccm/ccm_init.c`
- **Purpose**: Initializes `ccm_state` and cipher key schedule for streaming CCM.
- **Important symbols/config**:
  - `ccm_init(ccm_state*, cipher, key, keylen, ptlen, taglen, aadlen)`
  - Clears state with `XMEMSET`.
  - Normalizes `taglen`: even, capped at 16, minimum 4.
  - Computes initial `L` from `ptlen` (`>=2`).
- **Dependencies**:
  - `cipher_is_valid`, `cipher_descriptor[cipher].block_length == 16`, `.setup(...)`.
- **Integration role**:
  - Entry point for streaming mode; establishes all declared lengths used by later consistency checks.
- **Risks/edge cases**:
  - Wrong upfront `ptlen`/`aadlen` will cause later runtime errors.
  - Only 128-bit block ciphers are accepted (CCM requirement).
- **Study notes**:
  - `L` may later be increased by nonce handling (`ccm_add_nonce`).

## `sources/gaming/wine/libs/tomcrypt/src/encauth/ccm/ccm_memory.c`
- **Purpose**: One-shot CCM encrypt/decrypt + tag generation/verification over whole buffers.
- **Important symbols/config**:
  - `ccm_memory(...)` with `direction` (`CCM_ENCRYPT` / `CCM_DECRYPT`)
  - Optional precomputed key (`uskey`) or internal `setup/free`.
  - Optional accelerator fast path: `cipher_descriptor[cipher].accel_ccm_memory`.
  - Optional `LTC_FAST` vectorized block loop; optional `LTC_CLEAN_STACK` zeroization.
- **Dependencies**:
  - Cipher descriptor hooks: `setup`, `ecb_encrypt`, `done`, `accel_ccm_memory`.
  - Memory helpers: `XMALLOC/XFREE`, `XMEM_NEQ`, `zeromem`.
- **Integration role**:
  - Alternative to streaming API (`init/add_nonce/add_aad/process/done`), packaging full CCM flow in one function.
  - Decrypt mode computes plaintext, verifies tag in constant-time compare style, and masks plaintext to zero on tag failure.
- **Risks/edge cases**:
  - Same 32-bit length encoding limitation note for message length storage.
  - Tag-check error mapping uses `XMEM_NEQ` boolean-to-error “hack” comment; behavior depends on macro contract.
  - Decrypt path allocates temp plaintext buffer (`pt_work`) to avoid exposing unauthenticated plaintext before tag check.
- **Study notes**:
  - MAC input order differs by direction only in when plaintext byte is derived; MAC always accumulates plaintext (`b`).
  - Counter increment is confined to last `L` bytes.

## `sources/gaming/wine/libs/tomcrypt/src/encauth/ccm/ccm_process.c`
- **Purpose**: Streaming payload transform (encrypt/decrypt) while updating CBC-MAC.
- **Important symbols/config**:
  - `ccm_process(ccm_state*, pt, ptlen, ct, direction)`
  - State gates: `aadlen == current_aadlen`, payload budget via `ptlen/current_ptlen`.
  - Uses `CTRlen`, `ctr`, `CTRPAD`, `PAD`, `x`.
- **Dependencies**:
  - `ecb_encrypt` for CTR keystream block generation and MAC block chaining.
- **Integration role**:
  - Middle stage in streaming API, callable repeatedly for chunked I/O.
- **Risks/edge cases**:
  - Strict sequencing: fails if AAD not fully supplied first.
  - Caller must provide correct `direction` and non-overflowing total lengths.
- **Study notes**:
  - Byte-wise slow path only (no `LTC_FAST` optimization here, unlike `ccm_memory`).

## `sources/gaming/wine/libs/tomcrypt/src/encauth/ccm/ccm_reset.c`
- **Purpose**: Reinitialize mutable CCM working state without redoing full `ccm_init` key setup.
- **Important symbols/config**:
  - `ccm_reset(ccm_state*)`
  - Clears `PAD`, `ctr`, `CTRPAD`; resets `CTRlen`, `current_ptlen`, `current_aadlen`.
- **Dependencies**:
  - `zeromem`, `LTC_ARGCHK`.
- **Integration role**:
  - Reuse helper for repeated operations with same initialized state context.
- **Risks/edge cases**:
  - Must still rerun nonce/AAD/payload flow after reset; reset does not rebuild `B_0` or AAD header.
- **Study notes**:
  - Keeps previously initialized metadata/key schedule in struct; only transient progress fields are reset.

