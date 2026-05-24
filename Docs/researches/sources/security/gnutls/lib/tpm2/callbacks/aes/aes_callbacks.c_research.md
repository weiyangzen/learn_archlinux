# Research: sources/security/gnutls/lib/tpm2/callbacks/aes/aes_callbacks.c

Source group: `group-026672-c3d039fb1913`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/lib/tpm2/callbacks/aes/aes_callbacks.c`

**Purpose**
- Implements TPM2 ESAPI AES callback functions using GnuTLS software cipher primitives.
- Bridges TPM callback API (`ESYS_CRYPTO_CALLBACKS`) to `gnutls_cipher_*` for AES-CFB encrypt/decrypt.

**Important symbols / configuration**
- `tpm2_aes_iv_size = 16`: fixed IV size for AES block size.
- `_gnutls_convert_tpm2_cipher_alg(...)`:
  - Accepts only `TPM2_ALG_CFB`.
  - Maps key sizes `128/192/256` to `GNUTLS_CIPHER_AES_*_CFB`.
  - Returns `GNUTLS_CIPHER_UNKNOWN` otherwise.
- `_gnutls_aes_encrypt(...)` / `_gnutls_aes_decrypt(...)`:
  - Initialize a GnuTLS cipher handle from raw key+IV datums.
  - Perform in-place transform with `gnutls_cipher_encrypt2/decrypt2`.
  - Return `TSS2_RC_SUCCESS`, `TSS2_ESYS_RC_NOT_IMPLEMENTED`, or `TSS2_ESYS_RC_GENERAL_FAILURE`.
- `_gnutls_set_tss2_aes_callbacks(...)`: installs function pointers into callback struct.

**Dependencies**
- Internal: `config.h`, `aes_callbacks.h`, `gnutls_int.h`.
- External:
  - GnuTLS cipher API (`gnutls_cipher_init`, `...encrypt2`, `...decrypt2`, `...deinit`).
  - TPM2 ESAPI types/constants (`TPM2_ALG_ID`, `TPMI_AES_KEY_BITS`, `TSS2_RC`, `ESYS_CRYPTO_CALLBACKS`) via `<tss2/tss2_esys.h>`.

**Integration role**
- Part of TPM2 callback registration path in GnuTLS TPM2 support.
- Provides AES implementation expected by TSS2 when crypto callbacks are supplied by GnuTLS runtime.

**Risks / edge cases**
- `tpm_sym_alg` and `userdata` are unused; algorithm selection relies only on `tpm_mode` + key bits.
- Mode support is narrow (CFB only); other TPM modes fail with NOT_IMPLEMENTED.
- Encrypt key length uses `(key_bits + 7) / 8`, decrypt uses `key_bits / 8`; harmless for valid TPM key sizes (multiples of 8) but asymmetry is worth noting.
- IV length is fixed at 16 with no explicit buffer validation in this layer; correctness depends on caller contract.

**Study notes**
- Verify expected TPM2 callback contract for in-place buffer handling and IV mutation semantics.
- Check where `_gnutls_set_tss2_aes_callbacks` is called to see full callback table population and lifecycle.
- Compare with other callback modules (hash/HMAC/RSA/ECC) for consistent error mapping policy.

---

### FILE: `sources/security/gnutls/lib/tpm2/callbacks/aes/aes_callbacks.h`

**Purpose**
- Declares the AES callback registration entry point for TPM2 integration.

**Important symbols / configuration**
- Forward declaration: `typedef struct ESYS_CRYPTO_CALLBACKS ESYS_CRYPTO_CALLBACKS;`
- API: `_gnutls_set_tss2_aes_callbacks(ESYS_CRYPTO_CALLBACKS *callbacks);`
- Include guard: `GNUTLS_LIB_TPM2_AES_CALLBACKS_H`.

**Dependencies**
- Intentionally minimal in header: avoids direct inclusion of TSS2 headers by using forward declaration.

**Integration role**
- Public (internal-to-library) interface used by TPM2 callback setup code to inject AES handlers.

**Risks / edge cases**
- Relies on consumer including compatible TSS2 definition before use in implementation units.
- No null-check contract documented for `callbacks` here; safety depends on caller discipline.

**Study notes**
- Locate central TPM2 callback initialization file to confirm call order and whether null checks are done before registration.

