# Research: sources/base-system/openssh-portable/regress/unittests/sshsig/webauthn.html

Source group: `group-004308-8a84ce29a26b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/Makefile`

- **Purpose**: Builds and runs `test_sshsig`, the sshsig unit-test binary in OpenSSH regress.
- **Important symbols/config**:
  - `PROG=test_sshsig`
  - `SRCS=tests.c` plus a large set of core OpenSSH source files (key, buffer, crypto, sig, SK, pkcs11 client, etc.).
  - Uses OpenSSL-backed digest/ed25519 (`digest-openssl.c`, `ed25519-openssl.c`); libc alternatives are present but commented out.
  - `REGRESS_TARGETS=run-regress-${PROG}` with `TEST_ENV`, `UNITTEST_ARGS`, and `-d ${.CURDIR}/testdata`.
  - Includes `<bsd.regress.mk>`.
- **Dependencies**: OpenBSD regress make framework and many `usr.bin/ssh` implementation files.
- **Integration role**: This test links directly against production SSH code paths rather than mocks, giving high-fidelity signature verification coverage.
- **Risks**:
  - Coverage depends on compile-time feature set (OpenSSL/SK/ECC).
  - Tight coupling to many source files can break tests when internal APIs shift.
- **Study notes**: Start here to understand exactly which implementation units are under test and how testdata is injected.

## FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/mktestdata.sh`

- **Purpose**: Regenerates fixture keys, message/namespace files, and signatures used by the unit tests.
- **Important symbols/config**:
  - `NAMESPACE=unittest`
  - Resolves `SK_DUMMY` from `../../../misc/sk-dummy/...`
  - Clears previous fixtures, writes:
    - `signed-data`: fixed message text
    - `namespace`: namespace string
  - Generates keypairs: RSA, ECDSA, ED25519, ECDSA-SK, ED25519-SK.
  - Generates signatures via `ssh-keygen -Y sign` (with `-w "$SK_DUMMY"` for SK keys).
- **Dependencies**: `ssh-keygen`, built `sk-dummy.so`, testdata directory layout.
- **Integration role**: Produces canonical fixture artifacts consumed by `tests.c`.
- **Risks**:
  - Hard fail if `sk-dummy.so` is missing.
  - Destructive to existing fixture files (`rm -f`).
  - Key material/signatures are regenerated; changes can invalidate expected test behavior.
- **Study notes**: If signature tests fail after crypto/SK changes, rerun this script first and compare produced artifacts.

## FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/tests.c`

- **Purpose**: Unit test harness validating sshsig verification across key types and SK variants.
- **Important symbols/config**:
  - `load_file()`: loads fixture into `sshbuf`.
  - `load_key()`: loads expected public key (`sshkey_load_public`).
  - `check_sig()`: `sshsig_dearmor` -> `sshsig_verifyb` -> `sshkey_equal` assertion.
  - `tests()`:
    - Loads `namespace` and `signed-data`.
    - Conditionally runs RSA/ECDSA/ED25519/SK tests under feature macros:
      - `WITH_OPENSSL`
      - `OPENSSL_HAS_ECC`
      - `ENABLE_SK`
    - Includes a WebAuthn-specific fixture check (`ecdsa_sk_webauthn.*`) when ECC+SK are enabled.
  - `benchmarks()`: stub (`no benchmarks`).
- **Dependencies**: `sshsig`, `sshkey`, `sshbuf`, `authfile`, OpenSSL init (when enabled), regress `test_helper`.
- **Integration role**: End-to-end verification that armored/unarmored SSH signatures from fixture files validate and map to expected signer keys.
- **Risks**:
  - Mostly positive-path coverage; limited adversarial/negative cases in this file.
  - Feature-gated tests can silently reduce coverage on some builds.
  - Depends on fixture consistency from `testdata`.
- **Study notes**: `check_sig()` is the core assertion path; follow it when debugging parser/verification regressions.

## FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/webauthn.html`

- **Purpose**: Manual browser demo/tooling page to enroll WebAuthn credentials and convert outputs into OpenSSH-compatible SK key/signature formats (including SSHSIG wrapping).
- **Important symbols/config**:
  - `CBORDecode`: minimal in-page CBOR parser.
  - `SSHMSG`: SSH wire-format packer (`putString`, `putBytes`, `putSSHMSG`, etc.).
  - Enrollment path:
    - `enrollStart()` -> `navigator.credentials.create(...)`
    - `decodeAuthenticatorData()` + `reformatPubkey()` + `reformatPrivkey()` + `privkeyFile()`
  - Assertion path:
    - `assertStart()` -> `navigator.credentials.get(...)`
    - `reformatSignature()` converts ASN.1 ECDSA sig to OpenSSH SK signature payload; optionally wraps in SSHSIG PEM block.
  - Enforces HTTPS in `init()`.
- **Dependencies**: Browser WebAuthn APIs (`navigator.credentials`), Web Crypto (`crypto.subtle`, random), DOM APIs.
- **Integration role**: Developer-side helper for generating/inspecting WebAuthn-derived artifacts compatible with OpenSSH SK expectations; likely used to craft/update test fixtures.
- **Risks**:
  - Explicitly “crappy” parsers/packers: partial protocol handling, weak validation.
  - Heavy use of implicit globals and debug logging (including private key material) is unsafe outside test contexts.
  - Not hardened production code; intended for debugging/demo workflows only.
- **Study notes**: Useful for understanding OpenSSH’s expected WebAuthn-to-SSH data transformations (`sk-ecdsa...` key blob, raw SK signature fields, SSHSIG envelope).

