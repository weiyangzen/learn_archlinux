# Research: sources/security/gnutls/lib/tpm2/tpm2_esys.c

Source group: `group-026670-120e088e8a0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/security/gnutls/lib/tpm2/tpm2.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/tpm2/tpm2.c)
- **Purpose:** Front-end loader that parses a `TSS2 PRIVATE KEY` PEM/ASN.1 blob, validates TPM key metadata, and wires TPM-backed signing callbacks into `gnutls_privkey_t`.
- **Important symbols/configuration:**
  - `OID_loadable_key = "2.23.133.10.1.3"`: required ASN.1 key type OID.
  - `rsa_key_info()` / `ec_key_info()`: advertise key algorithm, size, and supported sign algorithms to GnuTLS.
  - `decode_data()`: extracts DER payload bytes for `pubkey`/`privkey`.
  - `_gnutls_load_tpm2_key()`: main import path; default parent is `0x40000001` (`RH_OWNER`) if ASN.1 `parent` missing.
  - `_gnutls_tpm2_deinit()`: forwards to ESYS backend teardown.
- **Dependencies:** libtasn1 (`asn1_*`), GnuTLS internal key APIs, TPM2 backend functions declared in `tpm2.h` (`install_tpm2_key`, sign callbacks, public conversion).
- **Integration role:** Bridges serialized TPM2 key material to runtime private-key operations by calling `gnutls_privkey_import_ext4(...)` and setting `pkey->key.ext.pk_params_func = tpm2_convert_public`.
- **Risks:**
  - ASN.1 integer parsing for `parent` is manual and strict; malformed encodings fail hard.
  - Algorithm support is intentionally narrow (RSA/EC signing variants only).
  - `decode_data()` returns pointers into ASN.1-managed buffers; safe here only because backend unmarshalling occurs before ASN.1 teardown.
- **Study notes:** This file is orchestration/validation glue; cryptographic TPM interaction is delegated to `tpm2_esys.c`.

### [sources/security/gnutls/lib/tpm2/tpm2.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/tpm2/tpm2.h)
- **Purpose:** Internal TPM2 interface contract for GnuTLS TPM key loading/signing support.
- **Important symbols/configuration:**
  - Public-to-module entry points: `_gnutls_load_tpm2_key()`, `_gnutls_tpm2_deinit()`.
  - Backend lifecycle/auth/signing APIs: `tpm2_info_init`, `install_tpm2_key`, `tpm2_*_sign_hash_fn`, `release_tpm2_ctx`.
  - Key metadata/public export helpers: `tpm2_key_curve`, `tpm2_rsa_key_bits`, `tpm2_convert_public`.
- **Dependencies:** GnuTLS core types (`gnutls_privkey_t`, `gnutls_datum_t`, `gnutls_pk_params_st`) and PIN abstraction via `pin.h`.
- **Integration role:** Decouples parser/front-end (`tpm2.c`) from ESYS/TSS implementation (`tpm2_esys.c`) with a stable internal API.
- **Risks:** Header comments (“only used in tpm2.c”) are descriptive, not enforced; interface drift is possible if backend changes without synchronized callers.
- **Study notes:** Minimal but critical seam for alternate TPM backends or refactors.

### [sources/security/gnutls/lib/tpm2/tpm2_esys.c](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/tpm2/tpm2_esys.c)
- **Purpose:** TPM2-TSS ESYS backend: dynamic library loading, TCTI initialization, TPM key loading/authentication, RSA/ECDSA signing, and TPM public key conversion.
- **Important symbols/configuration:**
  - `struct tpm2_info_st`: stores TPM key blobs, auth state, parent handle, PIN context.
  - Dynamic loader setup: `tpm2_esys_ensure()` with SONAME macros (`TSS2_ESYS/MU/TCTILDR_LIBRARY_SONAME`), mutex-protected one-time init.
  - TCTI config env precedence: `GNUTLS_TPM2_TCTI`, `TPM2TOOLS_TCTI`, `TCTI`, `TEST_TCTI`.
  - Primary templates: `primary_template_ecc` preferred over `primary_template_rsa` via `get_primary_template()`.
  - Key ops: `init_tpm2_key()`, `auth_tpm2_key()`, `tpm2_rsa_sign_hash_fn()`, `tpm2_ec_sign_hash_fn()`.
  - Import/typing: `install_tpm2_key()` unmarshals `TPM2B_PRIVATE/PUBLIC` and returns `GNUTLS_PK_RSA` or `GNUTLS_PK_ECDSA`.
  - Public conversion: `tpm2_convert_public()` -> RSA modulus/exponent or EC point + curve mapping.
- **Dependencies:** TPM2-TSS ESAPI/MU/TCTI loader wrappers, GnuTLS internal MPI/signing helpers, PIN retrieval (`_gnutls_retrieve_pin`), optional ESYS crypto callbacks.
- **Integration role:** Core execution engine called by `tpm2.c`; performs real TPM interactions while exposing GnuTLS-compatible callback behavior.
- **Risks:**
  - `init_tcti()` declares `const char *tcti;` without explicit initialization before post-loop check; if no env var is set, this is undefined behavior.
  - `install_tpm_passphrase()` logs truncation but sets `auth->size` from full `strlen(pass)` even when copied data may be truncated by `snprintf`, risking auth-size/content mismatch.
  - RSA signing uses `Esys_RSA_Decrypt` with pre-padded digest (expected TPM pattern) and depends on correct padding path; regressions here can be subtle.
  - Auth retry loops depend on TPM RC classification macros; vendor-specific RC behavior could affect UX/retries.
- **Study notes:** Most security-sensitive logic lives here (auth handling, TPM command flow, dynamic loading). Good candidate for focused tests around env/TCTI init, long PIN handling, and retry/error paths.

