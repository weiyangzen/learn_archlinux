# Research: sources/gaming/wine/libs/tomcrypt/src/ciphers/aes/aes_tab.c

Source group: `group-020200-06d3fa447790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/tomcrypt/src/ciphers/aes/aes.c`

- **Purpose**
  - Implements AES/Rijndael block cipher operations for LibTomCrypt: key setup, ECB encrypt/decrypt, self-test, keysize negotiation, and descriptor registration.
  - Supports both full AES (encrypt+decrypt) and encrypt-only builds via compile-time switches.

- **Important symbols/configuration**
  - Cipher descriptors: `rijndael_desc`, `aes_desc` (or `rijndael_enc_desc`, `aes_enc_desc` under `ENCRYPT_ONLY`).
  - Core APIs (macro-aliased): `SETUP`, `ECB_ENC`, `ECB_DEC`, `ECB_TEST`, `ECB_DONE`, `ECB_KS`.
  - Key schedule helpers: `setup_mix`, `setup_mix2` (`LTC_SMALL_CODE` path).
  - Compile-time flags:
    - `LTC_RIJNDAEL`: enables this unit.
    - `ENCRYPT_ONLY`: removes decrypt/test paths and inverse key schedule.
    - `LTC_SMALL_CODE`: loop/table-space optimized paths.
    - `LTC_CLEAN_STACK`: wraps encrypt/decrypt with `burn_stack`.
    - `LTC_TEST`: enables `ECB_TEST` vectors and iterative checks.
  - Includes `aes_tab.c` with `#define __LTC_AES_TAB_C__` to pull tables/macros into this translation unit.

- **Dependencies**
  - `tomcrypt.h` for types/macros (`symmetric_key`, `ltc_cipher_descriptor`, `LOAD32H`, `STORE32H`, `RORc`, `LTC_ARGCHK`, error codes).
  - Table material from `aes_tab.c` (`Te*`, `Td*`, `Tks*`, `rcon`).
  - Utility functions/macros: `zeromem`, `compare_testvector`, `burn_stack`, `LTC_UNUSED_PARAM`.

- **Integration role**
  - Acts as the algorithm backend wired into LibTomCrypt’s cipher registry through descriptors.
  - Exposes both `"rijndael"` and `"aes"` names with identical block/key parameters, enabling callers to resolve either name.
  - Supplies scheduled keys in `skey->rijndael.{eK,dK,Nr}` for ECB and higher-level modes implemented elsewhere.

- **Risks**
  - Table-based AES (`Te*/Td*`) typically leaks via cache timing on shared hardware; not constant-time.
  - `ECB_DONE` is a no-op; key material lifetime depends on caller hygiene.
  - Feature-flag complexity (`ENCRYPT_ONLY`, `LTC_SMALL_CODE`, `LTC_CLEAN_STACK`) increases test-matrix risk.
  - ECB primitive is easy to misuse at higher layers if mode selection is careless.

- **Study notes**
  - Key schedule branching for 128/192/256-bit keys is explicit; `Nr = 10/12/14` computed from `keylen`.
  - Inverse key setup derives from forward schedule (`rrk` walkback plus `Tks*`/`setup_mix2` transforms).
  - Self-test includes known AES KATs plus 1000x encrypt/decrypt roundtrip stress check.


## FILE: `sources/gaming/wine/libs/tomcrypt/src/ciphers/aes/aes_tab.c`

- **Purpose**
  - Houses precomputed AES lookup tables and related macros/constants used by `aes.c` for fast round and key-schedule transforms.

- **Important symbols/configuration**
  - Encryption tables: `TE0` plus `TE1/TE2/TE3` (or rotate-derived forms in small-code mode), and final-round `Te4`/`Te4_0..Te4_3`.
  - Decryption tables (`!ENCRYPT_ONLY`): `TD0..TD3`, `Td4`, and key-schedule inverse-mix helpers `Tks0..Tks3`.
  - Round constants: `rcon[]`.
  - Macro wiring:
    - `LTC_SMALL_CODE` maps `Te1..Te3`/`Td1..Td3` via rotates from base tables.
    - Non-small-code uses fully expanded tables for speed.
    - `PELI_TAB` changes which `Te4_*` representation is compiled.
  - Gated by `__LTC_AES_TAB_C__` so content is only emitted when intentionally included.

- **Dependencies**
  - Relies on `ulong32` and `RORc` from LibTomCrypt headers.
  - Consumed directly by `aes.c` (same translation unit include pattern).

- **Integration role**
  - Performance-critical data layer for AES round computation and key schedule math.
  - Enables build-time size/speed tradeoffs without changing AES control flow in `aes.c`.

- **Risks**
  - Large static tables increase binary footprint and may affect cache behavior.
  - Table-indexed crypto remains side-channel sensitive on many platforms.
  - Macro-heavy conditional definitions (`LTC_SMALL_CODE`, `PELI_TAB`, `ENCRYPT_ONLY`) can hide build-specific defects if not cross-tested.

- **Study notes**
  - Header comments document algebraic meaning of each table (`S`/`Si` combined with MixColumns coefficients), useful for verifying correctness.
  - `rcon` length (10 entries) matches Rijndael-128 block schedule needs noted in comments.
  - For audits, trace macro expansions (`Te0..Te4_*`, `Td0..Td4`) to confirm which data path a given build actually uses.

