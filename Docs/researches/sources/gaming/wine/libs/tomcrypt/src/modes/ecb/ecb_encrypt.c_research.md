# Research: sources/gaming/wine/libs/tomcrypt/src/modes/ecb/ecb_encrypt.c

Source group: `group-020222-896fa09b0ff6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/modes/ecb/ecb_decrypt.c`

- **Purpose**: Implements ECB-mode bulk decryption entrypoint `ecb_decrypt(...)` for an already-initialized `symmetric_ECB` context.
- **Important symbols/configuration**:
  - `LTC_ECB_MODE`: file is compiled only when ECB mode is enabled.
  - `ecb_decrypt(const unsigned char *ct, unsigned char *pt, unsigned long len, symmetric_ECB *ecb)`.
  - Validation: `LTC_ARGCHK`, `cipher_is_valid`, and `len % block_length == 0`.
  - Fast path: `cipher_descriptor[...].accel_ecb_decrypt` (block-count API).
  - Fallback path: per-block `cipher_descriptor[...].ecb_decrypt`.
- **Dependencies**:
  - `tomcrypt.h` types/macros.
  - Global `cipher_descriptor[]` table and cipher virtual methods.
  - `symmetric_ECB` fields: `cipher`, `key`.
- **Integration role**: Core runtime ECB decrypt worker used after `ecb_start`; paired with `ecb_done`.
- **Risks/edge cases**:
  - Rejects non-block-multiple lengths (`CRYPT_INVALID_ARG`); no padding handling.
  - ECB is pattern-leaking by design; insecure for most structured data.
  - No explicit overlap checks for `ct`/`pt`; behavior depends on cipher backend expectations.
- **Study notes**:
  - Accel API takes **number of blocks**, not bytes.
  - Fallback loop advances pointers by `block_length` each iteration.

## `sources/gaming/wine/libs/tomcrypt/src/modes/ecb/ecb_done.c`

- **Purpose**: Finalizes/tears down ECB context with `ecb_done(...)`.
- **Important symbols/configuration**:
  - `LTC_ECB_MODE`.
  - `ecb_done(symmetric_ECB *ecb)`.
  - Calls cipher-specific `done(&ecb->key)` after `cipher_is_valid`.
- **Dependencies**:
  - `tomcrypt.h`, `cipher_descriptor[]`, `symmetric_ECB`.
- **Integration role**: Lifecycle end step after ECB operations; releases/cleans cipher key schedule state.
- **Risks/edge cases**:
  - Assumes descriptor `done` function is valid for registered cipher.
  - No explicit memory zeroization shown here; depends on cipher `done` implementation.
- **Study notes**:
  - Minimal wrapper; correctness/security hinges on underlying cipher backend cleanup.

## `sources/gaming/wine/libs/tomcrypt/src/modes/ecb/ecb_encrypt.c`

- **Purpose**: Implements ECB-mode bulk encryption entrypoint `ecb_encrypt(...)`.
- **Important symbols/configuration**:
  - `LTC_ECB_MODE`.
  - `ecb_encrypt(const unsigned char *pt, unsigned char *ct, unsigned long len, symmetric_ECB *ecb)`.
  - Checks: non-null args, valid cipher index, length block alignment.
  - Fast path: `accel_ecb_encrypt`.
  - Fallback loop: `ecb_encrypt` one block at a time.
- **Dependencies**:
  - `tomcrypt.h` interfaces.
  - `cipher_descriptor[]` methods and block metadata.
  - `symmetric_ECB` key state.
- **Integration role**: Main ECB encrypt worker called between `ecb_start` and `ecb_done`.
- **Risks/edge cases**:
  - No padding; caller must pre-pad and pass aligned `len`.
  - ECB mode leaks block equality patterns.
  - In-place/overlap semantics are backend-dependent and not enforced here.
- **Study notes**:
  - Mirrors decrypt implementation structurally; useful for auditing symmetry of error/length handling.

## `sources/gaming/wine/libs/tomcrypt/src/modes/ecb/ecb_start.c`

- **Purpose**: Initializes ECB context via `ecb_start(...)`.
- **Important symbols/configuration**:
  - `LTC_ECB_MODE`.
  - `ecb_start(int cipher, const unsigned char *key, int keylen, int num_rounds, symmetric_ECB *ecb)`.
  - Stores `ecb->cipher` and `ecb->blocklen`.
  - Invokes cipher-specific `setup(key, keylen, num_rounds, &ecb->key)`.
- **Dependencies**:
  - `tomcrypt.h`.
  - `cipher_is_valid`, `cipher_descriptor[cipher].block_length`, `setup`.
- **Integration role**: Lifecycle start for ECB; prepares key schedule and mode context for encrypt/decrypt.
- **Risks/edge cases**:
  - Key-length/round constraints are delegated to cipher `setup`; errors bubble up.
  - No IV/nonce concept (expected for ECB, but security limitation).
- **Study notes**:
  - `num_rounds=0` means cipher default rounds (per doc comment).
  - `blocklen` cached in state, but encrypt/decrypt still read descriptor block size directly.

