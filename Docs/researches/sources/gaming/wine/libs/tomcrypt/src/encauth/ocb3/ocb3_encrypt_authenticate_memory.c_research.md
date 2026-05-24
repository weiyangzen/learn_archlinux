# Research: sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_encrypt_authenticate_memory.c

Source group: `group-020205-2a9fc67d6bee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_add_aad.c`
- **Purpose:** Streams Additional Authenticated Data (AAD) into OCB3 state, handling full blocks immediately and buffering a trailing partial block.
- **Important symbols/config:** `_ocb3_int_aad_add_block` updates `aOffset_current`, encrypts `A_i xor Offset_i`, folds into `aSum_current`, increments `ablock_index`; public `ocb3_add_aad` manages `adata_buffer`/`adata_buffer_bytes`.
- **Dependencies:** `ocb3_int_xor_blocks`, `ocb3_int_ntz`, `cipher_descriptor[..].ecb_encrypt`, memory macros (`XMEMCPY`), `LTC_ARGCHK`; gated by `LTC_OCB3_MODE`.
- **Integration role:** AAD hash accumulation path used before final tag assembly in `ocb3_done`; called by high-level encrypt/decrypt memory helpers.
- **Risks:** Uses `int` for block counters/length fragments derived from `unsigned long` (possible truncation on huge inputs). Correctness depends on consistent `ablock_index` monotonicity.
- **Study notes:** OCB AAD path is logically separate from payload path (`aOffset_current/aSum_current` vs `Offset_current/checksum`), then merged only at tag finalize.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_decrypt.c`
- **Purpose:** Decrypts ciphertext in whole-block units for OCB3 payload processing.
- **Important symbols/config:** Validates cipher/block size; per block updates `Offset_current ^= L_[ntz(block_index)]`, decrypts `ct xor offset`, outputs `pt`, updates `checksum ^= pt`, increments `block_index`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[..].ecb_decrypt`, `ocb3_int_xor_blocks`, `ocb3_int_ntz`, `LTC_CLEAN_STACK` optional scrubbing.
- **Integration role:** Core block decrypt primitive used by `ocb3_decrypt_last` before handling final partial block/tag-part preparation.
- **Risks:** Requires `ctlen % block_len == 0`; callers must split tail correctly. State is mutable; misuse across streams/nonces can break authenticity/confidentiality.
- **Study notes:** Symmetric structure with `ocb3_encrypt.c`; only difference is ECB direction and input/output names.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_decrypt_last.c`
- **Purpose:** Finalizes decryption stream for mixed full+partial payload, and computes `tag_part` contribution from payload side.
- **Important symbols/config:** Splits into `full_blocks` and `last_block_len`; partial path computes `Offset_*`, `Pad=E(K,Offset_*)`, recovers `P_*`, applies `10*` padding into checksum, computes encrypted `(checksum xor offset xor L_$)` into `tag_part`.
- **Dependencies:** `ocb3_decrypt`, `ocb3_int_xor_blocks`, `cipher_descriptor[..].ecb_encrypt`, cleanup under `LTC_CLEAN_STACK`.
- **Integration role:** Produces payload-dependent tag precursor; `ocb3_done` later XORs with AAD hash to produce final tag.
- **Risks:** Correctness sensitive to exact padding bit (`0x80` at first post-data byte). Any divergence from encrypt-side logic causes tag mismatch.
- **Study notes:** The “no partial tail” branch uses `Offset_current` directly; partial branch uses `iOffset_star`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_decrypt_verify_memory.c`
- **Purpose:** One-shot convenience API: initialize, absorb AAD, decrypt, finalize tag, constant-time compare.
- **Important symbols/config:** Limits requested `taglen` to `MAXBLOCKSIZE`; allocates `ocb3_state` + temp tag buffer; outputs `*stat` as 1/0 while returning `CRYPT_OK` on operational success.
- **Dependencies:** `ocb3_init`, `ocb3_add_aad`, `ocb3_decrypt_last`, `ocb3_done`, `XMALLOC/XFREE`, `XMEM_NEQ`.
- **Integration role:** High-level API for callers wanting combined decrypt+auth verification in memory.
- **Risks:** Authentication failure does not return error code (only `stat=0`), so callers must check `stat`. AAD condition `if (adata != NULL || adatalen != 0)` intentionally forwards invalid pairs to deeper arg checks.
- **Study notes:** Bufferized local tag avoids exposing internal `tag_part`; compare path appears side-channel-conscious via `XMEM_NEQ`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_done.c`
- **Purpose:** Final OCB3 tag completion step, including delayed AAD partial-block handling.
- **Important symbols/config:** Enforces output buffer size vs `ocb->tag_len`; if pending AAD bytes exist, computes padded AAD block under `aOffset_current xor L_star`, encrypts/folds into `aSum_current`; final tag = `tag_part xor aSum_current`.
- **Dependencies:** `cipher_is_valid`, `ocb3_int_xor_blocks`, `cipher_descriptor[..].ecb_encrypt`, optional stack/state zeroing under `LTC_CLEAN_STACK`.
- **Integration role:** Common finalizer for both encrypt and decrypt flows; merges payload and AAD authentication paths.
- **Risks:** Returns `CRYPT_BUFFER_OVERFLOW` with required length when caller buffer too small; caller must honor updated `*taglen`.
- **Study notes:** `ocb3_done` does not compute payload `tag_part`; that must already be set by `ocb3_encrypt_last`/`ocb3_decrypt_last`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_encrypt.c`
- **Purpose:** Encrypts whole-block payload chunks in OCB3 stream mode.
- **Important symbols/config:** Mirrors decrypt flow: update per-block offset via `L_[ntz(block_index)]`, `tmp = pt xor offset`, ECB encrypt, `ct = tmp xor offset`, update `checksum ^= pt`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[..].ecb_encrypt`, `ocb3_int_xor_blocks`, `ocb3_int_ntz`.
- **Integration role:** Core bulk encrypt primitive used by `ocb3_encrypt_last`.
- **Risks:** Rejects non-multiple lengths; mutable state means sequencing mistakes (e.g., reusing state) are dangerous.
- **Study notes:** Uses plaintext in checksum (as OCB requires), not ciphertext.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_encrypt_authenticate_memory.c`
- **Purpose:** One-shot convenience API: initialize, absorb AAD, encrypt payload, finalize tag.
- **Important symbols/config:** Allocates `ocb3_state`, initializes with requested `*taglen`, processes optional AAD, calls `ocb3_encrypt_last`, then `ocb3_done`.
- **Dependencies:** `ocb3_init`, `ocb3_add_aad`, `ocb3_encrypt_last`, `ocb3_done`, `XMALLOC/XFREE`.
- **Integration role:** High-level memory API counterpart to decrypt-verify helper.
- **Risks:** Caller must provide valid `taglen` pointer and inspect updated final length; API relies on deeper validation for key/nonce/cipher constraints.
- **Study notes:** Keeps streaming internals encapsulated for simple call sites.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_encrypt_last.c`
- **Purpose:** Finalizes encryption stream for full+partial payload and computes payload-side `tag_part`.
- **Important symbols/config:** Runs `ocb3_encrypt` on full blocks; partial path uses `Offset_*`, `Pad=E(K,Offset_*)`, emits truncated `C_*`, applies `10*` padding into checksum, encrypts `(checksum xor offset xor L_$)` into `tag_part`.
- **Dependencies:** `ocb3_encrypt`, `ocb3_int_xor_blocks`, `cipher_descriptor[..].ecb_encrypt`.
- **Integration role:** Mandatory precursor before `ocb3_done`; sets final payload authentication contribution.
- **Risks:** Tail handling must stay bit-identical with decrypt-last logic; mismatch causes deterministic auth failures.
- **Study notes:** Shares near-identical structure with `ocb3_decrypt_last.c`, aiding audit-by-diff.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_init.c`
- **Purpose:** Initializes full OCB3 state, derives L-values, computes nonce-based initial offset, and resets counters/buffers.
- **Important symbols/config:** `_ocb3_int_calc_offset_zero` builds RFC7253-style nonce block, computes `Ktop/Stretch`, extracts `Offset_0`; `polys[]` contains GF doubling reduction constants (64/128-bit entries, though flow enforces 128-bit block ciphers); precomputes `L_star`, `L_dollar`, and `L_[0..31]`.
- **Dependencies:** `cipher_is_valid`, `cipher_descriptor[..].setup/ecb_encrypt`, `ocb3_int_xor_blocks`, `zeromem`.
- **Integration role:** Entry point prerequisite for all OCB3 operations; sets invariants consumed by all later functions.
- **Risks:** Hard requirement `block_length == 16` and `noncelen <= 15`, `taglen <= 16`. `_ocb3_int_calc_offset_zero` swallows ECB error by zeroing `Offset_current` and returning void, so caller cannot distinguish this failure path directly.
- **Study notes:** `block_index` and `ablock_index` start at 1 to keep `ntz(i)` valid in OCB indexing.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_int_ntz.c`
- **Purpose:** Internal helper returning count of trailing zero bits of low 32 bits of input.
- **Important symbols/config:** Masks input with `0xFFFFFFFFUL`; loops until LSB becomes 1.
- **Dependencies:** None beyond standard integer ops and compile guard.
- **Integration role:** Drives selection of precomputed `L_[ntz(i)]` for per-block offset updates.
- **Risks:** Undefined semantic for `x == 0` (infinite loop). Current design avoids zero by initializing indices at 1 and incrementing.
- **Study notes:** Comment says “leading zero bits [from lsb up]”; function is effectively NTZ/CTZ over 32-bit window.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/ocb3/ocb3_int_xor_blocks.c`
- **Purpose:** Internal XOR primitive for block operations with optional in-place optimization.
- **Important symbols/config:** If `out == block_a`, performs `out ^= block_b`; otherwise computes `out = block_a ^ block_b`.
- **Dependencies:** None besides compile guard.
- **Integration role:** Ubiquitous low-level primitive used across init/AAD/payload/tag code paths.
- **Risks:** Uses `int` loop index cast from `unsigned long block_len`; theoretical truncation for oversized lengths (not expected with block-size usage).
- **Study notes:** No special handling for `out == block_b`; still correct with current read/write order, but not explicitly optimized.

