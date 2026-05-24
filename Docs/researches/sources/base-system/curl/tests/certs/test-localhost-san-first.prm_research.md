# Research: sources/base-system/curl/tests/certs/test-localhost-san-first.prm

Source group: `group-001377-75ec0b97485e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/certs/.gitignore`
- **Purpose:** Keeps generated certificate/test PKI artifacts out of version control.
- **Important patterns:** `test-*.{crl,crt,csr,der,pem}`, `test-*.key*`, and CA state files like `test-ca.{cnt*,db*,raw*,srl}`.
- **Dependencies:** Assumes `genserv.pl` naming convention for generated files.
- **Integration role:** Prevents noisy diffs when TLS test certs are rebuilt locally/CI.
- **Risks:** Broad globs can hide accidentally-created files with matching prefixes.
- **Study notes:** Matches `clean` targets in both CMake and Automake flows.

### `sources/base-system/curl/tests/certs/CMakeLists.txt`
- **Purpose:** CMake-side orchestration for generating and cleaning TLS test certificates.
- **Important symbols/config:** `curl_transform_makefile_inc(...)`, `CERTCONFIG_CA`, `CERTCONFIGS`, `GENERATEDCERTS`; internal option `_CURL_SKIP_BUILD_CERTS`.
- **Dependencies:** Perl (`PERL_EXECUTABLE`), `genserv.pl`, `.prm/.cnf` inputs from `Makefile.inc`.
- **Integration role:** Adds `build-certs` and hooks it into `testdeps` (unless skipped), ensuring cert fixtures exist before TLS tests.
- **Risks:** `_CURL_SKIP_BUILD_CERTS=ON` can cause stale/missing certs if tests still expect regenerated artifacts.
- **Study notes:** Uses shared manifest (`Makefile.inc`) to keep CMake/Autotools outputs aligned.

### `sources/base-system/curl/tests/certs/Makefile.am`
- **Purpose:** Autotools build logic for cert generation/distribution/cleanup.
- **Important symbols/config:** `EXTRA_DIST`, `DISTCLEANFILES=$(GENERATEDCERTS)`, `all-am: test-ca.cacert`.
- **Dependencies:** Includes `Makefile.inc`; requires `@PERL@` and `genserv.pl`.
- **Integration role:** Declares a single primary target (`test-ca.cacert`) to trigger full batch generation, compatible with older GNU Make.
- **Risks:** Single-target shortcut can obscure partial generation failures unless downstream checks verify all outputs.
- **Study notes:** Comment explicitly documents GNU Make <4.3 grouped-target limitation workaround.

### `sources/base-system/curl/tests/certs/Makefile.inc`
- **Purpose:** Shared manifest of cert input configs and expected generated outputs.
- **Important symbols/config:** `CERTCONFIG_CA`, `CERTCONFIGS`, exhaustive `GENERATEDCERTS`, `SRPFILES`.
- **Dependencies:** Consumed by both CMake and Automake pipelines.
- **Integration role:** Central contract for what the cert generator must produce and what should ship in source distribution.
- **Risks:** Manual list drift (missing/new output names) can break clean/dist/testdeps across build systems.
- **Study notes:** Includes special SAN-order and NUL-byte SAN test cases (`test-localhost-san-*`, `test-localhost0h`).

### `sources/base-system/curl/tests/certs/genserv.pl`
- **Purpose:** Generates CA, leaf certs, CRLs, DER/PEM/public-key variants for curl TLS tests.
- **Important symbols/config:** `opensslfail`, `redir`, `KEYSIZE=prime256v1`, CA duration `6000`, leaf duration `300`; `CAPREFIX` + per-prefix `.prm` loop.
- **Dependencies:** OpenSSL CLI (>=1.0.2 implied), Perl core modules (`File::Basename`, `File::Spec`, `IPC::Open3`, `Symbol`), `.prm/.cnf` files.
- **Integration role:** Core fixture producer invoked by both CMake and Autotools; builds deterministic test PKI and revocation material.
- **Risks:** Relies on external `openssl` behavior/version; limited error checking on many `system(...)` calls; writes private keys and pseudo-secrets in working dir.
- **Study notes:** Generates revoked cert state (`test-ca.db`/`test-ca.cnt`) and CRLs per cert, enabling revocation-path test coverage.

### `sources/base-system/curl/tests/certs/srp-verifier-conf`
- **Purpose:** Prebuilt SRP verifier parameter/config data for SRP-related test scenarios.
- **Important symbols/config:** Numeric-indexed verifier records in `id:data:group`-style format.
- **Dependencies:** Consumed by SRP-capable test harness/components (outside this snippet).
- **Integration role:** Provides static crypto test vectors without generating them at runtime.
- **Risks:** Format is opaque; accidental edits are hard to validate manually.
- **Study notes:** Should be treated as fixture data, not human-authored config.

### `sources/base-system/curl/tests/certs/srp-verifier-db`
- **Purpose:** SRP verifier database fixture with sample users.
- **Important symbols/config:** Entries for `jsmith` and `alice` with verifier/salt/group fields.
- **Dependencies:** Used by SRP authentication test paths.
- **Integration role:** Enables deterministic user-auth test cases for SRP support.
- **Risks:** Static credentials are test-only; must never be repurposed for real auth.
- **Study notes:** Complements `srp-verifier-conf`; both should stay version-locked with SRP test expectations.

### `sources/base-system/curl/tests/certs/test-ca.cnf`
- **Purpose:** OpenSSL CA config used for revocation and CRL issuance in tests.
- **Important symbols/config:** `[test]` section points to `database=test-ca.db`, `crlnumber=test-ca.cnt`, CA cert/key files, hash algorithm and day defaults.
- **Dependencies:** `openssl ca` commands in `genserv.pl`.
- **Integration role:** Defines CA state files and policies necessary for test CRL generation.
- **Risks:** Relative file paths assume generator working directory and naming consistency.
- **Study notes:** Minimal config intentionally focused on the subset needed by test issuance/revocation.

### `sources/base-system/curl/tests/certs/test-ca.prm`
- **Purpose:** OpenSSL req/x509 extension profile for root CA certificate generation.
- **Important symbols/config:** `basicConstraints=critical,CA:true`, `keyCertSign,cRLSign`, AIA/CRL distribution URIs, DN defaults.
- **Dependencies:** Consumed by `openssl req/x509` in `genserv.pl`.
- **Integration role:** Defines trust anchor semantics and metadata used by all issued test certs.
- **Risks:** Embedded URLs are synthetic; tests must not require network fetch of AIA/CRL URIs.
- **Study notes:** Also includes `[crl_ext]`, supporting CA CRL behavior used in revocation tests.

### `sources/base-system/curl/tests/certs/test-client-cert.prm`
- **Purpose:** Profile for dual-use client/server cert fixture.
- **Important symbols/config:** SAN `DNS:localhost`; EKU includes both `serverAuth,clientAuth`.
- **Dependencies:** `genserv.pl` per-prefix issuance flow.
- **Integration role:** Exercises scenarios where a certificate is acceptable in both client and server roles.
- **Risks:** Over-broad EKU can mask role-specific validation issues if overused in tests.
- **Study notes:** Useful baseline when testing mutual TLS interoperability.

### `sources/base-system/curl/tests/certs/test-client-eku-only.prm`
- **Purpose:** Profile for client-auth-only EKU fixture.
- **Important symbols/config:** EKU restricted to `clientAuth`; SAN remains `localhost`.
- **Dependencies:** Same OpenSSL generation pipeline.
- **Integration role:** Negative/edge testing for server-side EKU enforcement (cert should not pass as server cert).
- **Risks:** If test harness ignores EKU, expected failures may silently pass.
- **Study notes:** Paired conceptually with `test-client-cert.prm` for EKU-differentiation checks.

### `sources/base-system/curl/tests/certs/test-localhost-san-first.prm`
- **Purpose:** Server cert profile where SAN list begins with `localhost`.
- **Important symbols/config:** `subjectAltName=DNS:localhost,DNS:localhost1,DNS:localhost2`; EKU `serverAuth`.
- **Dependencies:** OpenSSL profile parsing and SAN handling.
- **Integration role:** Validates hostname matching when target SAN is first entry.
- **Risks:** If parser incorrectly stops/normalizes SANs, ordering-related bugs can appear.
- **Study notes:** Complements SAN-order variant with `localhost` last.

### `sources/base-system/curl/tests/certs/test-localhost-san-last.prm`
- **Purpose:** Server cert profile where SAN list ends with `localhost`.
- **Important symbols/config:** `subjectAltName=DNS:localhost1,DNS:localhost2,DNS:localhost`.
- **Dependencies:** Same issuance pipeline.
- **Integration role:** Tests SAN iteration/order-insensitive hostname validation.
- **Risks:** Implementations with first-match assumptions may fail this case.
- **Study notes:** Direct A/B counterpart to `test-localhost-san-first.prm`.

### `sources/base-system/curl/tests/certs/test-localhost.nn.prm`
- **Purpose:** Server cert profile for alternate hostname `localhost.nn`.
- **Important symbols/config:** SAN and CN target `localhost.nn`; EKU `serverAuth`.
- **Dependencies:** Generated by `genserv.pl` and consumed by hostname verification tests.
- **Integration role:** Covers non-default local hostnames and CN/SAN consistency.
- **Risks:** Tests relying only on `localhost` may miss this variant’s coverage.
- **Study notes:** Useful when validating strict SAN matching against non-primary hostnames.

### `sources/base-system/curl/tests/certs/test-localhost.prm`
- **Purpose:** Standard localhost server certificate profile.
- **Important symbols/config:** SAN `DNS:localhost`, EKU `serverAuth`, CA:false constraints.
- **Dependencies:** Main cert generation path.
- **Integration role:** Primary positive fixture for TLS hostname verification in many tests.
- **Risks:** As the default happy-path cert, regressions may hide if only this profile is used.
- **Study notes:** Baseline comparator for all specialized cert variants in this directory.

### `sources/base-system/curl/tests/certs/test-localhost0h.prm`
- **Purpose:** Malformed/edge SAN encoding profile containing embedded NUL byte.
- **Important symbols/config:** `subjectAltName = DER:...:00:68` (encodes `localhost\0h`-style payload).
- **Dependencies:** Requires OpenSSL accepting raw DER SAN extension syntax.
- **Integration role:** Security regression fixture for NUL-byte hostname parsing vulnerabilities.
- **Risks:** Toolchain/version differences may parse or reject this differently, causing flaky portability.
- **Study notes:** High-value negative test artifact; verifies robust hostname validation and string handling.

