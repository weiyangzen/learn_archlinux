# Research: sources/gaming/wine/libs/tomcrypt/src/encauth/eax/eax_encrypt_authenticate_memory.c

Source group: `group-020202-110cae7cd326`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/eax/eax_addheader.c`
- **Purpose**: Appends additional associated data (AAD/header metadata) into an in-progress EAX session.
- **Important symbols/config**: `eax_addheader`, `eax_state.headeromac`, `LTC_EAX_MODE`, `LTC_ARGCHK`.
- **Dependencies**: Directly calls `omac_process()` on `headeromac`.
- **Integration role**: Supports streaming/late AAD addition after `eax_init()` and before `eax_done()`.
- **Risks**: Rejects `header == NULL` even when `length == 0`; caller must avoid null pointer in zero-length edge cases.
- **Study notes**: Confirms design intent from `eax_init` comment: header OMAC is intentionally left open for incremental updates.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/eax/eax_decrypt.c`
- **Purpose**: Incremental EAX payload decryption routine.
- **Important symbols/config**: `eax_decrypt`, `eax_state.ctomac`, `eax_state.ctr`.
- **Dependencies**: `omac_process()` over ciphertext, then `ctr_decrypt()`.
- **Integration role**: Used between `eax_init()` and `eax_done()`; authentication state is accumulated while decrypting.
- **Risks**: Produces plaintext before tag verification is finalized; caller must not trust/use plaintext until final tag check passes.
- **Study notes**: OMAC is computed over ciphertext (not plaintext), matching EAX spec behavior.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/eax/eax_decrypt_verify_memory.c`
- **Purpose**: One-shot EAX decrypt + authenticate helper for buffers.
- **Important symbols/config**: `eax_decrypt_verify_memory`, `MAXBLOCKSIZE`, `MIN`, `XMEM_NEQ`, `LTC_CLEAN_STACK`.
- **Dependencies**: `XMALLOC/XFREE`, `eax_init`, `eax_decrypt`, `eax_done`, optional `zeromem`.
- **Integration role**: High-level API wrapper around the streaming primitives.
- **Risks**:
  - Accepts variable/truncated tags (`taglen = MIN(taglen, MAXBLOCKSIZE)`), so policy on minimum tag length must be enforced by caller.
  - Plaintext is output regardless of verification result; `*stat` must gate usage.
- **Study notes**: Correctly defaults `*stat = 0` and returns `CRYPT_OK` even on auth failure, separating transport success from authenticity result.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/eax/eax_done.c`
- **Purpose**: Finalizes EAX and emits authentication tag.
- **Important symbols/config**: `eax_done`, `eax->N`, `headeromac`, `ctomac`, `ctr_done`, `MAXBLOCKSIZE`.
- **Dependencies**: `omac_done()` for header and ciphertext MACs, `ctr_done()`, heap scratch buffers.
- **Integration role**: Terminal step after any `eax_addheader` + encrypt/decrypt operations.
- **Risks**:
  - Tag length is caller-limited via `*taglen`; overly short requested tags weaken authenticity.
  - Assumes OMAC outputs are compatible lengths; code intentionally reuses `len` without reset.
- **Study notes**: Tag construction is EAX core combine step: `N xor H xor C`.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/eax/eax_encrypt.c`
- **Purpose**: Incremental EAX payload encryption routine.
- **Important symbols/config**: `eax_encrypt`, `eax_state.ctr`, `eax_state.ctomac`.
- **Dependencies**: `ctr_encrypt()`, then `omac_process()` over produced ciphertext.
- **Integration role**: Streaming payload path paired with `eax_init()`/`eax_done()`.
- **Risks**: Same ordering caveat as decrypt side: integrity is only final after `eax_done()`.
- **Study notes**: OMAC-after-encrypt ordering ensures MAC covers transmitted ciphertext bytes.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/eax/eax_encrypt_authenticate_memory.c`
- **Purpose**: One-shot EAX encrypt + tag generation helper.
- **Important symbols/config**: `eax_encrypt_authenticate_memory`, `LTC_CLEAN_STACK`.
- **Dependencies**: `XMALLOC/XFREE`, `eax_init`, `eax_encrypt`, `eax_done`.
- **Integration role**: Convenience API over the lower-level stateful interface.
- **Risks**:
  - No explicit `XMALLOC` null check for `eax`; behavior depends on `LTC_ARGCHK` in `eax_init` and may return arg error instead of `CRYPT_MEM`.
  - Under `LTC_CLEAN_STACK`, `zeromem(eax, ...)` assumes `eax` is safe to pass (macro behavior matters if null).
- **Study notes**: Compared with decrypt wrapper, allocation/error-hardening is less defensive.

### `sources/gaming/wine/libs/tomcrypt/src/encauth/eax/eax_init.c`
- **Purpose**: Builds full EAX session state from cipher/key/nonce/header.
- **Important symbols/config**:
  - `cipher_is_valid`, `cipher_descriptor[cipher].block_length`
  - Domain-separated OMAC prefixes: `[0]_n` for nonce (`N`), `[1]_n` for header, `[2]_n` for ciphertext.
  - `ctr_start(..., CTR_COUNTER_BIG_ENDIAN, ...)`
- **Dependencies**: OMAC primitives (`omac_init/process/done`), CTR mode setup, heap scratch buffers, `MAXBLOCKSIZE`.
- **Integration role**: Root constructor for all EAX operations; prepares `eax->N`, `headeromac`, `ctomac`, and CTR state.
- **Risks**:
  - Uses runtime `blklen` with fixed `MAXBLOCKSIZE` temporary buffers; safety relies on descriptor constraints.
  - Nonce uniqueness is caller responsibility; nonce reuse breaks EAX security.
- **Study notes**: Header OMAC is intentionally left unfinished so `eax_addheader()` can append AAD later; this is key to streaming AAD semantics.

