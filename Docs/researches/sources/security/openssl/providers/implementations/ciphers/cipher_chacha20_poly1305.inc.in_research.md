# Research: sources/security/openssl/providers/implementations/ciphers/cipher_chacha20_poly1305.inc.in

Source group: `group-027043-7246148f555a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ocb.c`
- **Purpose:** Provider-side AES-OCB AEAD implementation (init/update/final/ctx params/dispatch).
- **Important symbols/config:** `OCB_DEFAULT_TAG_LEN=16`, IV bounds `1..15`, `iv_state` transitions, buffered partial block handling for both AAD/data, `IMPLEMENT_cipher(...)` for 128/192/256.
- **Dependencies/integration:** Uses `CRYPTO_ocb128_*`, generic provider cipher helpers, generated param decoders (`cipher_aes_ocb.inc`), and HW key init via `ossl_prov_cipher_hw_aes_ocb`.
- **Risks:** Strict sequencing (`key_set`, IV state, decrypt tag pre-set), one-block buffering correctness, tag length/IV length validation paths.
- **Study notes:** Track AAD-vs-data path (`out==NULL` => AAD), and finalization differences (encrypt gets tag; decrypt verifies tag).

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ocb.h`
- **Purpose:** Defines `PROV_AES_OCB_CTX` and OCB HW selector API.
- **Important symbols/config:** `OCB_MAX_TAG_LEN/AAD_LEN/DATA_LEN` all `AES_BLOCK_SIZE`; context holds encrypt/decrypt key schedules, `OCB128_CONTEXT`, tag/data/aad buffers.
- **Dependencies/integration:** Depends on `prov/ciphercommon.h`, `aes_platform.h`, low-level `AES_KEY`; consumed by OCB core/HW files.
- **Risks:** Struct layout sensitivity (`base` must be first), key schedule + copied OCB context consistency.
- **Study notes:** `key_set` and `iv_state` are central lifecycle controls.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ocb.inc.in`
- **Purpose:** Template generating OSSL_PARAM decoder structs/functions for OCB set/get ctx params.
- **Important symbols/config:** Set supports `KEYLEN`, `AEAD_IVLEN`, `AEAD_TAG`; get supports `KEYLEN`, `IVLEN`, `AEAD_TAGLEN`, `IV`, `UPDATED_IV`, `AEAD_TAG`.
- **Dependencies/integration:** Uses `OpenSSL::paramnames::produce_param_decoder`; output consumed by `cipher_aes_ocb.c`.
- **Risks:** Decoder/schema drift would break parameter parsing at runtime.
- **Study notes:** Compare generated list names with `*_set_ctx_params_list`/`*_get_ctx_params_list` usage.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ocb_hw.c`
- **Purpose:** OCB HW key-setup selection and OCB context initialization.
- **Important symbols/config:** `OCB_SET_KEY_FN(...)` macro sets enc/dec keys and calls `CRYPTO_ocb128_init`; runtime branches for AESNI/SPARC/RISC-V/generic.
- **Dependencies/integration:** Uses low-level AES backends (`HWAES`, `vpaes`, `aesni`, `rv*`), exports `ossl_prov_cipher_hw_aes_ocb`.
- **Risks:** Platform-conditional paths; fallback behavior for unsupported key sizes (notably some RISC-V branches).
- **Study notes:** Verify encrypt/decrypt stream function pointers and that both enc/dec keys are always initialized.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_siv.c`
- **Purpose:** Provider dispatch and parameter handling for AES-SIV mode.
- **Important symbols/config:** `SIV_FLAGS=AEAD_FLAGS`, doubled key size via macro (`2 * kbits`), fixed `taglen=SIV_LEN`.
- **Dependencies/integration:** Uses `PROV_CIPHER_HW_AES_SIV` methods (`initkey/cipher/settag/setspeed/cleanup/dupctx`), generated param decoders, provider libctx.
- **Risks:** Decrypt requires tag setup; key length immutability; state correctness delegated heavily to HW layer.
- **Study notes:** `siv_cipher` handles AAD when `out==NULL`; final uses `cipher(..., NULL, 0)`.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_siv.h`
- **Purpose:** Defines SIV provider context and HW vtable.
- **Important symbols/config:** `PROV_CIPHER_HW_AES_SIV` callbacks; `PROV_AES_SIV_CTX` includes `SIV128_CONTEXT`, fetched `EVP_CIPHER *ctr/*cbc`, `keylen` is twice underlying AES key.
- **Dependencies/integration:** Depends on `crypto/siv.h`, provider cipher common infrastructure.
- **Risks:** Ownership/lifetime of fetched `EVP_CIPHER` objects and copied context internals.
- **Study notes:** `mode`, `enc`, and `taglen` govern API behavior; HW abstraction is primary.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_siv.inc.in`
- **Purpose:** Generates decoder helpers for SIV ctx params.
- **Important symbols/config:** Get: `KEYLEN`, `AEAD_TAGLEN`, `AEAD_TAG`; Set: `KEYLEN`, `SPEED`, `AEAD_TAG`.
- **Dependencies/integration:** Perl template consumed by SIV C file.
- **Risks:** Mis-specified param types break interoperability with EVP params.
- **Study notes:** `SPEED` is nonstandard tuning knob exposed by this provider path.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_siv_hw.c`
- **Purpose:** Core AES-SIV HW implementation using fetched AES-CBC/AES-CTR EVP ciphers + `ossl_siv128_*`.
- **Important symbols/config:** `aes_siv_initkey` splits input key in half; fetches CBC/CTR by key size; dupctx refs ciphers and deep-copies SIV state.
- **Dependencies/integration:** `EVP_CIPHER_fetch/free/up_ref`, `ossl_siv128_init/copy_ctx/set_tag/speed/finish`.
- **Risks:** Fetch failure path; dupctx cleanup correctness on partial failure; algorithm availability constraints.
- **Study notes:** Encryption/decryption/data/AAD/final all routed through `aes_siv_cipher`.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_wrp.c`
- **Purpose:** AES Key Wrap / WrapPad / inverse variants dispatch and execution.
- **Important symbols/config:** IV lengths: pad=4, nopad=8; `WRAP_FLAGS` and `WRAP_FLAGS_INV`; one-shot update enforced via `updated` flag.
- **Dependencies/integration:** Uses `CRYPTO_128_wrap[_pad]/unwrap[_pad]`, low-level AES set key/encrypt/decrypt, generated param decoder for keylen.
- **Risks:** Single-update contract (second update fails), strict input length checks, inverse-cipher transform selection complexity.
- **Study notes:** `out==NULL` returns required output size semantics; final is always zero output.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_wrp.inc.in`
- **Purpose:** Generates wrap set-ctx-param decoder.
- **Important symbols/config:** Only `OSSL_CIPHER_PARAM_KEYLEN`.
- **Dependencies/integration:** Consumed by `aes_wrap_set_ctx_params`.
- **Risks:** Minimal surface; keylen enforcement only.
- **Study notes:** Wrap mode keeps parameter model intentionally narrow.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_xts.c`
- **Purpose:** Provider AES-XTS dispatch, init, update/final/cipher, key-difference enforcement.
- **Important symbols/config:** `AES_XTS_FLAGS=CUSTOM_IV`, max data unit check (`XTS_MAX_BLOCKS_PER_DATA_UNIT`), `aes_xts_check_keys_differ`.
- **Dependencies/integration:** Generic provider init helpers, HW layer `ossl_prov_cipher_hw_aes_xts`, optional s390x fast-path include.
- **Risks:** Duplicate-key rejection behavior differs by build/runtime policy (`ossl_aes_xts_allow_insecure_decrypt`), strict minimum input size/block limits.
- **Study notes:** `aes_xts_cipher` is core; `stream_update` wraps it with buffer-size/error mapping.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_xts.h`
- **Purpose:** XTS context/type declarations and HW API.
- **Important symbols/config:** `ossl_aes_xts_allow_insecure_decrypt` external policy knob; `PROV_AES_XTS_CTX` has two key schedules + `XTS128_CONTEXT` + optional platform state.
- **Dependencies/integration:** Used by core, HW, and s390x include.
- **Risks:** `base`/key pointer aliasing after copy; platform union correctness.
- **Study notes:** `stream` pointer optionally enables optimized XTS streams.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_xts.inc.in`
- **Purpose:** Generates decoder for XTS set ctx params.
- **Important symbols/config:** only `KEYLEN`.
- **Dependencies/integration:** Used by `aes_xts_set_ctx_params`.
- **Risks:** Enforces immutable key length; no richer param surface.
- **Study notes:** Keep aligned with EVP expectations for XTS key-size reporting.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_xts_fips.c`
- **Purpose:** Defines `ossl_aes_xts_allow_insecure_decrypt` policy based on `FIPS_MODULE`.
- **Important symbols/config:** FIPS build => `0`; non-FIPS => `1`.
- **Dependencies/integration:** Read by `aes_xts_check_keys_differ`.
- **Risks:** Policy divergence between module types affects decrypt acceptance behavior.
- **Study notes:** Important for compliance/security posture analysis.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_xts_hw.c`
- **Purpose:** AES-XTS hardware key setup, copyctx, and platform-specific dispatch selection.
- **Important symbols/config:** `XTS_SET_KEY_FN(...)` macro wires key1/key2/block funcs/stream funcs; many platform branches (AESNI/SPARC/RISC-V/generic).
- **Dependencies/integration:** Uses low-level AES variants and `PROV_CIPHER_HW` tables; exports `ossl_prov_cipher_hw_aes_xts`.
- **Risks:** Branch-specific key-size handling (notably vector RISC-V conditions), stream pointer correctness across enc/dec.
- **Study notes:** `cipher_hw_aes_xts_copyctx` repairs internal key pointers post-struct copy.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aes_xts_s390x.inc`
- **Purpose:** s390x-specific AES-XTS init/cipher/dup paths using KM instruction family.
- **Important symbols/config:** selects function code by key size; keeps `km` key+tweak+`nap`; handles ciphertext stealing tail manually.
- **Dependencies/integration:** `arch/s390x_arch.h`, `OPENSSL_s390xcap_P`, `s390x_km`, hooks from `cipher_aes_xts.c`.
- **Risks:** Platform-only branch complexity, partial-block handling correctness, state flags (`iv_set/key_set/fc`).
- **Study notes:** Has its own key-difference check and same data-unit upper bound enforcement.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria.c`
- **Purpose:** ARIA non-AEAD mode dispatch registrations (ECB/CBC/OFB/CFB/CTR) with generic macro.
- **Important symbols/config:** `aria_freectx`, `aria_dupctx`, many `IMPLEMENT_generic_cipher(...)`.
- **Dependencies/integration:** Relies on ARIA HW backends and generic provider cipher framework.
- **Risks:** Mostly macro wiring; correctness depends on HW/backend mapping.
- **Study notes:** Dup uses `hw->copyctx`, not raw struct copy.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria.h`
- **Purpose:** ARIA provider context + HW function declarations.
- **Important symbols/config:** `PROV_ARIA_CTX` holds `ARIA_KEY`; ofb/cfb aliases to `*128`.
- **Dependencies/integration:** Included by ARIA core/HW files.
- **Risks:** Minimal; interface/header consistency critical.
- **Study notes:** Mirrors camellia/blowfish style provider patterns.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria_ccm.c`
- **Purpose:** ARIA-CCM AEAD context lifecycle and dispatch.
- **Important symbols/config:** `aria_ccm_newctx` calls `ossl_ccm_initctx`; `dupctx` fixes `ccm_ctx.key` pointer.
- **Dependencies/integration:** `prov/ciphercommon_ccm.h`, ARIA CCM HW provider.
- **Risks:** Pointer fix-up after memdup is essential; otherwise dangling internal key pointer.
- **Study notes:** Uses `IMPLEMENT_aead_cipher(...)` for 128/192/256.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria_ccm.h`
- **Purpose:** ARIA-CCM context definition and HW API.
- **Important symbols/config:** `PROV_ARIA_CCM_CTX` embeds `PROV_CCM_CTX` + `ARIA_KEY`.
- **Dependencies/integration:** Consumed by ccm core/hw.
- **Risks:** Standard struct-layout assumptions (`base` first).
- **Study notes:** Key schedule lives in provider ctx, referenced by CCM generic code.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria_ccm_hw.c`
- **Purpose:** Generic ARIA-CCM HW implementation callbacks.
- **Important symbols/config:** `ccm_aria_initkey` sets ARIA encrypt key and `CRYPTO_ccm128_init`; marks `key_set`.
- **Dependencies/integration:** `ossl_aria_encrypt`, generic CCM helpers for IV/AAD/auth/tag.
- **Risks:** CCM parameter `m/l` correctness inherited from generic ctx setup.
- **Study notes:** Pure wrapper around generic CCM operations once key is initialized.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria_gcm.c`
- **Purpose:** ARIA-GCM context lifecycle and dispatch.
- **Important symbols/config:** `aria_gcm_newctx` -> `ossl_gcm_initctx`; `dupctx` repairs `gcm.key` pointer.
- **Dependencies/integration:** GCM generic framework + ARIA GCM HW.
- **Risks:** Same memdup pointer-fix risk as CCM.
- **Study notes:** `IMPLEMENT_aead_cipher(...)` wires 128/192/256 variants.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria_gcm.h`
- **Purpose:** ARIA-GCM context and HW selector declaration.
- **Important symbols/config:** `PROV_ARIA_GCM_CTX` with `PROV_GCM_CTX base` + `ARIA_KEY`.
- **Dependencies/integration:** Used by GCM ARIA files.
- **Risks:** Low; contract file.
- **Study notes:** Follows common provider AEAD struct pattern.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria_gcm_hw.c`
- **Purpose:** Generic ARIA-GCM HW callback table.
- **Important symbols/config:** `aria_gcm_initkey` uses `GCM_HW_SET_KEY_CTR_FN`.
- **Dependencies/integration:** Generic GCM operations (`setiv/aad_update/cipher_update/final/one_shot`).
- **Risks:** Depends on macro-generated key/cipher wiring correctness.
- **Study notes:** No platform specializations here; strictly generic implementation.

### `sources/security/openssl/providers/implementations/ciphers/cipher_aria_hw.c`
- **Purpose:** ARIA non-AEAD HW init and per-mode HW table exposure.
- **Important symbols/config:** `cipher_hw_aria_initkey` selects encrypt/decrypt key schedule by mode+direction; sets block function.
- **Dependencies/integration:** `ossl_aria_set_encrypt_key/decrypt_key`, `ossl_cipher_hw_chunked_*`.
- **Risks:** Mode-dependent decrypt-key usage must stay aligned with EVP semantics.
- **Study notes:** Uses macro family `PROV_CIPHER_HW_aria_mode(...)` for all modes.

### `sources/security/openssl/providers/implementations/ciphers/cipher_blowfish.c`
- **Purpose:** Blowfish mode dispatch (ECB/CBC/OFB64/CFB64) with variable key length support.
- **Important symbols/config:** `BF_FLAGS=VARIABLE_LENGTH`; simple freectx/dupctx.
- **Dependencies/integration:** Generic var-keylen cipher macros + blowfish HW backend.
- **Risks:** Legacy cipher exposure; key-length policy inherited from generic var-keylen logic.
- **Study notes:** Dup is raw struct copy (acceptable for this ctx shape).

### `sources/security/openssl/providers/implementations/ciphers/cipher_blowfish.h`
- **Purpose:** Blowfish provider ctx and HW function declarations.
- **Important symbols/config:** `PROV_BLOWFISH_CTX` with `BF_KEY`.
- **Dependencies/integration:** Included by blowfish core/HW.
- **Risks:** Minimal.
- **Study notes:** Straightforward header pattern.

### `sources/security/openssl/providers/implementations/ciphers/cipher_blowfish_hw.c`
- **Purpose:** Blowfish key init + per-mode cipher HW table definitions.
- **Important symbols/config:** `BF_set_key`; mode tables generated via `IMPLEMENT_CIPHER_HW_*`.
- **Dependencies/integration:** Low-level Blowfish primitives.
- **Risks:** Legacy primitive usage only; no special validations.
- **Study notes:** All mode functions are macro-generated wrappers.

### `sources/security/openssl/providers/implementations/ciphers/cipher_camellia.c`
- **Purpose:** Camellia non-AEAD dispatch (many modes) plus CBC-CTS include.
- **Important symbols/config:** generic mode registrations and includes `cipher_camellia_cts.inc`.
- **Dependencies/integration:** Camellia HW backends and CTS helper implementation.
- **Risks:** Macro-heavy; CTS behavior split into included file.
- **Study notes:** `camellia_dupctx` uses `hw->copyctx`.

### `sources/security/openssl/providers/implementations/ciphers/cipher_camellia.h`
- **Purpose:** Camellia provider ctx + HW declarations.
- **Important symbols/config:** `PROV_CAMELLIA_CTX` with `CAMELLIA_KEY`; ofb/cfb alias macros.
- **Dependencies/integration:** Used by camellia C/HW/CTS files.
- **Risks:** Low.
- **Study notes:** Mirrors ARIA header structure.

### `sources/security/openssl/providers/implementations/ciphers/cipher_camellia_cts.inc`
- **Purpose:** Camellia CBC-CTS-specific dispatch and ctx-param handling (`cts_mode`).
- **Important symbols/config:** `CTS_FLAGS`, custom init wrappers, `OSSL_CIPHER_PARAM_CTS_MODE` get/set.
- **Dependencies/integration:** Uses shared CTS helper APIs (`cipher_cts.h`), generic cipher init/get/set ctx params.
- **Risks:** Mode-name parsing/validation; one-shot CTS behavior inherited from shared helper.
- **Study notes:** Exposes CS1/CS2/CS3 selection through UTF-8 param.

### `sources/security/openssl/providers/implementations/ciphers/cipher_camellia_hw.c`
- **Purpose:** Camellia HW init and per-mode HW table selection, with optional SPARC T4 override include.
- **Important symbols/config:** `cipher_hw_camellia_initkey` sets block/stream based on mode+enc; `PROV_CIPHER_HW_camellia_mode(...)`.
- **Dependencies/integration:** Low-level Camellia funcs, optional `cipher_camellia_hw_t4.inc`.
- **Risks:** Stream function selection correctness for CBC/CTR depending on direction.
- **Study notes:** Copyctx macro used; SPARC path can replace generic table selection.

### `sources/security/openssl/providers/implementations/ciphers/cipher_camellia_hw_t4.inc`
- **Purpose:** SPARC64 X optimized Camellia key setup/stream selection.
- **Important symbols/config:** `cmll_t4_set_key`, per-keysize CBC/CTR function selection for enc/dec.
- **Dependencies/integration:** Included from `cipher_camellia_hw.c` when `SPARC_CMLL_CAPABLE`.
- **Risks:** Keysize switch coverage and mode mapping; invalid sizes raise key-setup failure.
- **Study notes:** Overrides only when capability bit indicates availability.

### `sources/security/openssl/providers/implementations/ciphers/cipher_cast.h`
- **Purpose:** CAST5 provider context and HW declarations.
- **Important symbols/config:** `PROV_CAST_CTX` with `CAST_KEY`; mode HW APIs.
- **Dependencies/integration:** Used by CAST source/HW.
- **Risks:** Low.
- **Study notes:** Standard legacy-cipher header.

### `sources/security/openssl/providers/implementations/ciphers/cipher_cast5.c`
- **Purpose:** CAST5 dispatch definitions for ECB/CBC/OFB64/CFB64.
- **Important symbols/config:** `CAST5_FLAGS=VARIABLE_LENGTH`, freectx/dupctx, macro-generated dispatch.
- **Dependencies/integration:** Generic provider wrappers + CAST HW backend.
- **Risks:** Legacy cipher; variable-length key handling must remain aligned with EVP behavior.
- **Study notes:** Includes `<openssl/proverr.h>` though logic is mostly generic wrappers.

### `sources/security/openssl/providers/implementations/ciphers/cipher_cast5_hw.c`
- **Purpose:** CAST5 key init and per-mode HW table exposure.
- **Important symbols/config:** `CAST_set_key`; `PROV_CIPHER_HW_cast_mode` macro builds mode tables.
- **Dependencies/integration:** Low-level CAST primitives.
- **Risks:** Minimal; relies on macro-generated cipher mode wrappers.
- **Study notes:** Similar architecture to Blowfish/RC2 HW files.

### `sources/security/openssl/providers/implementations/ciphers/cipher_chacha20.c`
- **Purpose:** Provider ChaCha20 dispatch, ctx param get/set, init wrappers.
- **Important symbols/config:** fixed key/iv sizes (`32`/`16` bytes), custom IV flag, `CHACHA_U32TOU8` for updated-IV export.
- **Dependencies/integration:** Generic stream update/final/cipher, generated param decoders, HW layer with `initiv`.
- **Risks:** Correct counter export/import semantics, strict key/IV length checks.
- **Study notes:** `ossl_chacha20_einit/dinit` call generic init then explicit `hw->initiv` when IV provided.

### `sources/security/openssl/providers/implementations/ciphers/cipher_chacha20.h`
- **Purpose:** ChaCha20 context and HW extension definition.
- **Important symbols/config:** `PROV_CHACHA20_CTX` stores key words, counter words, block buffer, partial length; HW vtable adds `initiv`.
- **Dependencies/integration:** Shared by chacha20 and chacha20-poly1305 layers.
- **Risks:** Counter/partial buffer state must be preserved correctly across updates.
- **Study notes:** `base` first enables generic provider casting.

### `sources/security/openssl/providers/implementations/ciphers/cipher_chacha20.inc.in`
- **Purpose:** Generates ChaCha20 param decoder helpers.
- **Important symbols/config:** Get: keylen/ivlen/updated_iv; Set: keylen/ivlen.
- **Dependencies/integration:** Consumed by `cipher_chacha20.c`.
- **Risks:** Param type mismatch would surface as runtime failures.
- **Study notes:** No tag/AEAD params since pure stream cipher.

### `sources/security/openssl/providers/implementations/ciphers/cipher_chacha20_hw.c`
- **Purpose:** Core ChaCha20 software cipher engine for provider layer.
- **Important symbols/config:** `chacha20_initkey`, `chacha20_initiv`, block processing with counter-overflow handling, partial-block buffering.
- **Dependencies/integration:** `ChaCha20_ctr32`, endian helpers/macros from chacha headers.
- **Risks:** Counter wrap correctness (`counter[0]` + carry into `counter[1]`), partial buffer handling.
- **Study notes:** Uses batching with overflow-aware truncation for large `size_t` inputs.

### `sources/security/openssl/providers/implementations/ciphers/cipher_chacha20_poly1305.c`
- **Purpose:** Provider dispatch and param handling for ChaCha20-Poly1305 AEAD.
- **Important symbols/config:** keylen 32, ivlen 12, AEAD flags, tag handling (`ctx->tag_len`), TLS AAD/fixed-IV params.
- **Dependencies/integration:** Generic provider init, dedicated HW vtable (`aead_cipher/initiv/tls_init/tls_iv_set_fixed`), generated param decoders.
- **Risks:** Tag set/get misuse across enc/dec, IV state lifecycle (`UNINITIALISED/BUFFERED/FINISHED`), TLS mode parameter sequencing.
- **Study notes:** `update` forbids use after IV finished; `final` enforces decrypt-tag presence.

### `sources/security/openssl/providers/implementations/ciphers/cipher_chacha20_poly1305.h`
- **Purpose:** Defines AEAD context and HW interface for ChaCha20-Poly1305.
- **Important symbols/config:** embeds `PROV_CHACHA20_CTX`, `POLY1305`, nonce/tag/tls_aad/length accounting, iv state.
- **Dependencies/integration:** Used by AEAD dispatch and HW implementation.
- **Risks:** Complex state machine across AAD/text/final/TLS paths.
- **Study notes:** `PROV_CIPHER_HW_CHACHA20_POLY1305` is the contract boundary.

### `sources/security/openssl/providers/implementations/ciphers/cipher_chacha20_poly1305.inc.in`
- **Purpose:** Generates decoder helpers for ChaCha20-Poly1305 get/set ctx params.
- **Important symbols/config:** Get includes keylen/ivlen/taglen/tag/tls aad pad; Set includes keylen/ivlen/tag/tls aad/fixed iv.
- **Dependencies/integration:** Consumed in AEAD C dispatch.
- **Risks:** TLS params are security-sensitive; decoder/schema must match runtime expectations.
- **Study notes:** Param surface includes both generic AEAD and TLS-specific knobs.

### `sources/security/openssl/providers/implementations/ciphers/cipher_chacha20_poly1305_hw.c`
- **Purpose:** Low-level ChaCha20-Poly1305 AEAD algorithm and TLS fast path implementation.
- **Important symbols/config:** `tls_init` rewrites AAD length on decrypt; nonce derivation; MAC init via block 0; TLS and generic AEAD paths; tag verify/strip logic.
- **Dependencies/integration:** Uses `ChaCha20_ctr32`, `Poly1305_*`, embedded chacha context, provider HW interface.
- **Risks:** High complexity around TLS payload sizing/tag handling, endian length encoding, zeroization on auth failure.
- **Study notes:** `mac_inited`/`aad`/`len` fields drive incremental semantics; TLS path has optimized special-case logic.

### `sources/security/openssl/providers/implementations/ciphers/cipher_cts.c`
- **Purpose:** Shared CBC-CTS helper implementation (CS1/CS2/CS3) for AES/Camellia CTS modes.
- **Important symbols/config:** mode-id mapping helpers, core encrypt/decrypt variants, one-shot update enforcement via `ctx->updated`.
- **Dependencies/integration:** Used by included CTS mode files (`cipher_aes_cts.inc`, `cipher_camellia_cts.inc`) through `cipher_cts.h`.
- **Risks:** Tail-block reconstruction correctness, IV updates after swapped tail operations, strict minimum one-block input.
- **Study notes:** CS2 delegates to CS3 for partial tails; CS3 always swaps final pair behavior.

### `sources/security/openssl/providers/implementations/ciphers/cipher_cts.h`
- **Purpose:** CTS helper API and dispatch macro for CBC-CTS ciphers.
- **Important symbols/config:** `IMPLEMENT_cts_cipher(...)` macro wiring update/final to shared CTS helpers.
- **Dependencies/integration:** Consumed by algorithm-specific CTS include files.
- **Risks:** Macro expansion contract must match symbols provided by including algorithm file.
- **Study notes:** Exposes mode-name conversion helpers used by ctx params.

### `sources/security/openssl/providers/implementations/ciphers/cipher_des.c`
- **Purpose:** DES provider dispatch (ECB/CBC/OFB/CFB variants), init logic, random-key ctx param.
- **Important symbols/config:** `DES_FLAGS=RAND_KEY`; `des_generatekey` uses `RAND_priv_bytes_ex` + odd parity; init resets IV to original if NULL and previously set.
- **Dependencies/integration:** Generic provider framework + DES HW backends; ctx-param table includes `RANDOM_KEY`.
- **Risks:** Legacy cipher; parity-generation and IV reset compatibility behavior can surprise callers.
- **Study notes:** `des_init` sets `key_set` only when key provided; supports reinit semantics.

### `sources/security/openssl/providers/implementations/ciphers/cipher_des.h`
- **Purpose:** DES provider context and HW declarations.
- **Important symbols/config:** `PROV_DES_CTX` with one DES key schedule and optional CBC stream fn pointer.
- **Dependencies/integration:** Used by DES source/HW.
- **Risks:** Function-pointer union correctness for platform-optimized CBC.
- **Study notes:** `TDES_FLAGS` defined here for related files.

### `sources/security/openssl/providers/implementations/ciphers/cipher_des_hw.c`
- **Purpose:** DES HW functions for modes (ecb/cbc/ofb64/cfb64/cfb1/cfb8), including optional SPARC CBC path.
- **Important symbols/config:** Key init with `DES_set_key_unchecked`; mode-specific cipher loops with `MAXCHUNK`; custom bit-packing for CFB1.
- **Dependencies/integration:** Low-level DES primitives and provider context.
- **Risks:** Legacy primitive correctness/performance; CFB1 bit packing is subtle.
- **Study notes:** copyctx repairs `dst->ks` pointer after struct copy.

### `sources/security/openssl/providers/implementations/ciphers/cipher_desx.c`
- **Purpose:** Registers DESX-CBC provider cipher via shared TDES macro.
- **Important symbols/config:** `IMPLEMENT_tdes_cipher(desx, ... 64*3 key bits ...)`.
- **Dependencies/integration:** Uses `cipher_tdes_default.h` abstraction and DESX HW implementation.
- **Risks:** All behavior delegated to generic TDES framework + DESX HW.
- **Study notes:** Very thin dispatch-only file.

### `sources/security/openssl/providers/implementations/ciphers/cipher_desx_hw.c`
- **Purpose:** DESX-CBC HW implementation using `PROV_TDES_CTX` storage.
- **Important symbols/config:** Splits 24-byte key into DES key + two whitening blocks; uses `DES_xcbc_encrypt`.
- **Dependencies/integration:** Hooked via `ossl_prov_cipher_hw_tdes_desx_cbc`.
- **Risks:** Key-splitting assumptions, legacy DESX mode caveats.
- **Study notes:** Copyctx adjusts `dst->ks` pointer similarly to other HW files.

### `sources/security/openssl/providers/implementations/ciphers/cipher_idea.c`
- **Purpose:** IDEA mode dispatch definitions (ECB/CBC/OFB64/CFB64).
- **Important symbols/config:** simple freectx/dupctx, generic macro registrations.
- **Dependencies/integration:** IDEA HW backend + generic provider framework.
- **Risks:** Legacy cipher exposure.
- **Study notes:** Uses standard non-AEAD generic dispatch path.

### `sources/security/openssl/providers/implementations/ciphers/cipher_idea.h`
- **Purpose:** IDEA provider context and HW function declarations.
- **Important symbols/config:** `PROV_IDEA_CTX` wraps `IDEA_KEY_SCHEDULE`.
- **Dependencies/integration:** Included by idea core/hw files.
- **Risks:** Minimal.
- **Study notes:** Conventional provider header.

### `sources/security/openssl/providers/implementations/ciphers/cipher_idea_hw.c`
- **Purpose:** IDEA key init and per-mode HW tables.
- **Important symbols/config:** Decrypt key schedule derivation for decrypt-only modes; special macro for ECB because `IDEA_ecb_encrypt` lacks `enc` arg.
- **Dependencies/integration:** Low-level IDEA APIs.
- **Risks:** Correct decrypt-key derivation and temporary key cleanse.
- **Study notes:** `IDEA2_ecb_encrypt` compatibility macro is notable integration detail.

### `sources/security/openssl/providers/implementations/ciphers/cipher_null.c`
- **Purpose:** NULL cipher implementation for provider, including TLS NULL-cipher MAC extraction behavior.
- **Important symbols/config:** Context holds `enc`, `tlsmacsize`, `tlsmac`; decrypt path strips trailing MAC if configured.
- **Dependencies/integration:** Generic param helpers, generated decoder for TLS MAC params.
- **Risks:** Misconfigured `tlsmacsize` can truncate/validate unexpectedly; no cryptographic protection by design.
- **Study notes:** `dupctx` points to `null_newctx` (fresh empty ctx), not a state clone.

### `sources/security/openssl/providers/implementations/ciphers/cipher_null.inc.in`
- **Purpose:** Generates NULL cipher ctx param decoders.
- **Important symbols/config:** Get: keylen/ivlen/tls_mac pointer; Set: tls_mac_size.
- **Dependencies/integration:** Used in `cipher_null.c`.
- **Risks:** Pointer-param type (`octet_ptr`) needs correct consumer behavior.
- **Study notes:** Enables TLS record-layer interop data flow for NULL cipher suite behavior.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc2.c`
- **Purpose:** RC2 dispatch with variable key length and RC2-specific key-bits + ASN.1 AlgorithmIdentifier params.
- **Important symbols/config:** magic constants for effective key bits (40/64/128), `key_bits` state, set/get of `OSSL_CIPHER_PARAM_ALGORITHM_ID_PARAMS`.
- **Dependencies/integration:** Generic var-keylen helpers, ASN.1 encode/decode functions, RC2 HW backend.
- **Risks:** ASN.1 param parsing/serialization complexity; keylen/keybits coherence requires correct init ordering.
- **Study notes:** Setting algorithm-id params mutates IV and key_bits, and updates `base.keylen`.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc2.h`
- **Purpose:** RC2 provider context and HW declarations.
- **Important symbols/config:** `PROV_RC2_CTX` adds `key_bits` to base + key schedule; ofb/cfb128 aliases to 64-bit implementations.
- **Dependencies/integration:** Used by RC2 C/HW.
- **Risks:** Effective-key-bits vs raw key-length distinction.
- **Study notes:** `key_bits` directly influences `RC2_set_key`.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc2_hw.c`
- **Purpose:** RC2 key setup and per-mode HW table exposure.
- **Important symbols/config:** `RC2_set_key(..., key_bits)` uses ctx effective bits.
- **Dependencies/integration:** Low-level RC2 APIs + macro-generated mode wrappers.
- **Risks:** Depends on `rctx->key_bits` being correctly initialized by front-end.
- **Study notes:** Thin HW wrapper; policy lives in `cipher_rc2.c`.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc4.c`
- **Purpose:** RC4 provider dispatch for 40-bit and 128-bit variants.
- **Important symbols/config:** `RC4_FLAGS=VARIABLE_LENGTH`; init wrappers call generic init then var-keylen param set.
- **Dependencies/integration:** RC4 HW backend + generic stream update/final/cipher.
- **Risks:** Legacy/insecure cipher mode support; key-length handling via params.
- **Study notes:** No IV; mode id `0`.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc4.h`
- **Purpose:** RC4 provider context and HW selector declaration.
- **Important symbols/config:** `PROV_RC4_CTX` with `RC4_KEY`.
- **Dependencies/integration:** Used by RC4 source/HW.
- **Risks:** Minimal.
- **Study notes:** Stream-cipher-only structure.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc4_hmac_md5.c`
- **Purpose:** Provider dispatch/params for combined RC4-HMAC-MD5 AEAD-like TLS cipher.
- **Important symbols/config:** fixed key bits 128, AEAD+variable-length flags, params for TLS AAD pad, MAC key, TLS version.
- **Dependencies/integration:** Uses specialized HW interface (`tls_init`, `init_mackey`), generated param decoders.
- **Risks:** Legacy insecure suite; sensitive TLS-specific sequencing in params and data path.
- **Study notes:** Update/final/cipher use generic stream wrappers; most logic in HW file.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc4_hmac_md5.h`
- **Purpose:** RC4-HMAC-MD5 context and HW vtable definitions.
- **Important symbols/config:** ctx stores RC4 key + MD5 head/tail/md states, payload len and TLS AAD pad size.
- **Dependencies/integration:** Consumed by dispatch and HW implementation.
- **Risks:** Stateful MAC bookkeeping prone to misuse if lifecycle broken.
- **Study notes:** Exposes assembly-assisted helper `rc4_md5_enc` prototype.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc4_hmac_md5.inc.in`
- **Purpose:** Generates param decoders for RC4-HMAC-MD5 ctx get/set.
- **Important symbols/config:** Get: keylen/ivlen/tls aad pad; Set: keylen/ivlen/tls aad/mac key/tls version.
- **Dependencies/integration:** Used by RC4-HMAC-MD5 dispatch.
- **Risks:** TLS-specific params must be validated tightly (done in C layer).
- **Study notes:** Reflects old TLS record processing controls.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc4_hmac_md5_hw.c`
- **Purpose:** Core RC4-HMAC-MD5 algorithm implementation, including TLS mode and optional stitched asm path.
- **Important symbols/config:** `payload_length` sentinel, HMAC ipad/opad precompute, encrypt/decrypt paths combine RC4 and MD5; TLS AAD length rewrite logic.
- **Dependencies/integration:** RC4/MD5 low-level APIs, optional `rc4_md5_enc` accelerated path.
- **Risks:** Complex legacy TLS processing and constant-time concerns around auth failure handling; suite is cryptographically obsolete.
- **Study notes:** `init_mackey` builds inner/outer MD5 states once for record processing.

### `sources/security/openssl/providers/implementations/ciphers/cipher_rc4_hw.c`
- **Purpose:** Basic RC4 HW wrapper for provider.
- **Important symbols/config:** `RC4_set_key` in init; `RC4(...)` in cipher.
- **Dependencies/integration:** Used by RC4 dispatch.
- **Risks:** None beyond RC4 legacy insecurity.
- **Study notes:** Simplest HW file in this group.



