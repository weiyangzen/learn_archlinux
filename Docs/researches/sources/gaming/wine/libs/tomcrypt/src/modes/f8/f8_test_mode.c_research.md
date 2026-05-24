# Research: sources/gaming/wine/libs/tomcrypt/src/modes/f8/f8_test_mode.c

Source group: `group-020223-e514692b2c80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/modes/f8/f8_decrypt.c`
- **Purpose:** Implements F8 “decrypt” API by delegating to `f8_encrypt`, reflecting stream-cipher symmetry (`pt = ct XOR keystream`, same operation both directions).
- **Important symbols/config:** `LTC_F8_MODE` gate; `LTC_ARGCHK` for null checks.
- **Dependencies:** `tomcrypt.h`; `f8_encrypt(...)`.
- **Integration role:** Public mode API completeness; callers can use explicit decrypt entrypoint without special handling.
- **Risks:** No independent logic; correctness fully depends on `f8_encrypt` behavior/state synchronization.
- **Study notes:** Useful as a design signal that F8 is treated as keystream XOR mode in this implementation.

### `sources/gaming/wine/libs/tomcrypt/src/modes/f8/f8_done.c`
- **Purpose:** Finalizes an F8 context and releases underlying block-cipher key schedule.
- **Important symbols/config:** `cipher_is_valid(f8->cipher)`; `cipher_descriptor[f8->cipher].done(&f8->key)`.
- **Dependencies:** global `cipher_descriptor` table from LibTomCrypt.
- **Integration role:** Required lifecycle endpoint after `f8_start`; avoids key-schedule/resource leaks.
- **Risks:** Assumes descriptor `done` is safe for current key state; no explicit state zeroization of full `symmetric_F8` here.
- **Study notes:** Track whether higher-level code wipes `symmetric_F8` after `f8_done` if sensitive-state scrubbing is required.

### `sources/gaming/wine/libs/tomcrypt/src/modes/f8/f8_encrypt.c`
- **Purpose:** Core F8 processing routine (encrypt/decrypt stream transformation).
- **Important symbols/config:** `f8->IV`, `f8->MIV`, `f8->blockcnt`, `f8->padlen`, `f8->blocklen`; `STORE32H` block counter injection; `LTC_FAST` optimized block loop.
- **Dependencies:** `cipher_is_valid`; `cipher_descriptor[..].ecb_encrypt`; `zeromem`; fast-type macros (`LTC_FAST_TYPE_PTR_CAST`).
- **Integration role:** Main data path for F8 mode used by both encrypt and decrypt APIs.
- **Risks:** Stateful and mutation-heavy; misuse across message boundaries or concurrency can desynchronize keystream. Counter is 32-bit injected into last 4 bytes; very long streams risk counter wrap semantics. In-place behavior appears intended but relies on sequential pointer use.
- **Study notes:** Verify call patterns around re-init (`f8_setiv`/`f8_start`) and maximum processed length expectations vs `blockcnt` rollover.

### `sources/gaming/wine/libs/tomcrypt/src/modes/f8/f8_getiv.c`
- **Purpose:** Exposes current internal IV/state block to caller.
- **Important symbols/config:** buffer-size handshake via `*len`; returns `CRYPT_BUFFER_OVERFLOW` and required size when too small.
- **Dependencies:** `XMEMCPY`; `symmetric_F8.blocklen/IV`.
- **Integration role:** State export for checkpointing or protocol-level IV/state handling.
- **Risks:** Returns evolving internal state, not necessarily original caller-supplied IV; misuse could break interoperability expectations.
- **Study notes:** Doc tag says `@file ofb_getiv.c` (likely copy/paste typo), but function behavior is F8-specific.

### `sources/gaming/wine/libs/tomcrypt/src/modes/f8/f8_setiv.c`
- **Purpose:** Sets/refreshes F8 IV-derived keystream state.
- **Important symbols/config:** requires `len == blocklen`; sets `padlen = 0`; computes `f8->IV = E_k(IV)`.
- **Dependencies:** `cipher_is_valid`; `cipher_descriptor[..].ecb_encrypt`.
- **Integration role:** Re-synchronization entrypoint between packets/frames/messages without rebuilding full context.
- **Risks:** Only updates `IV`/`padlen`; does not touch `MIV`/`blockcnt`, so semantics depend on expected lifecycle and may surprise if caller assumes full reset.
- **Study notes:** Compare intended behavior with spec/use-sites to confirm whether `blockcnt` continuity across `setiv` is deliberate.

### `sources/gaming/wine/libs/tomcrypt/src/modes/f8/f8_start.c`
- **Purpose:** Initializes `symmetric_F8` context, derives masked IV component (`MIV`) using salted key material, then installs normal encryption key schedule.
- **Important symbols/config:** `tkey[MAXBLOCKSIZE]`; `tkey = key XOR salt_key`, then XOR `0x55` extension up to `keylen`; initializes `blockcnt=0`, `padlen=blocklen`.
- **Dependencies:** `cipher_is_valid`; `cipher_descriptor[..].setup/ecb_encrypt/done`; `zeromem`; optional `LTC_FAST` block alignment check.
- **Integration role:** Mandatory setup before data processing; encapsulates F8-specific IV salting derivation.
- **Risks:** `keylen`/`skeylen` loops cap writes to `MAXBLOCKSIZE`, but `setup(tkey, keylen, ...)` still uses caller `keylen`; safety relies on cipher keylen validation. Temporary key is zeroed, but `MIV` persists by design.
- **Study notes:** This file defines the mode’s most critical cryptographic behavior; verify against target F8 spec/profile when auditing interoperability/security.

### `sources/gaming/wine/libs/tomcrypt/src/modes/f8/f8_test_mode.c`
- **Purpose:** Self-test vector for F8 mode (AES/Rijndael) under `LTC_TEST`.
- **Important symbols/config:** fixed `key`, `salt`, `IV`, `pt`, expected `ct`; `find_cipher("aes")` fallback to `"rijndael"`; `compare_testvector`.
- **Dependencies:** `f8_start`, `f8_encrypt`, `f8_done`; cipher registry.
- **Integration role:** Regression guard proving algorithm wiring and state transitions for a known vector.
- **Risks:** Single vector, encrypt-only path; limited coverage (no explicit `f8_setiv/getiv`, partial-block edge cases, or long-stream counter behavior).
- **Study notes:** Good baseline sanity check; broader assurance would need additional vectors and lifecycle/state API tests.

