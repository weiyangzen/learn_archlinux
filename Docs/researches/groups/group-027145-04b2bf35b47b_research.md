### FILE: [dh_p1024_t1862_pkcs3.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam_check_data/invalid/dh_p1024_t1862_pkcs3.pem)
- **Purpose**: Negative DH-parameter fixture (PKCS#3 form: `p` + `g`) for `20-test_dhparam_check`.
- **Important symbols/config**: `p1024` indicates 1024-bit modulus; `t1862` matches FIPS 186-2 naming convention used in this test area.
- **Dependencies**: Consumed by [`20-test_dhparam_check.t`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam_check.t) via `invalid/*.pem`; checked by `openssl dhparam -check` and `openssl pkeyparam -check`.
- **Integration role**: Must fail both CLI validation paths; observed failure is `DH_check_ex: check p not safe prime` (`crypto/dh/dh_check.c:131`).
- **Risks**: If safe-prime validation regresses, weak DH params could be accepted.
- **Study notes**: This fixture validates semantic correctness, not parse correctness (file parses and prints fine with `pkeyparam -text`).

### FILE: [dh_p2048_t1862_pkcs3.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam_check_data/invalid/dh_p2048_t1862_pkcs3.pem)
- **Purpose**: 2048-bit invalid DH PKCS#3 parameter fixture.
- **Important symbols/config**: `p2048` modulus size; `t1862` naming aligns with FIPS 186-2-type generation labels elsewhere.
- **Dependencies**: Same recipe/harness and CLI checks as above.
- **Integration role**: Ensures rejection is consistent at 2048-bit size, not only at smaller groups.
- **Risks**: Accepting this would indicate broken primality/safe-prime checks despite syntactically valid PEM.
- **Study notes**: Fails with same `check p not safe prime` path, showing a shared invalidity class across sizes.

### FILE: [dh_p2048_t1864_pkcs3.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam_check_data/invalid/dh_p2048_t1864_pkcs3.pem)
- **Purpose**: 2048-bit invalid DH PKCS#3 fixture with FIPS 186-4-style naming.
- **Important symbols/config**: `t1864` corresponds to FIPS 186-4 naming convention (`DH_PARAMGEN_TYPE_FIPS_186_4` in `include/openssl/dh.h`), though this file itself is just PKCS#3 params.
- **Dependencies**: Same invalid fixture loop in `20-test_dhparam_check.t`.
- **Integration role**: Confirms rejection independent of 186-2 vs 186-4 naming lineage.
- **Risks**: Name could be misread as “should be valid”; keeping it in `invalid/` is an explicit guard against that assumption.
- **Study notes**: Runtime failure again is specifically safe-prime-related, not a format or IO error.

### FILE: [dh_p3072_t1862_pkcs3.pem](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam_check_data/invalid/dh_p3072_t1862_pkcs3.pem)
- **Purpose**: 3072-bit invalid DH PKCS#3 fixture for high-bitlength negative coverage.
- **Important symbols/config**: `p3072` modulus size; `t1862` naming ties to FIPS 186-2 test taxonomy.
- **Dependencies**: Used by same recipe, required to fail in both `dhparam` and `pkeyparam` check flows.
- **Integration role**: Extends unsafe-prime rejection coverage to larger DH groups.
- **Risks**: Large-parameter edge cases can bypass weaker validators; this fixture defends that path.
- **Study notes**: Same deterministic failure class (`check p not safe prime`) suggests these four files are intentionally parallel variants across parameter sizes/types.
