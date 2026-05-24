### FILE: `sources/security/openssl/test/recipes/20-test_dhparam_data/pkcs3-2-1024.der`
- **Purpose**: Binary PKCS#3 DH parameter fixture for read/parse tests.
- **Important symbols/config**: ASN.1 `SEQUENCE { p INTEGER(1024-bit), g INTEGER }`; `g = 2`.
- **Dependencies**: Parsed via `openssl dhparam -inform DER -text` in [`20-test_dhparam.t:118`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:118).
- **Integration role**: Validates DER decoding path and generator formatting for PKCS#3 (`G: 2 (0x2)` expectation).
- **Risks**: If CLI text formatting changes, this fixture may still decode correctly but test matching can fail.

### FILE: `sources/security/openssl/test/recipes/20-test_dhparam_data/pkcs3-2-1024.pem`
- **Purpose**: PEM PKCS#3 DH parameter fixture for the same semantic case (1024-bit, generator 2).
- **Important symbols/config**: Header `BEGIN DH PARAMETERS`; `p` is 1024-bit; `g = 2`.
- **Dependencies**: First-line PEM type check + `openssl dhparam -text` parsing in [`20-test_dhparam.t:102`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:102).
- **Integration role**: Exercises PEM ingestion path for PKCS#3.
- **Risks**: 1024-bit group is weak for production; acceptable here as deterministic test data only.

### FILE: `sources/security/openssl/test/recipes/20-test_dhparam_data/pkcs3-2-2048.der`
- **Purpose**: DER PKCS#3 DH fixture at larger modulus size.
- **Important symbols/config**: ASN.1 `SEQUENCE` with 2048-bit `p`; `g = 2`.
- **Dependencies**: Read test at [`20-test_dhparam.t:126`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:126).
- **Integration role**: Confirms DER path handles larger key size and correct bit-length reporting.
- **Risks**: Same formatting-coupling risk to CLI output checks.

### FILE: `sources/security/openssl/test/recipes/20-test_dhparam_data/pkcs3-2-2048.pem`
- **Purpose**: PEM PKCS#3 DH fixture for 2048-bit, generator 2 case.
- **Important symbols/config**: `BEGIN DH PARAMETERS`; `p` 2048-bit; `g = 2`.
- **Dependencies**: Read test at [`20-test_dhparam.t:110`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:110).
- **Integration role**: Ensures PEM decoder and CLI text path behave for 2048-bit PKCS#3 input.
- **Risks**: Not guaranteed to be byte-equivalent to DER fixture of same label; tests rely on properties, not identical parameter set.

### FILE: `sources/security/openssl/test/recipes/20-test_dhparam_data/pkcs3-5-1024.der`
- **Purpose**: DER PKCS#3 DH fixture with alternate small generator.
- **Important symbols/config**: ASN.1 `SEQUENCE { p(1024-bit), g }`; `g = 5`.
- **Dependencies**: Read test at [`20-test_dhparam.t:122`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:122).
- **Integration role**: Verifies generator-specific output handling for `g=5`.
- **Risks**: Generator-check logic is string-based in the test; any output style drift can break assertions.

### FILE: `sources/security/openssl/test/recipes/20-test_dhparam_data/pkcs3-5-1024.pem`
- **Purpose**: PEM counterpart for PKCS#3 1024-bit generator-5 scenario.
- **Important symbols/config**: `BEGIN DH PARAMETERS`; `p` 1024-bit; `g = 5`.
- **Dependencies**: Read test at [`20-test_dhparam.t:106`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:106).
- **Integration role**: Covers PEM path for non-default generator.
- **Risks**: Same as above; generator display format is a brittle test seam.

### FILE: `sources/security/openssl/test/recipes/20-test_dhparam_data/x942-0-1024.der`
- **Purpose**: DER X9.42/DHX parameter fixture (not plain PKCS#3).
- **Important symbols/config**: ASN.1 includes `p`, `g`, `q`, and `validationParms` (seed + `pgenCounter`); parsed output shows 1024-bit `p`, 160-bit `q`, seed present, `pcounter` reported.
- **Dependencies**: Read test at [`20-test_dhparam.t:129`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:129); type detected by presence of `Q:` in CLI text.
- **Integration role**: Validates X9.42 DER decode path and differentiation from PKCS#3.
- **Risks**: More structure than PKCS#3 means higher compatibility sensitivity across ASN.1 implementations.

### FILE: `sources/security/openssl/test/recipes/20-test_dhparam_data/x942-0-1024.pem`
- **Purpose**: PEM X9.42/DHX fixture for 1024-bit read tests.
- **Important symbols/config**: Header `BEGIN X9.42 DH PARAMETERS`; includes `p`, `q`, `g`, `SEED`, `pcounter`.
- **Dependencies**: Read test at [`20-test_dhparam.t:114`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:114).
- **Integration role**: Ensures PEM X9.42 parsing and type detection logic work.
- **Risks**: X9.42 fields are optional/extended versus PKCS#3; parser regressions often surface here first.

### Cross-file study notes
- These fixtures feed the `checkdhparams` helper in [`20-test_dhparam.t`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/20-test_dhparam.t:24), which verifies type, bit length, and generator via CLI text output.
- “Same label” PEM/DER files are **scenario pairs**, not necessarily exact transcodes of identical parameter values.
- Quick inspection commands: `openssl dhparam -in <file> -inform PEM|DER -text -noout` and `openssl asn1parse -in <der> -inform DER`.
