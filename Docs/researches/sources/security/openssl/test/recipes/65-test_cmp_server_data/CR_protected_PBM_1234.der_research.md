# Research: sources/security/openssl/test/recipes/65-test_cmp_server_data/CR_protected_PBM_1234.der

Source group: `group-027179-acc927ee4fc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/security/openssl/test/recipes/65-test_cmp_server_data/CR_protected_PBM_1234.der](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/65-test_cmp_server_data/CR_protected_PBM_1234.der)

- **Purpose**
  - Binary DER fixture containing a CMP `PKIMessage` request used by OpenSSL CMP server tests.
  - It is the request input passed to `cmp_server_test` from the recipe at [65-test_cmp_server.t:32](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/65-test_cmp_server.t:32).

- **Important symbols / configuration encoded in the fixture**
  - `PKIHeader` fields include sender `CN=sender`, recipient `CN=receiver`, and `messageTime=20200305160755Z`.
  - `protectionAlg` is **PasswordBasedMAC** with PBM params:
    - salt: `9BBFBF5761CDFDCF3AA410A90B5E4FE7`
    - OWF: `sha256`
    - iterationCount: `500` (`0x01F4`)
    - MAC: `hmac-sha1`
  - Additional header octet strings (likely senderKID / transaction-related identifiers) are present.
  - Body is `PKIBody [2]` (cert request path) containing a CRMF cert request with EC key material (`id-ecPublicKey`, `prime256v1`) and PoP signature (`ecdsa-with-SHA256`).
  - Outer `protection` BIT STRING is present (message-level PBM protection).

- **Dependencies**
  - Loaded by `load_pkimsg()` in [cmp_server_test.c:152](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/cmp_server_test.c:152).
  - Test config sets CMP shared secret/reference in server context (`referenceValue="server"`, `secretValue="1234"`) at [cmp_server_test.c:91](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/cmp_server_test.c:91), [cmp_server_test.c:93](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/cmp_server_test.c:93), which aligns with this PBM-protected fixture.
  - Test recipe requires CMP and EC support; runs under `none`, `default`, and optionally `fips` provider modes at [65-test_cmp_server.t:24](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/65-test_cmp_server.t:24), [65-test_cmp_server.t:27](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/65-test_cmp_server.t:27), [65-test_cmp_server.t:38](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/65-test_cmp_server.t:38).

- **Integration role**
  - Acts as a stable wire-format regression vector to validate CMP server request parsing, PBM verification path, CRMF handling, and error-response generation flow in `OSSL_CMP_CTX_server_perform()`.

- **Risks**
  - Fixture is opaque binary; reviewability and maintainability are low without ASN.1 tooling.
  - Cryptographic profile is mixed-era (OWF `sha256`, MAC `hmac-sha1`); provider-policy differences can affect portability of expectations.
  - Hard-coded coupling to server-side secret/reference means unrelated test refactors can silently break this vector.

- **Study notes**
  - Best first-pass inspection command: `openssl asn1parse -inform DER -in .../CR_protected_PBM_1234.der`.
  - For CMP test debugging, read this fixture together with [cmp_server_test.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/cmp_server_test.c) to track header protection inputs and expected server behavior.

