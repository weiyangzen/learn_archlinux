# Research: sources/security/gnutls/lib/tpm2/callbacks/rsa/rsa_callbacks.h

Source group: `group-026677-764841d30072`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/tpm2/callbacks/rsa/rsa_callbacks.c`

**Purpose**
- Implements a TPM2 ESAPI RSA public-key encryption callback using GnuTLS public key APIs.
- Bridges TPM key material (`TPM2B_PUBLIC`) into `gnutls_pubkey_t` and performs encryption.

**Important symbols / behavior**
- `static TSS2_RC _gnutls_rsa_pk_encrypt(...)`:
  - Extracts RSA modulus from `pub_tpm_key->publicArea.unique.rsa`.
  - Builds exponent datum from `rsaDetail.exponent`, or defaults to `0x010001` when exponent is `0`.
  - Imports raw RSA key via `gnutls_pubkey_import_rsa_raw`.
  - Encrypts with `gnutls_pubkey_encrypt_data(pubkey, 0, ...)`.
  - Returns `TSS2_RC_SUCCESS`, `TSS2_ESYS_RC_GENERAL_FAILURE`, or `TSS2_ESYS_RC_INSUFFICIENT_BUFFER`.
- `_gnutls_set_tss2_rsa_callbacks(ESYS_CRYPTO_CALLBACKS *callbacks)`:
  - Registers this callback into `callbacks->rsa_pk_encrypt`.

**Dependencies**
- GnuTLS: `gnutls_pubkey_*`, `gnutls_datum_t`, `gnutls_malloc`.
- TPM2 ESAPI types/codes: `TPM2B_PUBLIC`, `TSS2_RC`, `TSS2_ESYS_RC_*`, `ESYS_CRYPTO_CALLBACKS`.
- Local memory utility: `zeroize_key` from `mem.h`.
- C stdlib: `memcpy`, integer types.

**Integration role**
- Part of GnuTLS TPM2 callback wiring; provides the RSA encryption primitive expected by TSS2 ESYS crypto callback table.
- Likely used where ESAPI asks the host crypto backend to perform RSA public-key encryption for TPM workflows.

**Risks / issues**
- `label` and `userdata` are unused; if caller expects label-aware OAEP behavior, this may be incomplete.
- Potential memory leaks:
  - Dynamically allocated `exponent.data` is never freed on success or failure paths.
  - `output.data` is zeroized but not explicitly freed after encryption.
- On `output.size > max_out_size`, required size is not reported via `out_size` before returning.
- Uses `gnutls_pubkey_encrypt_data(..., flags=0)`; padding/scheme defaults may not always match TPM-side expectations.

**Study notes**
- Verify ownership semantics for `gnutls_pubkey_import_rsa_raw` inputs and `gnutls_pubkey_encrypt_data` output to confirm leak severity.
- Check expected use of `label` in the ESYS callback contract and whether OAEP label support is required.
- Review sibling TPM2 callback files for consistent error mapping and buffer-size reporting conventions.

---

### `sources/security/gnutls/lib/tpm2/callbacks/rsa/rsa_callbacks.h`

**Purpose**
- Declares RSA callback registration entry point for TPM2 ESYS integration.

**Important symbols / configuration**
- Forward declaration: `typedef struct ESYS_CRYPTO_CALLBACKS ESYS_CRYPTO_CALLBACKS;`
- API:
  - `void _gnutls_set_tss2_rsa_callbacks(ESYS_CRYPTO_CALLBACKS *callbacks);`
- Include guard: `GNUTLS_LIB_TPM2_CALLBACKS_RSA_H`.

**Dependencies**
- Avoids direct ESYS header include by forward-declaring callback struct type.

**Integration role**
- Public (internal-to-library) interface used by TPM2 callback setup code to attach RSA callback implementation.

**Risks / notes**
- Minimal surface; correctness depends on matching ESYS struct definition at call site.
- No versioning/feature guards here; compatibility management must happen in higher-level TPM2 integration code.

**Study notes**
- Locate central TPM2 callback aggregator to see when/if this setter is composed with other algorithm callbacks.

