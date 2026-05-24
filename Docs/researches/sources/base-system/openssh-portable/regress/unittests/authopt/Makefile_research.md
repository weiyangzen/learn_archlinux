# Research: sources/base-system/openssh-portable/regress/unittests/authopt/Makefile

Source group: `group-004296-d39a40522a0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/openssh-portable/regress/unittests/authopt/Makefile`

- **Purpose**: Builds and runs the `authopt` unit test binary (`test_authopt`) for OpenSSH authorization-option logic.
- **Key configuration/symbols**:
  - `PROG=test_authopt`
  - `SRCS=tests.c` plus `auth-options.c` and a large set of ssh core/lib sources.
  - OpenSSL-backed crypto paths are selected (`digest-openssl.c`, `ed25519-openssl.c`), while libc alternatives are commented out.
  - `REGRESS_TARGETS=run-regress-${PROG}` and run rule uses `TEST_ENV`, `UNITTEST_ARGS`, `-d ${.CURDIR}/testdata`.
  - Includes OpenBSD regress harness via `.include <bsd.regress.mk>`.
- **Dependencies**:
  - OpenBSD-style `bsd.regress.mk` infrastructure.
  - Test fixture directory `testdata` (cert/key material consumed by `tests.c`).
  - Linked ssh internals (`sshkey`, `authfile`, `sshbuf`, cipher/mac/digest, sk/pkcs11 client code).
- **Integration role**: This is the glue layer that compiles unit tests against near-production ssh code paths, reducing mock drift.
- **Risks/maintenance notes**:
  - Very broad source linkage increases build fragility when ssh internals change.
  - Backend choice (OpenSSL vs libc digest/ed25519) can make behavior/platform coverage uneven.
  - Test runtime correctness depends on external env vars and fixture path assumptions.

### FILE: `sources/base-system/openssh-portable/regress/unittests/authopt/tests.c`

- **Purpose**: Regression/unit coverage for three core authopt behaviors:
  - parsing authorized_keys options (`sshauthopt_parse`)
  - extracting cert critical options/extensions (`sshauthopt_from_cert`)
  - merging key options with cert options (`sshauthopt_merge`)
- **Important symbols and test scaffolding**:
  - Helpers: `load_key()`, `default_authkey_opts()`, `default_authkey_restrict_opts()`, `commasplit()`, `compare_opts()`.
  - Entry points: `test_authkeys_parse()`, `test_cert_parse()`, `test_merge()`, called from `tests()`.
  - Uses `TEST_START/TEST_DONE` and `ASSERT_*` macros from `test_helper`.
  - Validates fields including permit flags, `restricted`, `cert_authority`, `force_command`, `required_from_host_cert`, `required_from_host_keys`, `env`, `permitopen`, and `force_tun_device`.
- **Dependencies**:
  - Headers/modules: `sshkey.h`, `authfile.h`, `auth-options.h`, `misc.h`, `log.h`.
  - Fixture loader: `test_data_file(name)` + `sshkey_load_public(...)`.
  - Logging setup via `log_init(...)` and verbosity from `test_is_verbose()`.
- **Integration role**:
  - Exercises auth option semantics against real cert fixtures (`*.cert` in testdata), not just synthetic structs.
  - Encodes precedence and compatibility contracts between authorized_keys and cert-side restrictions.
- **Risks/gaps**:
  - Heavy macro use (`FLAG_TEST`, `STRING_TEST`, `ARRAY_TEST`, merge macros) improves coverage density but can reduce failure readability/debug trace clarity.
  - Error-path checks often assert only null/non-null or empty `errstr`, not specific diagnostics.
  - Coverage is strong on flag/string/array combinations, but future option additions may silently lack tests unless macros are extended.
- **Study notes**:
  - To understand expected semantics, trace this file alongside `auth-options.c` and fixture naming patterns (`no_*`, `only_*`, `all_permit`, `no_permit`, `force_command`, `sourceaddr`).
  - `test_merge()` is the best compact spec for precedence rules (key defaults/restrict vs cert constraints).

