# Research: sources/security/openssl/test/recipes/95-test_external_rpki-client-portable.t

Source group: `group-027125-0867d1bbad17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/95-test_external_ech_bssl.t`
- **Purpose:** Runs external ECH interoperability tests against BoringSSL (client-side and server-side scripts).
- **Important symbols/config:** `setup("test_external_ech_bssl")`; skips on `disabled("external-tests")`, `VMS|MSWin32`, and out-of-tree build (`bldtop_dir() ne srctop_dir()`); `plan tests => 2`.
- **Dependencies:** OpenSSL Perl test harness modules plus shell scripts `ech_bssl_external.sh` and `ech_bssl_server_external.sh`.
- **Integration role:** Recipe wrapper that delegates real behavior to external scripts and reports TAP status.
- **Risks/study notes:** Tight coupling to local source-tree layout and shell environment; no shared-build check here, so script-level assumptions matter.

### `sources/security/openssl/test/recipes/95-test_external_ech_nss.t`
- **Purpose:** Runs external ECH interop tests with NSS (client always; server conditionally).
- **Important symbols/config:** `OSSL_RUN_CI_TESTS` controls plan (`1` in CI, else `2`) and suppresses server test; same external/OS/out-of-tree skip gates as BoringSSL variant.
- **Dependencies:** `ech_nss_external.sh`, `ech_nss_server_external.sh`; OpenSSL test harness.
- **Integration role:** CI-aware recipe around NSS-based ECH checks.
- **Risks/study notes:** Documented stdout-buffering issue in NSS selfserv path; CI behavior intentionally diverges from local behavior.

### `sources/security/openssl/test/recipes/95-test_external_krb5.t`
- **Purpose:** Executes Kerberos-related external integration test.
- **Important symbols/config:** Requires `external-tests` and presence of `krb5/src/configure.ac`; sets `OPENSSL_MODULES` and `OPENSSL_CONF` to ensure provider/conf resolution; `plan tests => 1`.
- **Dependencies:** Local `krb5` source checkout and `krb5.sh`.
- **Integration role:** Validates OpenSSL behavior with external krb5 stack using controlled provider config.
- **Risks/study notes:** Fails/skip behavior depends on repo vendoring/submodule state; environment variables can affect neighboring tests if reused process-wide.

### `sources/security/openssl/test/recipes/95-test_external_oqsprovider.t`
- **Purpose:** Intended to test external `oqsprovider` integration.
- **Important symbols/config:** Includes normal gates (`external-tests`, OS, shared build), then unconditional `plan skip_all => "oqsprovider HEAD is currently broken - skipping test"`.
- **Dependencies:** Would use `oqsprovider.sh` and `SHLIB_VERSION_NUMBER`, but unreachable due to unconditional skip.
- **Integration role:** Currently disabled placeholder.
- **Risks/study notes:** Dead code after `plan skip_all`; test coverage gap for oqsprovider until skip is removed.

### `sources/security/openssl/test/recipes/95-test_external_pkcs11_provider.t`
- **Purpose:** Runs external pkcs11-provider integration test.
- **Important symbols/config:** Requires `external-tests`, non-Windows/VMS, shared build, and in-tree build; `plan tests => 1`.
- **Dependencies:** `pkcs11-provider.sh`.
- **Integration role:** Compatibility check between OpenSSL and pkcs11 provider ecosystem.
- **Risks/study notes:** Strict environment/build constraints; out-of-tree users get no coverage.

### `sources/security/openssl/test/recipes/95-test_external_pyca.t`
- **Purpose:** Intended to run Python `cryptography` (pyca) compatibility tests.
- **Important symbols/config:** Has expected gates (`external-tests`, OS, pyca checkout, shared), then unconditional `plan skip_all => "PYCA Cryptography needs updating"`.
- **Dependencies:** Would use `cryptography.sh`, but currently skipped.
- **Integration role:** Disabled compatibility test slot for pyca/OpenSSL 4.0 transition.
- **Risks/study notes:** Known coverage hole; comments indicate pending upstream/interop update.

### `sources/security/openssl/test/recipes/95-test_external_rpki-client-portable.t`
- **Purpose:** Runs external rpki-client portable test against a specified release tarball.
- **Important symbols/config:** Hardcodes `RPKI_VERSION = "9.7"` and derives download URL/env vars; sets `OPENSSL_MODULES` and `OPENSSL_CONF`; `plan tests => 1`.
- **Dependencies:** Network access to OpenBSD CDN and script `rpki-client-portable.sh`.
- **Integration role:** End-to-end external consumer check with real rpki-client source.
- **Risks/study notes:** Version pin and remote URL availability are fragility points; no OS/build gating beyond `external-tests`.

### `sources/security/openssl/test/recipes/95-test_external_tlsfuzzer.t`
- **Purpose:** Runs TLSFuzzer external test(s), specifically via `tls-fuzzer-cert.sh`.
- **Important symbols/config:** Requires `external-tests`, non-Windows/VMS, and local `tlsfuzzer/tests` directory; sets `TESTDATADIR`; `plan tests => 1`.
- **Dependencies:** `tlsfuzzer` checkout plus shell wrapper.
- **Integration role:** Bridges OpenSSL test harness with external protocol-fuzz test suite.
- **Risks/study notes:** Assumes local checkout completeness; skips silently if tree missing.

### `sources/security/openssl/test/recipes/99-test_ecstress.t`
- **Purpose:** Optional EC stress binary test.
- **Important symbols/config:** Always plans one test; guarded by `ECSTRESS` env var inside `SKIP` block; runs `test(["ecstresstest"])`.
- **Dependencies:** Built `ecstresstest` executable and harness modules.
- **Integration role:** Opt-in heavy/stress coverage outside default CI path.
- **Risks/study notes:** Easy to miss regressions if `ECSTRESS` is not set in regular pipelines.

### `sources/security/openssl/test/recipes/99-test_fuzz_acert.t`
- **Purpose:** Fuzz harness entry for `acert`.
- **Important symbols/config:** `$fuzzer="acert"`; `plan tests => 2`; `require_ok(.../fuzz.pl)` then `fuzz_ok($fuzzer)`.
- **Dependencies:** `fuzz.pl` plus corpus directory `fuzz/corpora/acert` and `acert-test` target binary.
- **Integration role:** Thin adapter registering one fuzz target in TAP suite.
- **Risks/study notes:** If corpus dir missing, fuzz.pl converts to skip; apparent pass may hide missing assets.

### `sources/security/openssl/test/recipes/99-test_fuzz_asn1.t`
- **Purpose:** Fuzz entry for `asn1`.
- **Important symbols/config:** Same common pattern; `$fuzzer="asn1"`.
- **Dependencies/integration:** Uses shared `fuzz.pl` path and `asn1-test` target.
- **Risks/study notes:** Coverage depends on corpus presence and fuzzer build outputs.

### `sources/security/openssl/test/recipes/99-test_fuzz_asn1parse.t`
- **Purpose:** Fuzz entry for `asn1parse`.
- **Important symbols/config:** Common 2-test pattern with `require_ok` + `fuzz_ok`.
- **Dependencies/integration:** Requires `asn1parse-test` and matching corpus.
- **Risks/study notes:** Same corpus-missing skip behavior.

### `sources/security/openssl/test/recipes/99-test_fuzz_bignum.t`
- **Purpose:** Fuzz entry for `bignum`.
- **Important symbols/config:** `$fuzzer="bignum"`; standard `fuzz.pl` workflow.
- **Dependencies/integration:** `bignum-test` binary + corpus.
- **Risks/study notes:** No feature gate, so failures likely reflect build/runtime/corpus issues directly.

### `sources/security/openssl/test/recipes/99-test_fuzz_bndiv.t`
- **Purpose:** Fuzz entry for `bndiv`.
- **Important symbols/config:** Standard wrapper around `fuzz.pl`.
- **Dependencies/integration:** `bndiv-test` + corpus directory.
- **Risks/study notes:** Same generic fuzz harness caveats.

### `sources/security/openssl/test/recipes/99-test_fuzz_client.t`
- **Purpose:** Fuzz entry for TLS client parser/logic target (`client`).
- **Important symbols/config:** Common wrapper; no explicit feature skip.
- **Dependencies/integration:** `client-test` target and corpus.
- **Risks/study notes:** Lacks protocol feature gate; relies on build system to provide viable target.

### `sources/security/openssl/test/recipes/99-test_fuzz_cmp.t`
- **Purpose:** Fuzz entry for CMP target.
- **Important symbols/config:** Skip-all when `disabled("cmp")`; otherwise standard fuzz wrapper.
- **Dependencies/integration:** CMP-enabled build, `cmp-test`, and corpus.
- **Risks/study notes:** Correctly guards optional feature, reducing false failures on minimal builds.

### `sources/security/openssl/test/recipes/99-test_fuzz_cms.t`
- **Purpose:** Fuzz entry for CMS.
- **Important symbols/config:** Skip-all when `disabled("cms")`; then common flow.
- **Dependencies/integration:** CMS support + corpus/target.
- **Risks/study notes:** Feature gate avoids noisy failures in stripped configurations.

### `sources/security/openssl/test/recipes/99-test_fuzz_conf.t`
- **Purpose:** Fuzz entry for config parser target (`conf`).
- **Important symbols/config:** Standard 2-test pattern with no pre-skip gate.
- **Dependencies/integration:** `conf-test` target and corpus.
- **Risks/study notes:** Environment/config parsing fuzzing can be sensitive to locale/env details.

### `sources/security/openssl/test/recipes/99-test_fuzz_crl.t`
- **Purpose:** Fuzz entry for CRL handling.
- **Important symbols/config:** Standard `fuzz.pl` wrapper.
- **Dependencies/integration:** `crl-test` target and corpus.
- **Risks/study notes:** No explicit feature gate; assumes CRL path is built.

### `sources/security/openssl/test/recipes/99-test_fuzz_ct.t`
- **Purpose:** Fuzz entry for Certificate Transparency logic.
- **Important symbols/config:** Skip-all if `disabled("ct")`; standard flow otherwise.
- **Dependencies/integration:** CT-enabled build + target/corpus.
- **Risks/study notes:** Properly optionalized; missing CT support manifests as skip not fail.

### `sources/security/openssl/test/recipes/99-test_fuzz_decoder.t`
- **Purpose:** Fuzz entry for generic decoder framework.
- **Important symbols/config:** Standard two-step require+run.
- **Dependencies/integration:** `decoder-test` target and corpus.
- **Risks/study notes:** Decoder fuzzing quality depends heavily on corpus breadth.

### `sources/security/openssl/test/recipes/99-test_fuzz_dtlsclient.t`
- **Purpose:** Fuzz entry for DTLS client path.
- **Important symbols/config:** Skip-all when `disabled("dtls")`; common harness afterward.
- **Dependencies/integration:** DTLS-enabled build and `dtlsclient-test`.
- **Risks/study notes:** Explicit feature guard reduces portability noise.

### `sources/security/openssl/test/recipes/99-test_fuzz_dtlsserver.t`
- **Purpose:** Fuzz entry for DTLS server path.
- **Important symbols/config:** Same `disabled("dtls")` gate and standard flow.
- **Dependencies/integration:** DTLS support + `dtlsserver-test` and corpus.
- **Risks/study notes:** Mirrors dtlsclient structure for server-side surface.

### `sources/security/openssl/test/recipes/99-test_fuzz_hashtable.t`
- **Purpose:** Fuzz entry for hashtable internals.
- **Important symbols/config:** Common `fuzz.pl` wrapper with no precondition gate.
- **Dependencies/integration:** `hashtable-test` target + corpus.
- **Risks/study notes:** Internal structure fuzzing can catch memory-safety regressions early.

### `sources/security/openssl/test/recipes/99-test_fuzz_ml-dsa.t`
- **Purpose:** Fuzz entry for ML-DSA (post-quantum signature) components.
- **Important symbols/config:** Skip-all if `disabled("ml-dsa")`; otherwise standard flow.
- **Dependencies/integration:** ML-DSA-enabled build and corpus/target.
- **Risks/study notes:** New algorithm surface; corpus maturity is likely evolving.

### `sources/security/openssl/test/recipes/99-test_fuzz_ml-kem.t`
- **Purpose:** Fuzz entry for ML-KEM (post-quantum KEM) components.
- **Important symbols/config:** Skip-all on `disabled("ml-kem")`; standard harness.
- **Dependencies/integration:** ML-KEM support plus `ml-kem-test` target and corpus.
- **Risks/study notes:** Same PQC maturity/corpus-risk profile as ML-DSA.

### `sources/security/openssl/test/recipes/99-test_fuzz_pem.t`
- **Purpose:** Fuzz entry for PEM parsing.
- **Important symbols/config:** Standard wrapper with no explicit feature gate.
- **Dependencies/integration:** `pem-test` + corpus.
- **Risks/study notes:** PEM is a broad ingress format; useful high-value fuzz target.

### `sources/security/openssl/test/recipes/99-test_fuzz_pkcs12.t`
- **Purpose:** Fuzz entry for PKCS#12 handling.
- **Important symbols/config:** Standard `plan tests => 2` + `fuzz_ok("pkcs12")`.
- **Dependencies/integration:** `pkcs12-test` target and corpus.
- **Risks/study notes:** Newly added (2026 header) suggests active expansion of fuzz surface.

### `sources/security/openssl/test/recipes/99-test_fuzz_provider.t`
- **Purpose:** Fuzz entry for provider framework interactions.
- **Important symbols/config:** Common fuzz wrapper pattern.
- **Dependencies/integration:** `provider-test` target + corpus.
- **Risks/study notes:** Provider model complexity can make regressions subtle; target likely high-impact.

### `sources/security/openssl/test/recipes/99-test_fuzz_punycode.t`
- **Purpose:** Fuzz entry for punycode/IDN conversion logic.
- **Important symbols/config:** Standard wrapper.
- **Dependencies/integration:** `punycode-test` target and corpus.
- **Risks/study notes:** String/transcoding paths often prone to edge-case bugs; corpus diversity matters.

### `sources/security/openssl/test/recipes/99-test_fuzz_quic_client.t`
- **Purpose:** Fuzz entry for QUIC client behavior.
- **Important symbols/config:** Skip-all when `disabled("quic")`.
- **Dependencies/integration:** QUIC-enabled build, `quic-client-test`, corpus.
- **Risks/study notes:** QUIC targets are feature-gated; skipped in non-QUIC builds.

### `sources/security/openssl/test/recipes/99-test_fuzz_quic_lcidm.t`
- **Purpose:** Fuzz entry for QUIC LCIDM component.
- **Important symbols/config:** Requires QUIC support (`disabled("quic")` gate).
- **Dependencies/integration:** `quic-lcidm-test` + corpus.
- **Risks/study notes:** Component-specific target; naming implies internal module-level fuzzing.

### `sources/security/openssl/test/recipes/99-test_fuzz_quic_rcidm.t`
- **Purpose:** Fuzz entry for QUIC RCIDM component.
- **Important symbols/config:** QUIC gate + shared harness pattern.
- **Dependencies/integration:** `quic-rcidm-test` and corpus.
- **Risks/study notes:** Complements other QUIC module fuzzers for broader protocol coverage.

### `sources/security/openssl/test/recipes/99-test_fuzz_quic_server.t`
- **Purpose:** Fuzz entry for QUIC server behavior.
- **Important symbols/config:** Requires QUIC support; standard 2-test wrapper.
- **Dependencies/integration:** `quic-server-test` + corpus.
- **Risks/study notes:** Server-side state machines are high-complexity fuzz targets.

### `sources/security/openssl/test/recipes/99-test_fuzz_quic_srtm.t`
- **Purpose:** Fuzz entry for QUIC SRTM component.
- **Important symbols/config:** QUIC-gated standard wrapper.
- **Dependencies/integration:** `quic-srtm-test` and corpus.
- **Risks/study notes:** Another specialized QUIC internal target; useful for decomposed fuzz coverage.

### `sources/security/openssl/test/recipes/99-test_fuzz_server.t`
- **Purpose:** Fuzz entry for TLS server target (`server`).
- **Important symbols/config:** Standard wrapper, no explicit feature gate.
- **Dependencies/integration:** `server-test` binary + corpus.
- **Risks/study notes:** Broad network-facing attack surface; corpus quality is critical.

### `sources/security/openssl/test/recipes/99-test_fuzz_sl-dsa.t`
- **Purpose:** Fuzz entry for SLH-DSA target.
- **Important symbols/config:** File name says `sl-dsa`, but `$fuzzer` is `"slh-dsa"` and gate uses that value.
- **Dependencies/integration:** `slh-dsa-test` target and corpus, feature gate `disabled($fuzzer)`.
- **Risks/study notes:** Filename/target naming mismatch is noteworthy; likely intentional abbreviation in filename but worth verifying to avoid confusion.

### `sources/security/openssl/test/recipes/99-test_fuzz_smime.t`
- **Purpose:** Fuzz entry for S/MIME processing.
- **Important symbols/config:** Standard wrapper pattern.
- **Dependencies/integration:** `smime-test` + corpus.
- **Risks/study notes:** Mail-format parsing has many edge cases; corpus depth influences value.

### `sources/security/openssl/test/recipes/99-test_fuzz_v3name.t`
- **Purpose:** Fuzz entry for X.509 v3 name handling.
- **Important symbols/config:** Standard `fuzz.pl` usage.
- **Dependencies/integration:** `v3name-test` and corpus.
- **Risks/study notes:** ASN.1/name normalization paths are historically bug-prone.

### `sources/security/openssl/test/recipes/99-test_fuzz_x509.t`
- **Purpose:** Fuzz entry for X.509 processing.
- **Important symbols/config:** Skip-all if `disabled("ocsp")` (not `x509`), then standard wrapper.
- **Dependencies/integration:** `x509-test` target + corpus + OCSP-enabled build.
- **Risks/study notes:** OCSP gate may be a proxy dependency of the target; worth confirming whether it is stricter than necessary.

### `sources/security/openssl/test/recipes/fuzz.pl`
- **Purpose:** Shared helper implementing `fuzz_ok($target)` for all fuzz recipe wrappers.
- **Important symbols/config:** Validates single arg; maps to corpus dir `srctop_dir('fuzz','corpora',$f)`; runs `fuzz(["$f-test", $d])`; skips if corpus dir missing.
- **Dependencies:** `OpenSSL::Glob`, `OpenSSL::Test` (`run`, `skip`, `ok`, `fuzz`, `srctop_dir`).
- **Integration role:** Centralized harness logic to avoid duplication across dozens of `99-test_fuzz_*.t`.
- **Risks/study notes:** Missing corpus yields skip not fail, which can mask absent test assets in CI unless skip counts are monitored.

### `sources/security/openssl/test/recipes/ocsp-response.der`
- **Purpose:** Binary DER fixture (appears to be an OCSP response test artifact).
- **Important symbols/config:** Not code; consumed as static input by tests expecting deterministic OCSP parsing/verification behavior.
- **Dependencies/integration:** Linked indirectly by whichever recipe/script references this fixture.
- **Risks/study notes:** Binary fixture changes are hard to review textually; provenance/regeneration process should be documented elsewhere.

### `sources/security/openssl/test/recipes/tconversion.pl`
- **Purpose:** Reusable test utility for conversion round-trip testing (key/cert/container formats) and cert-content assertions.
- **Important symbols/config:** `tconversion(%opts)` with required `-type`, `-in`; conversion sets via `%conversionforms`; optional `-args`, `-prefix`; dynamic TAP plan sizing with special cases (`p7d`, `pvk`); helper assertions (`cert_contains`, `has_version`, `has_SKID`, `has_AKID`, date extractors).
- **Dependencies:** `File::Compare`, `File::Copy`, `OpenSSL::Test`, `Time::Piece`, `POSIX::strftime`; external `openssl` CLI via `app(...)`.
- **Integration role:** Common plumbing used by multiple recipes to enforce format conversion fidelity and certificate field expectations.
- **Risks/study notes:** Writes temp output files without cleanup (`cert_contains.out`, etc.); skip count in `SKIP` block is fixed (`22`) and could drift if conversion matrix changes.

