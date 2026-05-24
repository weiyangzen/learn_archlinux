# Research: sources/gaming/wine/libs/tomcrypt/src/modes/cfb/cfb_decrypt.c

Source group: `group-020220-cd9b9be3d5fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cfb/cfb_decrypt.c`
- **Purpose**: Byte-wise CFB decryption routine (`cfb_decrypt`) for an existing `symmetric_CFB` state.
- **Important symbols/config**:
  - `cfb_decrypt(const unsigned char *ct, unsigned char *pt, unsigned long len, symmetric_CFB *cfb)`
  - Validates inputs with `LTC_ARGCHK`.
  - Validates cipher via `cipher_is_valid(cfb->cipher)`.
  - Validates state bounds: `blocklen` against `sizeof(cfb->IV)`, `padlen` against `sizeof(cfb->pad)`.
- **Core behavior**:
  - When `padlen == blocklen`, encrypts previous feedback block (`cfb->pad`) into `cfb->IV` via `ecb_encrypt`.
  - Decrypt byte: `pt = ct ^ IV[padlen]`.
  - Stores ciphertext byte into `pad[padlen]` (CFB feedback update).
- **Dependencies**:
  - `tomcrypt.h`, `symmetric_CFB`, `cipher_descriptor[]`, `ecb_encrypt`, `CRYPT_*` status codes.
- **Integration role**: Runtime transform step after `cfb_start`/`cfb_setiv`; advances feedback state for streaming decryption.
- **Risks / study notes**:
  - Stateful API: wrong reuse/order will desynchronize stream.
  - No internal check that `blocklen > 0`; relies on descriptor correctness and prior init.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cfb/cfb_done.c`
- **Purpose**: Finalizer (`cfb_done`) for CFB context.
- **Important symbols/config**:
  - `cfb_done(symmetric_CFB *cfb)`
  - `cipher_is_valid(cfb->cipher)` gate.
  - Calls `cipher_descriptor[cfb->cipher].done(&cfb->key)`.
- **Dependencies**:
  - Cipher descriptor `done` callback and initialized `cfb->key`.
- **Integration role**: Cleanup endpoint after encryption/decryption sequence.
- **Risks / study notes**:
  - Does not wipe `cfb->IV`/`cfb->pad` in this function; sensitive state persistence depends on broader library policy.
  - Assumes `done` callback exists for valid descriptor.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cfb/cfb_encrypt.c`
- **Purpose**: Byte-wise CFB encryption routine (`cfb_encrypt`).
- **Important symbols/config**:
  - `cfb_encrypt(const unsigned char *pt, unsigned char *ct, unsigned long len, symmetric_CFB *cfb)`
  - Same validation pattern as decrypt: args, cipher validity, `blocklen/padlen` bounds.
- **Core behavior**:
  - Rekeys CFB keystream block when `padlen == blocklen`: `IV = E_K(pad)`.
  - Encrypt byte: `ct = pt ^ IV[padlen]`.
  - Stores produced ciphertext into `pad[padlen]` (feedback source for next block).
- **Dependencies**:
  - Same as decrypt (`tomcrypt.h`, descriptor table, `ecb_encrypt`, status codes).
- **Integration role**: Streaming forward transform paired with shared CFB state model used by decrypt.
- **Risks / study notes**:
  - In-place operation (`pt==ct`) appears structurally safe byte-by-byte, but caller must ensure valid buffers.
  - State continuity is mandatory; splitting data across calls must preserve the same `cfb` instance.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cfb/cfb_getiv.c`
- **Purpose**: Exposes current internal CFB vector (`cfb_getiv`).
- **Important symbols/config**:
  - `cfb_getiv(unsigned char *IV, unsigned long *len, symmetric_CFB *cfb)`
  - If caller buffer too small: sets required length and returns `CRYPT_BUFFER_OVERFLOW`.
  - Copies `cfb->IV` using `XMEMCPY`; sets `*len = cfb->blocklen`.
- **Dependencies**:
  - `LTC_ARGCHK`, `XMEMCPY`, `symmetric_CFB` layout.
- **Integration role**: State checkpoint/export API for callers managing stream/session continuity.
- **Risks / study notes**:
  - No `cipher_is_valid` or `blocklen` sanity check here; assumes context already valid.
  - Returned value is current internal `IV` state, not necessarily original caller-supplied IV.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cfb/cfb_setiv.c`
- **Purpose**: Resets CFB chaining state to a new IV (`cfb_setiv`).
- **Important symbols/config**:
  - Validates args and cipher index.
  - Requires `len == cfb->blocklen`, else `CRYPT_INVALID_ARG`.
  - Sets `cfb->padlen = 0`, then computes `cfb->IV = E_K(IV)` using `ecb_encrypt`.
- **Dependencies**:
  - `cipher_is_valid`, descriptor `ecb_encrypt`, existing initialized key in `cfb->key`.
- **Integration role**: Re-initialization hook for new message/segment under same key schedule.
- **Risks / study notes**:
  - Requires key already set up (typically via `cfb_start`).
  - Semantics mirror `cfb_start`: stored `cfb->IV` becomes encrypted IV/keystream block.

### `sources/gaming/wine/libs/tomcrypt/src/modes/cfb/cfb_start.c`
- **Purpose**: Initializes CFB context (`cfb_start`) from cipher, IV, and key material.
- **Important symbols/config**:
  - Sets `cfb->cipher`, `cfb->blocklen = cipher_descriptor[cipher].block_length`.
  - Copies raw IV bytes into `cfb->IV`.
  - Initializes key via descriptor `setup(key, keylen, num_rounds, &cfb->key)`.
  - Sets `padlen = 0`, then encrypts IV in place: `cfb->IV = E_K(cfb->IV)`.
- **Dependencies**:
  - `cipher_is_valid`, descriptor fields `block_length`, `setup`, `ecb_encrypt`.
- **Integration role**: Required entry point before `cfb_encrypt`/`cfb_decrypt`; establishes initial keystream state and key schedule.
- **Risks / study notes**:
  - No explicit local bound check that `block_length` fits `cfb->IV`; relies on descriptor correctness.
  - Uses byte loop copy for IV (not `XMEMCPY`), equivalent but noteworthy for consistency.
  - `num_rounds` passthrough means caller controls non-default round config; interoperability risk if mismatched across peers.

