# Research: sources/security/openssl/test/recipes/95-test_external_krb5_data/patches/0001-Cons-return-value-from-X509_STORE_CTX_get_current_ce.patch

Source group: `group-027212-48d82239ffb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [0001-Cons-return-value-from-X509_STORE_CTX_get_current_ce.patch](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/95-test_external_krb5_data/patches/0001-Cons-return-value-from-X509_STORE_CTX_get_current_ce.patch)
- **Purpose:** Align Kerberos plugin code with OpenSSL const-correct API for `X509_STORE_CTX_get_current_cert`.
- **Important symbols/config:** `cms_signeddata_verify`, `openssl_callback`, `verify_callback`, `X509_STORE_CTX_get_current_cert`, `X509_dup`, `check_cert_name_or_ip`.
- **Dependencies:** OpenSSL X.509 verify callback interfaces and MIT Kerberos plugin modules (`pkinit`, `k5tls`).
- **Integration role:** Test-recipe compatibility patch so external krb5 sources build against newer OpenSSL headers.
- **Risks:** One explicit cast `(X509 *)x` in `check_cert_name_or_ip` weakens const-safety and may hide accidental mutation paths.
- **Study notes:** Good follow-up is const-propagating `check_cert_name_or_ip` (and callees) to `const X509 *` to remove the cast.

### [0001-Fix-X509_NAME-const-issues-in-krb.patch](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/95-test_external_krb5_data/patches/0001-Fix-X509_NAME-const-issues-in-krb.patch)
- **Purpose:** Fix `X509_NAME` constness mismatches (`X509_get_subject_name`-style returns), plus minor formatting churn.
- **Important symbols/config:** `rfc2253_name(const X509_NAME *...)`, `get_cert_cn`, `create_identifiers_from_stack`, local `const X509_NAME *` conversions.
- **Dependencies:** OpenSSL `X509_NAME` accessors and Kerberos PKINIT/TLS helpers.
- **Integration role:** Keeps krb5 plugin code compiling cleanly as OpenSSL APIs tighten const semantics.
- **Risks:** Patch mixes semantic fixes with broad whitespace/line-wrap edits, increasing review/merge noise.
- **Study notes:** If rebasing often, split semantic const fixes from formatting-only edits to reduce conflict surface.

### [0001-Use-Accessors-for-ASN1_STRING-values-from-OpenSSL.patch](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/95-test_external_krb5_data/patches/0001-Use-Accessors-for-ASN1_STRING-values-from-OpenSSL.patch)
- **Purpose:** Replace direct `ASN1_STRING` field access (`->data`, `->length`, `->type`) with official accessors before struct opacity lands.
- **Important symbols/config:** `ASN1_STRING_type`, `ASN1_STRING_get0_data`, `ASN1_STRING_length`, updates in `cms_signeddata_verify` and `crypto_retrieve_X509_sans`.
- **Dependencies:** OpenSSL CMS/X509 SAN parsing paths; linked upstream issue indicates forward-compat pressure.
- **Integration role:** Future-proofs external-krb5 test fixture against OpenSSL internal-struct encapsulation changes.
- **Risks:** Existing assumptions about string termination remain (e.g., `%s`/`strdup` on ASN.1 data); accessor migration does not by itself enforce NUL safety.
- **Study notes:** Accessor migration is correct direction; a separate hardening pass should favor length-aware duplication/logging for SAN DNS strings.

### [0001-constify-X509_EXTENSION-return-values.patch](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/95-test_external_krb5_data/patches/0001-constify-X509_EXTENSION-return-values.patch)
- **Purpose:** Update local variables to `const X509_EXTENSION *` where extension objects are read-only.
- **Important symbols/config:** `crypto_retrieve_X509_sans` (`ext`), `get_cert_sans` (`san_ext`), `X509_get_ext*` usage.
- **Dependencies:** OpenSSL extension retrieval/parsing APIs and SAN extraction flow.
- **Integration role:** Small const-correctness shim to keep krb5 integration code warning-free/compatible with newer OpenSSL signatures.
- **Risks:** Very low functional risk; primarily type-safety cleanup.
- **Study notes:** This is part of a broader constification trend across the patch set (`X509`, `X509_NAME`, `X509_EXTENSION`, `ASN1_STRING`).

