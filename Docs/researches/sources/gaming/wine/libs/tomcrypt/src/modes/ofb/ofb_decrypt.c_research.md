# Research: sources/gaming/wine/libs/tomcrypt/src/modes/ofb/ofb_decrypt.c

Source group: `group-020225-6c3015645d2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/modes/ofb/ofb_decrypt.c`

**Purpose**
- Implements OFB “decrypt” entrypoint, but OFB is stream-like so decrypt is identical to encrypt.

**Important symbols / configuration**
- `ofb_decrypt(const unsigned char *ct, unsigned char *pt, unsigned long len, symmetric_OFB *ofb)`
- Guarded by `#ifdef LTC_OFB_MODE`.
- Uses `LTC_ARGCHK` for null-pointer validation.

**Dependencies**
- `tomcrypt.h`
- `ofb_encrypt(...)` (directly delegates)
- Shared `symmetric_OFB` state definition from LibTomCrypt.

**Integration role**
- API symmetry layer: callers can use decrypt-specific function name while reusing encryption core.

**Risks**
- Behavioral dependence on `ofb_encrypt` correctness and state handling.
- Stateful mode: wrong context reuse/order still breaks correctness/security even though decrypt path is simple.

**Study notes**
- Good example of OFB property `P = C XOR keystream`, same operation as encryption.


## `sources/gaming/wine/libs/tomcrypt/src/modes/ofb/ofb_done.c`

**Purpose**
- Finalizes an OFB context by calling the underlying block cipher cleanup.

**Important symbols / configuration**
- `ofb_done(symmetric_OFB *ofb)`
- Checks `ofb` via `LTC_ARGCHK`.
- Validates `ofb->cipher` with `cipher_is_valid`.
- Calls `cipher_descriptor[ofb->cipher].done(&ofb->key)`.

**Dependencies**
- Global cipher registry: `cipher_descriptor[]`
- Cipher validation helper: `cipher_is_valid(...)`
- `LTC_OFB_MODE` compile gate.

**Integration role**
- Lifecycle endpoint after `ofb_start`, ensuring cipher backend key state is released/cleaned per descriptor implementation.

**Risks**
- No explicit zeroization of `ofb->IV`/metadata here; relies on backend `done` behavior and caller memory hygiene.
- If descriptor `done` is weak/no-op, sensitive key schedule remnants may persist.

**Study notes**
- OFB wrapper delegates teardown to cipher plugin architecture rather than mode-specific wiping.


## `sources/gaming/wine/libs/tomcrypt/src/modes/ofb/ofb_encrypt.c`

**Purpose**
- Core OFB byte-stream transform (used for both encryption and decryption).

**Important symbols / configuration**
- `ofb_encrypt(const unsigned char *pt, unsigned char *ct, unsigned long len, symmetric_OFB *ofb)`
- Validates pointers and cipher index.
- Validates `ofb->blocklen` and `ofb->padlen` bounds against `sizeof(ofb->IV)`.
- Keystream generation step:
  - When `padlen == blocklen`, runs `ecb_encrypt(ofb->IV, ofb->IV, &ofb->key)`, resets `padlen=0`.
  - XORs bytewise with `ofb->IV[padlen++]`.

**Dependencies**
- `cipher_is_valid`
- `cipher_descriptor[...].ecb_encrypt`
- `symmetric_OFB` fields: `IV`, `key`, `blocklen`, `padlen`.

**Integration role**
- Central mode logic called directly by user or via `ofb_decrypt`.
- Consumes/updates mutable OFB state across calls for streaming operation.

**Risks**
- Stateful API misuse (reusing IV with same key, desynchronized `padlen`) can catastrophically weaken confidentiality.
- In-place `ecb_encrypt` on IV assumes cipher implementation supports src==dst.
- No internal locking; concurrent use of one context is unsafe.

**Study notes**
- `padlen` acts as byte cursor into current keystream block.
- OFB turns block cipher into synchronous stream cipher; no padding semantics here.


## `sources/gaming/wine/libs/tomcrypt/src/modes/ofb/ofb_getiv.c`

**Purpose**
- Exposes current OFB IV/state block to caller.

**Important symbols / configuration**
- `ofb_getiv(unsigned char *IV, unsigned long *len, symmetric_OFB *ofb)`
- Buffer-size handshake:
  - If caller buffer too small, sets `*len=blocklen`, returns `CRYPT_BUFFER_OVERFLOW`.
  - Else copies `ofb->IV` and sets resulting `*len`.

**Dependencies**
- `XMEMCPY`
- `symmetric_OFB::IV`, `blocklen`
- `LTC_ARGCHK`, `LTC_OFB_MODE`.

**Integration role**
- Enables checkpointing/serialization-like behavior for stream position continuity.

**Risks**
- Only IV block exported, not `padlen`; restoring stream mid-block may be incomplete unless caller also tracks position elsewhere.
- Exposes internal chaining value; careless handling may leak sensitive stream state.

**Study notes**
- Return contract follows common LibTomCrypt “query needed length then copy” pattern.


## `sources/gaming/wine/libs/tomcrypt/src/modes/ofb/ofb_setiv.c`

**Purpose**
- Resets OFB chaining state from caller-provided IV.

**Important symbols / configuration**
- `ofb_setiv(const unsigned char *IV, unsigned long len, symmetric_OFB *ofb)`
- Validates cipher index and exact IV length (`len == blocklen`).
- Sets `ofb->padlen = 0` then computes first internal state via `ecb_encrypt(IV, ofb->IV, &ofb->key)`.

**Dependencies**
- `cipher_is_valid`
- `cipher_descriptor[...].ecb_encrypt`
- OFB state fields `blocklen`, `padlen`, `IV`, `key`.

**Integration role**
- Reinitialization hook for existing context without re-running key setup.

**Risks**
- Semantics differ from `ofb_start` (here IV is immediately encrypted); easy to misuse if caller assumes raw IV storage.
- IV reuse with same key still insecure for OFB keystream uniqueness.

**Study notes**
- Important to reconcile with `ofb_start`: start copies IV raw; first keystream block produced on first use. `setiv` precomputes it and forces immediate byte use from that block (`padlen=0`).


## `sources/gaming/wine/libs/tomcrypt/src/modes/ofb/ofb_start.c`

**Purpose**
- Initializes OFB context with cipher, IV, and key material.

**Important symbols / configuration**
- `ofb_start(int cipher, const unsigned char *IV, const unsigned char *key, int keylen, int num_rounds, symmetric_OFB *ofb)`
- Validates cipher via `cipher_is_valid`.
- Initializes:
  - `ofb->cipher`
  - `ofb->blocklen = cipher_descriptor[cipher].block_length`
  - Copies IV bytes into `ofb->IV`
  - `ofb->padlen = ofb->blocklen` (forces keystream refresh on first byte processed)
- Calls `cipher_descriptor[cipher].setup(...)`.

**Dependencies**
- Cipher descriptor table (`block_length`, `setup`)
- `symmetric_OFB` layout
- `LTC_OFB_MODE`.

**Integration role**
- Entry point for mode lifecycle: must precede `ofb_encrypt/decrypt`, optionally followed by `ofb_done`.

**Risks**
- IV length is not passed/validated here; assumes caller supplies at least block length bytes.
- `blocklen` trusted from descriptor; no local bounds check against `sizeof(ofb->IV)` in this function.

**Study notes**
- `num_rounds` passthrough allows cipher-specific override; `0` means descriptor default.
- Design relies on global cipher-plugin metadata for all key/block parameters.

