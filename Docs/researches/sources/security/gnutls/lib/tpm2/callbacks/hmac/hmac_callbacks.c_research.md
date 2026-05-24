# Research: sources/security/gnutls/lib/tpm2/callbacks/hmac/hmac_callbacks.c

Source group: `group-026675-b2f5ea7bcbad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/lib/tpm2/callbacks/hmac/hmac_callbacks.c`

**Purpose**
- Implements TPM2 ESYS HMAC callback handlers using GnuTLS HMAC primitives.
- Bridges TPM algorithm IDs (`TPM2_ALG_*`) to GnuTLS MAC algorithms and lifecycle (`start/update/finish/abort`).

**Important symbols / configuration**
- `gnutls_esys_hmac_blob`: per-operation context storing:
  - `gnutls_hmac_hd_t hmac_hd`
  - `gnutls_mac_algorithm_t alg`
- `_gnutls_convert_tpm2_mac_alg(TPM2_ALG_ID)`: maps TPM hash IDs to `GNUTLS_MAC_*`.
- Callback implementations:
  - `_gnutls_hmac_start(...)`
  - `_gnutls_hmac_update(...)`
  - `_gnutls_hmac_finish(...)`
  - `_gnutls_hmac_abort(...)`
- Registration entrypoint:
  - `_gnutls_set_tss2_hmac_callbacks(ESYS_CRYPTO_CALLBACKS *callbacks)`

**Dependencies**
- GnuTLS crypto API: `gnutls_hmac_init`, `gnutls_hmac`, `gnutls_hmac_output`, `gnutls_hmac_get_len`, `gnutls_hmac_deinit`, `gnutls_malloc`, `gnutls_free`.
- TPM2 ESYS types/codes: `ESYS_CRYPTO_CONTEXT_BLOB`, `ESYS_CRYPTO_CALLBACKS`, `TPM2_ALG_ID`, `TSS2_RC` and `TSS2_ESYS_RC_*`.
- Includes `config.h`, local header, `gnutls/crypto.h`, and `<tss2/tss2_esys.h>`.

**Integration role**
- Supplies ESYS with concrete HMAC behavior so TPM-side code can invoke HMAC via callback table instead of direct TPM engine implementation.
- Normal flow:
  1. `hmac_start` allocates context + initializes GnuTLS HMAC state.
  2. `hmac_update` streams data.
  3. `hmac_finish` writes digest and frees context.
  4. `hmac_abort` cleanup path for early termination/errors.

**Risks / edge cases**
- `userdata` parameter is unused in all callbacks; future custom per-callback state is currently ignored.
- If `hmac_finish` gets too-small output buffer, it returns `TSS2_ESYS_RC_INSUFFICIENT_BUFFER` **without** freeing context; caller must retry or abort, or leak is possible.
- Unsupported TPM hash algorithms return `TSS2_ESYS_RC_NOT_IMPLEMENTED`.
- Generic failure mapping (`TSS2_ESYS_RC_GENERAL_FAILURE`) loses detailed GnuTLS error diagnostics.

**Study notes**
- Check how ESYS expects ownership/lifetime on finish error paths (retry vs required abort).
- Verify supported TPM hash algorithm set matches broader TPM2 usage in this tree (currently SHA1/256/384/512 only).
- If debugging interoperability, inspect return-code translation strategy and whether richer error propagation is needed.

---

### FILE: `sources/security/gnutls/lib/tpm2/callbacks/hmac/hmac_callbacks.h`

**Purpose**
- Declares public internal hook to install HMAC callbacks into an `ESYS_CRYPTO_CALLBACKS` table.

**Important symbols / configuration**
- Forward declaration: `typedef struct ESYS_CRYPTO_CALLBACKS ESYS_CRYPTO_CALLBACKS;`
- API:
  - `_gnutls_set_tss2_hmac_callbacks(ESYS_CRYPTO_CALLBACKS *callbacks);`
- Include guard: `GNUTLS_LIB_TPM2_CALLBACKS_HMAC_H`.

**Dependencies**
- Minimal header surface via forward declaration; avoids direct include of TPM ESYS headers here.
- Concrete type details are expected in including C units.

**Integration role**
- Entrypoint for TPM2 callback setup code to bind the C implementation in `hmac_callbacks.c` into a shared callback struct.

**Risks / edge cases**
- No null-check contract documented for `callbacks`; caller must pass valid struct pointer.
- Leading underscore in exported symbol indicates internal-use intent; external consumers should avoid relying on ABI stability.

**Study notes**
- Find where `_gnutls_set_tss2_hmac_callbacks` is called to understand full callback table assembly and initialization order.

