# Research: sources/security/openssl/crypto/ec/ecx_s390x.c

Source group: `group-026861-e60e703a7b32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ec/ecx_meth.c`

**Purpose**
- Defines ASN.1/EVP glue for ECX-family keys: `X25519`, `X448`, `Ed25519`, `Ed448`.
- Bridges low-level `ECX_KEY` objects with OpenSSL’s generic `EVP_PKEY` framework for encode/decode, print, import/export, copy, and control operations.

**Important symbols / configuration**
- Core key I/O callbacks: `ecx_pub_encode`, `ecx_pub_decode`, `ecx_priv_encode`, `ecx_priv_decode_ex`.
- Metadata callbacks: `ecx_size`, `ecx_bits`, `ecx_security_bits`, `ecx_cmp_parameters`.
- Key mutation/access: `ecx_set_priv_key`, `ecx_set_pub_key`, `ecx_get_priv_key`, `ecx_get_pub_key`.
- Provider bridge: `ecx_pkey_export_to` and `ecx_generic_import_from` via `OSSL_PARAM_BLD` and importer fn pointer.
- EdDSA-specific controls/signature metadata:
  - `ecd_ctrl` returns `NID_undef` digest (pure EdDSA only).
  - `ecd_item_verify` enforces `ED25519/ED448` + absent ASN.1 params.
  - `ecd_item_sign*`, `ecd_sig_info_set*` set algorithm IDs and sig info.
- Public method tables:
  - `ossl_ecx25519_asn1_meth`, `ossl_ecx448_asn1_meth`
  - `ossl_ed25519_asn1_meth`, `ossl_ed448_asn1_meth`

**Dependencies**
- Internal ECX backend and key helpers: `crypto/ecx.h`, `ecx_backend.h`, `ec_local.h`.
- ASN.1/X.509/PKCS#8 plumbing: `x509.h`, `param_build.h`, `asn1`/`evp` internals.
- Provider/libctx hookup: `internal/provider.h`, `EVP_KEYMGMT_get0_provider`, `ossl_provider_libctx`.

**Integration role**
- Acts as the compatibility layer between legacy ASN.1 method tables (`EVP_PKEY_ASN1_METHOD`) and newer provider keymgmt import/export paths.
- Ensures ECX keys can move across certificate/key serialization, TLS key-share controls, and provider-native keydata.

**Risks / sharp edges**
- Several paths assume valid internal state (`pkey->ameth`, `pkey->pkey.ecx`) and can fail hard if callers violate invariants.
- `ecx_pkey_dirty_cnt` always returns `1`; safe under “immutable after set” assumption, risky if future mutable-update logic is introduced.
- Private key bytes are copied out directly in getters; caller-side buffer handling and secrecy controls remain critical.
- Correctness relies on KEYLEN/KEYLENID/NID mapping macros being consistent across all ECX types.

**Study notes**
- Read this alongside `crypto/ecx.h` and backend implementations to understand where validation/clamping happens (`ossl_ecx_key_op`, `ossl_ecx_key_fromdata`).
- Compare EdDSA `item_sign/item_verify` flow with ECDSA to see how digest-less signing is encoded in OpenSSL ASN.1 machinery.
- Method tables are the fastest map for “which callback handles which EVP/ASN.1 lifecycle stage.”

---

## `sources/security/openssl/crypto/ec/ecx_s390x.c`

**Purpose**
- Provides IBM s390x hardware-assisted scalar multiplication routines for X25519/X448 and Ed25519/Ed448.
- Performs architecture-specific input conditioning (endianness, clamping/reduction) before invoking `s390x_pcc`.

**Important symbols / configuration**
- Field reduction helpers: `s390x_x25519_mod_p`, `s390x_x448_mod_p`.
- Hardware-backed ops:
  - `s390x_x25519_mul`, `s390x_x448_mul`
  - `s390x_ed25519_mul`, `s390x_ed448_mul`
- Uses `S390X_SCALAR_MULTIPLY_*` operation codes and `s390x_pcc(...)` return convention.
- Sensitive scalar cleanup with `OPENSSL_cleanse`.
- Constant-time conditional swap in reduction helpers: `constant_time_cond_swap_buff`.

**Dependencies**
- s390x arch layer: `arch/s390x_arch.h` (`s390x_flip_endian*`, `s390x_pcc`).
- ECX/OpenSSL internals: `crypto/ecx.h`, `ec_local.h`, `ecx_backend.h`.
- Constant-time utilities: `internal/constant_time.h`.

**Integration role**
- Backend acceleration path for ECX arithmetic on s390x, likely selected by higher-level ECX backend dispatch.
- Converts between OpenSSL’s byte layouts and hardware instruction expectations (notably 32/64-bit endian flips and padded 64-byte buffers for 448-bit forms).

**Risks / sharp edges**
- Highly sensitive to byte-order and byte-offset correctness (`+8` offset in X448 reduction path, 56/57-byte copy boundaries).
- Hardware API semantics are inverted (`s390x_pcc(...) ? 0 : 1`), easy to misread and regress.
- Union-buffer sizing/alignment assumptions must remain consistent with PCC ABI.
- Only scalar inputs are cleansed; intermediate/public coordinate buffers remain, which is expected but worth understanding for threat modeling.

**Study notes**
- Verify this against RFC7748/EdDSA clamping rules to confirm pre-processing matches spec.
- Cross-check fallback software paths to ensure identical canonicalization and error behavior.
- Good candidate for architecture-specific test vectors focused on boundary inputs (high bit set, non-canonical field elements, short/zero scalars).

