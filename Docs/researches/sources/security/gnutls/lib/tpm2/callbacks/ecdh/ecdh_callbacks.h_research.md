# Research: sources/security/gnutls/lib/tpm2/callbacks/ecdh/ecdh_callbacks.h

Source group: `group-026673-38a0bca73986`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/lib/tpm2/callbacks/ecdh/ecdh_callbacks.c`

**Purpose**
- Implements TPM2 ESAPI crypto callback wiring for ECDH (`get_ecdh_point`) using GnuTLS primitives.
- Bridges TPM curve IDs to GnuTLS curve enums and computes:
  - shared secret `Z`
  - generated ephemeral public point `Q` (x/y)
  - optional serialized output buffer (`qx || qy`).

**Important symbols / behavior**
- `_gnutls_convert_tpm2_ecc_curve(TPM2_ECC_CURVE)`: maps TPM2 NIST curves to GnuTLS curves; unsupported curves return `GNUTLS_ECC_CURVE_INVALID`.
- `_gnutls_get_ecdh_point(...)`:
  - imports peer point from `tpm_key->publicArea.unique.ecc.{x,y}`
  - generates local EC private key on same curve
  - derives ECDH secret via `gnutls_privkey_derive_secret`
  - exports local public point via `gnutls_privkey_export_ecc_raw`
  - sets TPM-style outputs (`Z`, `Q`) and optional packed buffer.
- `_gnutls_set_tss2_ecdh_callbacks(...)`: assigns callback pointer in `ESYS_CRYPTO_CALLBACKS`.

**Dependencies**
- GnuTLS abstract key APIs: `gnutls_privkey_*`, `gnutls_pubkey_*`, ECC raw import/export.
- TPM2 ESAPI types/status codes from `tss2_esys.h`.
- Local helper `_gnutls_free_key_datum` from `datum.h`.
- `config.h`, `<string.h>`.

**Integration role**
- Part of GnuTLS TPM2 callback layer: provides ESYS crypto backend functionality when TPM stack requests host-side ECDH point/secret generation.

**Risks / gaps**
- No return-value check for `gnutls_privkey_export_ecc_raw`; failures could propagate invalid copies.
- No explicit bounds check before copying into `Q->x.buffer` / `Q->y.buffer` (assumes sizes always fit TPM structures).
- `userdata` is unused.
- Limited curve support (BN/SM2 rejected as not implemented).
- Minimal structural validation of `tpm_key` contents before raw import.

**Study notes**
- Verify expected ESYS callback contract for `Q` directionality and optional `out_buffer` encoding format.
- Trace how caller consumes `out_buffer` (length framing vs fixed-by-curve assumptions).
- Check whether upstream enforces key type/curve sanity before reaching this callback.

---

### FILE: `sources/security/gnutls/lib/tpm2/callbacks/ecdh/ecdh_callbacks.h`

**Purpose**
- Declares public entry point to register ECDH callback(s) into TPM2 ESYS callback table.

**Important symbols**
- Forward declaration: `typedef struct ESYS_CRYPTO_CALLBACKS ESYS_CRYPTO_CALLBACKS;`
- API: `_gnutls_set_tss2_ecdh_callbacks(ESYS_CRYPTO_CALLBACKS *callbacks);`

**Dependencies**
- Intentionally minimal: avoids including full ESYS headers in the interface.

**Integration role**
- Header-level hook used by TPM2 callback initialization code to attach ECDH implementation from `ecdh_callbacks.c`.

**Risks / notes**
- Single-function header, low complexity.
- Relies on external code to provide a valid, initialized `ESYS_CRYPTO_CALLBACKS` object.

