# Research: sources/security/gnutls/lib/tpm2/callbacks/esys_crypto_callbacks.c

Source group: `group-026671-c9fcb6f38b71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/lib/tpm2/callbacks/esys_crypto_callbacks.c`

**Purpose**
- Central TPM2 ESAPI crypto-callback wiring point for GnuTLS.
- Builds an `ESYS_CRYPTO_CALLBACKS` table and registers it on an `ESYS_CONTEXT`.

**Important symbols / configuration**
- `_gnutls_setup_tss2_callbacks(ESYS_CONTEXT *ctx)`: only function in file; returns `0` on success, `GNUTLS_E_TPM_ERROR` on failure.
- `struct ESYS_CRYPTO_CALLBACKS callbacks = { NULL };`: zero/NULL initialization before per-algorithm setup.
- `_gnutls_set_tss2_*_callbacks(...)` calls populate callback slots for:
  - RSA, hash, HMAC, random, ECDH, AES.
- `GNUTLS_TSS2_ESYS_FUNC(Esys_SetCryptoCallbacks)`: wrapper macro used to call ESYS API symbol.
- Error path:
  - Logs with `_gnutls_debug_log("tpm2: Esys_SetCryptoCallbacks failed: 0x%x\n", rc)`.
  - Returns `gnutls_assert_val(GNUTLS_E_TPM_ERROR)`.

**Dependencies**
- Internal callback providers:
  - `tpm2/callbacks/rsa/rsa_callbacks.h`
  - `tpm2/callbacks/hash/hash_callbacks.h`
  - `tpm2/callbacks/hmac/hmac_callbacks.h`
  - `tpm2/callbacks/random/random_callbacks.h`
  - `tpm2/callbacks/ecdh/ecdh_callbacks.h`
  - `tpm2/callbacks/aes/aes_callbacks.h`
- ESYS/TSS2 interfaces:
  - `dlwrap/tss2_esys.h`, `tss2_esys.h`
- GnuTLS error/log infra:
  - `errors.h` and assert/debug helpers.

**Integration role**
- Acts as the aggregation layer between algorithm-specific callback implementations and the TPM2 ESAPI runtime context.
- Likely called during TPM2 subsystem initialization so later TPM ESYS operations use GnuTLS-provided crypto primitives.

**Risks / caveats**
- If any `_gnutls_set_tss2_*` leaves required fields unset, registration may fail or produce runtime callback gaps.
- Single generic error return (`GNUTLS_E_TPM_ERROR`) reduces granularity for diagnosing which callback family is wrong.
- Behavior depends on `GNUTLS_TSS2_ESYS_FUNC` indirection correctness (dynamic/static symbol resolution path).

**Study notes**
- Follow each `_gnutls_set_tss2_*_callbacks` implementation to map exact function pointers filled in `ESYS_CRYPTO_CALLBACKS`.
- Trace callers of `_gnutls_setup_tss2_callbacks` to understand initialization timing and fallback behavior.

---

## FILE: `sources/security/gnutls/lib/tpm2/callbacks/esys_crypto_callbacks.h`

**Purpose**
- Minimal public-internal header exposing TPM2 ESYS callback setup entrypoint for this module.

**Important symbols / configuration**
- Forward declaration: `typedef struct ESYS_CONTEXT ESYS_CONTEXT;` (avoids full ESYS type dependency in includers).
- Conditional declaration:
  - `#ifdef HAVE_ESYS_SETCRYPTOCALLBACKS`
  - `int _gnutls_setup_tss2_callbacks(ESYS_CONTEXT *ctx);`
- Include guard: `GNUTLS_LIB_TPM2_ESYS_CALLBACKS_H`.

**Dependencies**
- Build-time feature macro `HAVE_ESYS_SETCRYPTOCALLBACKS` controls API availability.
- Relies on external definition of `ESYS_CONTEXT` from TSS2 headers in translation units that use it concretely.

**Integration role**
- Provides compile-time gating so code only references setup function when ESYS supports `Esys_SetCryptoCallbacks`.

**Risks / caveats**
- Call sites must mirror the same feature guard or they risk missing prototype / build inconsistency across configurations.
- Forward-declared opaque `ESYS_CONTEXT` limits misuse but requires correct include ordering in implementation files.

**Study notes**
- Check autotools/meson feature detection that defines `HAVE_ESYS_SETCRYPTOCALLBACKS`.
- Verify all call sites are protected by the same macro to keep feature-disabled builds clean.

