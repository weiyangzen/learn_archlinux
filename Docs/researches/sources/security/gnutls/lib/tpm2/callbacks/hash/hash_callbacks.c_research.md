# Research: sources/security/gnutls/lib/tpm2/callbacks/hash/hash_callbacks.c

Source group: `group-026674-ff7ee67806cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/tpm2/callbacks/hash/hash_callbacks.c`

- **Purpose:** Implements TSS2 ESYS hash callback functions using GnuTLS hash primitives, so TPM2 ESYS can delegate digest operations to GnuTLS.
- **Important symbols/configuration:**
  - `gnutls_esys_hash_blob`: per-hash context (`gnutls_hash_hd_t` + selected `gnutls_digest_algorithm_t`).
  - `_gnutls_convert_tpm2_digest_alg(TPM2_ALG_ID)`: maps TPM2 hash IDs to GnuTLS digest enums.
  - `_gnutls_hash_start/update/finish/abort`: callback implementations matching ESYS callback signatures.
  - `_gnutls_set_tss2_hash_callbacks(ESYS_CRYPTO_CALLBACKS *)`: installs function pointers into callback table.
- **Dependencies:**
  - GnuTLS crypto API: `gnutls_hash_init/hash/hash_output/hash_deinit/hash_get_len`, `gnutls_malloc/free`.
  - TSS2 ESYS types/status: `ESYS_CRYPTO_CONTEXT_BLOB`, `ESYS_CRYPTO_CALLBACKS`, `TSS2_RC` and `TSS2_ESYS_RC_*`.
  - Algorithm constants: `TPM2_ALG_SHA1/SHA256/SHA384/SHA512`.
- **Integration role:** Acts as the hash bridge layer in the TPM2 callback stack; once registered, ESYS uses these hooks for digest lifecycle management.
- **Risks/edge cases:**
  - Only SHA-1/256/384/512 are supported; other TPM2 hash algs return `TSS2_ESYS_RC_NOT_IMPLEMENTED`.
  - `hash_finish` returns `TSS2_ESYS_RC_INSUFFICIENT_BUFFER` without freeing context (likely intentional for retry), so caller must eventually finish or abort to avoid leaked context.
  - `userdata` is unused in all callbacks; no custom per-call policy/state currently consumed.
  - `hash_update` assumes valid `ctx`; no explicit null-guard here.
- **Study notes:**
  - Error mapping is coarse (`GENERAL_FAILURE` for GnuTLS failures); if debugging interop, inspect both ESYS and GnuTLS error paths.
  - Lifecycle correctness depends on ESYS caller behavior (`start` -> `update*` -> `finish` or `abort`).

## `sources/security/gnutls/lib/tpm2/callbacks/hash/hash_callbacks.h`

- **Purpose:** Public internal header for registering TPM2 hash callbacks.
- **Important symbols/configuration:**
  - Forward declaration: `typedef struct ESYS_CRYPTO_CALLBACKS ESYS_CRYPTO_CALLBACKS;`
  - API: `_gnutls_set_tss2_hash_callbacks(ESYS_CRYPTO_CALLBACKS *callbacks);`
  - Include guard: `GNUTLS_LIB_TPM2_CALLBACKS_HASH_H`.
- **Dependencies:** Minimal; avoids direct ESYS header inclusion by forward declaration.
- **Integration role:** Declares the single entry point used by other TPM2 callback setup code to populate hash callbacks.
- **Risks/edge cases:**
  - Relies on caller including/knowing full ESYS struct definition elsewhere.
  - No compile-time contract here for callback table initialization order/completeness.
- **Study notes:**
  - This header is intentionally narrow; most behavior is encapsulated in the `.c` implementation.

