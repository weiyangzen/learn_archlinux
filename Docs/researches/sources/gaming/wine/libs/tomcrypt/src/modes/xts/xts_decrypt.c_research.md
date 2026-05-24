# Research: sources/gaming/wine/libs/tomcrypt/src/modes/xts/xts_decrypt.c

Source group: `group-020226-8f6d4d75874e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/modes/xts/xts_decrypt.c`
- Purpose: Implements XTS-mode decryption, including full-block processing and ciphertext-stealing handling for trailing partial blocks.
- Important symbols/configuration: `_tweak_uncrypt()` (XOR with tweak, ECB decrypt with `key1`, XOR back, then `xts_mult_x()`), `xts_decrypt()`, `LTC_XTS_MODE`, optional `LTC_FAST` word-wise XOR path, optional `accel_xts_decrypt` fast path.
- Dependencies: `tomcrypt.h`, global `cipher_descriptor[]`, `cipher_is_valid()`, cipher callbacks (`ecb_encrypt`, `ecb_decrypt`, `accel_xts_decrypt`), `xts_mult_x()`, `XMEMCPY`, `LTC_ARGCHK`.
- Integration role: Core decrypt path for LibTomCrypt XTS API; expects `symmetric_xts` initialized by `xts_start()` and final cleanup via `xts_done()`. Uses `key2` for tweak encryption/decryption and `key1` for data block transform.
- Risks: Input/output overlap behavior is not validated here; accelerated path correctness depends on a contract that `tweak` is left encrypted on output; tweak buffer is mutated internally then restored (callers relying on exact tweak lifecycle should note this); no authentication/integrity (XTS provides confidentiality only).
- Study notes: Partial-block logic follows XTS ciphertext stealing: decrypt `m-1` under next tweak, swap bytes with tail block, then decrypt reconstructed prior block with current tweak.

### `sources/gaming/wine/libs/tomcrypt/src/modes/xts/xts_done.c`
- Purpose: Releases cipher state for both XTS keys.
- Important symbols/configuration: `xts_done(symmetric_xts *xts)`, `LTC_ARGCHKVD`, `cipher_descriptor[xts->cipher].done`.
- Dependencies: `tomcrypt.h`, cipher descriptor `done()` callback, `LTC_XTS_MODE`.
- Integration role: Teardown counterpart to `xts_start()`; should be called when an XTS context is no longer needed.
- Risks: Assumes `xts->cipher` and both key schedules are valid/initialized; no internal guard against double-finalization or partially initialized state.
- Study notes: Minimal wrapper; lifecycle correctness is enforced by caller discipline.

### `sources/gaming/wine/libs/tomcrypt/src/modes/xts/xts_encrypt.c`
- Purpose: Implements XTS-mode encryption, including full-block flow and ciphertext stealing for non-multiple-of-16 lengths.
- Important symbols/configuration: `_tweak_crypt()` (XOR with tweak, ECB encrypt with `key1`, XOR back, then `xts_mult_x()`), `xts_encrypt()`, `LTC_FAST`, optional `accel_xts_encrypt`.
- Dependencies: `tomcrypt.h`, `cipher_descriptor[]`, `cipher_is_valid()`, `xts_mult_x()`, `XMEMCPY`, `LTC_ARGCHK`.
- Integration role: Main XTS encrypt primitive in LibTomCrypt; coordinated with `xts_start()`/`xts_done()` and shared tweak math in `xts_mult_x.c`.
- Risks: Same acceleration contract sensitivity as decrypt path (`tweak` expected encrypted after accel call); no overlap checks for `pt`/`ct`; tweak argument is temporarily transformed and then restored; still no authenticity guarantees.
- Study notes: Partial-block path encrypts `m-1`, emits first `mo` bytes as last ciphertext fragment, rebuilds a 16-byte block, then re-encrypts to produce `Cm-1` (standard XTS steal/swap sequence).

### `sources/gaming/wine/libs/tomcrypt/src/modes/xts/xts_init.c`
- Purpose: Initializes XTS state with two independent keys over one block cipher.
- Important symbols/configuration: `xts_start()`, `key1` (data key), `key2` (tweak key), `cipher_descriptor[cipher].setup`, block length check `== 16`, `xts->cipher` assignment.
- Dependencies: `tomcrypt.h`, `cipher_is_valid()`, cipher descriptor setup routine, `LTC_XTS_MODE`.
- Integration role: Required constructor before `xts_encrypt()`/`xts_decrypt()`.
- Risks: If second `setup()` fails, first key setup is not explicitly unwound in this function; only 128-bit block ciphers are accepted (by design for XTS in this implementation).
- Study notes: Captures XTS’s dual-key requirement and enforces block-size compatibility early.

### `sources/gaming/wine/libs/tomcrypt/src/modes/xts/xts_mult_x.c`
- Purpose: Implements tweak update by multiplication by `x` in GF(2^128) (LFSR-style shift with reduction).
- Important symbols/configuration: `xts_mult_x(unsigned char *I)`, byte-wise carry propagation, final reduction with `0x87` when top carry is set.
- Dependencies: `tomcrypt.h`, `LTC_XTS_MODE`; called by both tweak encrypt/decrypt helpers.
- Integration role: Shared low-level primitive that advances per-block tweak state across XTS streams.
- Risks: Endianness/byte-order assumptions are encoded in this byte iteration order; correctness depends on consistency with the rest of the XTS implementation (it is internally consistent here).
- Study notes: This is the core finite-field step enabling per-block tweak derivation without extra cipher calls.

