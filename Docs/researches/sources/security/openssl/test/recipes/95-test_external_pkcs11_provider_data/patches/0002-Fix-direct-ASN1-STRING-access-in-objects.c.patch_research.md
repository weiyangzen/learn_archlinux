# Research: sources/security/openssl/test/recipes/95-test_external_pkcs11_provider_data/patches/0002-Fix-direct-ASN1-STRING-access-in-objects.c.patch

Source group: `group-027215-0e71baa42e2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/test/recipes/95-test_external_pkcs11_provider_data/patches/0001-Fix-direct-ASN1_STRING-access-in-encoder.c.patch`

**Purpose**
- Updates `src/encoder.c` to stop direct field assignment into `ASN1_STRING` internals when encoding EC parameters.
- Aligns with OpenSSL opaque-structure/API-safe usage (`ASN1_STRING_set0` instead of writing `pstr->data`/`pstr->length`).

**Important symbols / configuration**
- Function touched: `p11prov_ec_set_keypoint_data(const OSSL_PARAM *params, void *key)`.
- Replaced pattern:
  - Old: `pstr->length = i2d_ECPKParameters(group, &pstr->data);`
  - New: `len = i2d_ECPKParameters(group, &buf);` then `ASN1_STRING_set0(pstr, buf, len)`.
- Added locals: `int len`, `unsigned char *buf`.

**Dependencies**
- OpenSSL EC/ASN.1 APIs:
  - `EC_GROUP_new_from_params`, `i2d_ECPKParameters`, `EC_GROUP_free`
  - `ASN1_STRING_set0`
  - `OPENSSL_free`
- Error path continues returning provider-specific `RET_OSSL_ERR`.

**Integration role**
- This patch is part of external PKCS#11 provider test data; it represents compatibility fixes expected when building against newer OpenSSL where direct struct access is unsafe/unsupported.
- Keeps curve parameter encoding behavior but routes ownership via official ASN.1 API.

**Risks**
- Ownership transfer subtlety: after `ASN1_STRING_set0`, `buf` must not be freed by caller (handled correctly here).
- If `ASN1_STRING_set0` fails (not checked explicitly), potential leak/invalid state risk; patch assumes success after positive `len`.
- Behavior change is low-level memory handling, so regressions likely around error paths, not crypto semantics.

**Study notes**
- This is a textbook migration from internal-field mutation to opaque API usage.
- Good indicator that downstream provider code is being modernized for OpenSSL 3.x+ ABI expectations.

---

### FILE: `sources/security/openssl/test/recipes/95-test_external_pkcs11_provider_data/patches/0002-Fix-direct-ASN1-STRING-access-in-objects.c.patch`

**Purpose**
- Large cleanup in `src/objects.c` to eliminate direct `ASN1_STRING` data/length manipulation and stack-constructed ASN.1 objects.
- Refactors multiple paths to use allocation + setter APIs and centralized cleanup labels.

**Important symbols / configuration**
- `decode_ec_point(...)`:
  - Old ownership transfer from `octet->data` directly into `ec_point`.
  - New: `OPENSSL_memdup(ASN1_STRING_get0_data(octet), ASN1_STRING_length(octet))`.
- `fix_ec_key_import(P11PROV_OBJ *key, int allocattrs)`:
  - `ASN1_OCTET_STRING oct` (stack) -> `ASN1_OCTET_STRING *oct` (heap via `..._new`).
  - Uses `ASN1_STRING_set` + `i2d_ASN1_OCTET_STRING`.
  - Introduces `goto done` cleanup discipline and `ret` state variable.
- `p11prov_obj_set_ec_encoded_public_key(...)`:
  - Initializes `rv = CKR_GENERAL_ERROR`.
  - Converts early returns to `goto done`.
  - Encodes EC point via allocated ASN.1 string object and DER buffer.
  - Ensures `der` nulled after ownership transfer to attribute.
- Minor cleanup: removes unused `first_pass` in `p11prov_derive_key`.

**Dependencies**
- OpenSSL ASN.1/memory APIs:
  - `ASN1_STRING_get0_data`, `ASN1_STRING_length`, `ASN1_STRING_set`
  - `ASN1_OCTET_STRING_new/free`, `i2d_ASN1_OCTET_STRING`
  - `OPENSSL_memdup`, `OPENSSL_free`
- PKCS#11/provider framework symbols:
  - `CK_RV`, `CKR_*`, `CK_ATTRIBUTE`, `P11PROV_raise`, `p11prov_obj_get_attr`, `p11prov_copy_attr`.

**Integration role**
- Hardens PKCS#11 provider object/key handling around EC public point import/export and DER encoding.
- Supports compatibility with OpenSSL’s opaque ASN.1 internals while improving deterministic cleanup across failure paths.

**Risks**
- Error code consistency changed in several branches (`rv`/`ret` initialized to general error then specialized); callers relying on exact prior codes may observe differences.
- `ASN1_STRING_set` takes `int` length semantics; very large `pubkey_len`/`ulValueLen` conversions remain a potential boundary concern (not newly introduced, but still relevant).
- In `decode_ec_point`, semantics changed from move to copy; safer ownership-wise but adds allocation failure path (`CKR_HOST_MEMORY`).

**Study notes**
- Patch combines API-modernization with memory-lifetime correctness improvements.
- The recurring pattern is: allocate ASN.1 object, set content through API, DER-encode, transfer ownership, cleanup in one `done` block.
- This is likely prerequisite maintenance for builds against stricter/newer OpenSSL headers where direct field access is no longer valid.

