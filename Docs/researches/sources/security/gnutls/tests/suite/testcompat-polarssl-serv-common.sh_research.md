# Research: sources/security/gnutls/tests/suite/testcompat-polarssl-serv-common.sh

Source group: `group-026736-d06537429ed0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/suite/Makefile.am`
- **Purpose:** Defines build + test orchestration for non-distributed GnuTLS suite tests in this directory.
- **Important symbols/config:** `check_PROGRAMS` (`rng`, `prime-check`), conditional `scripts_to_test`, `TESTS_ENVIRONMENT` (notably `GNUTLS_SYSTEM_PRIORITY_FILE`, `ASAN_OPTIONS`, `OPENSSL_ia32cap`, `ENABLE_SSL3`, `ENABLE_NON_SUITEB_CURVES`), `LOG_COMPILER=$(LOG_VALGRIND)`.
- **Dependencies:** Links against `libgnutls`, `libgnu`, `libutils`, network libs, plus `-lhogweed -lgmp` for `prime-check`; optional `libev`, `librt`, `pthread`, `libdl` for `eagain-cli`/`mini-record-timing`.
- **Integration role:** Central manifest controlling which binaries/scripts are built/run under `make check`; gates extra tests by platform/features (`WINDOWS`, `MACOSX`, `HAVE_PYTHON_SIX`, etc.).
- **Risks/study notes:** Heavy env coupling; test coverage depends on configure-time feature flags and external tools/languages (Python, shell, valgrind).

### `sources/security/gnutls/tests/suite/README`
- **Purpose:** Documents that this suite contains development-only tests not shipped in releases.
- **Integration role:** Clarifies lifecycle/packaging expectations for this directory.
- **Risk/study note:** Very minimal; no execution guidance or prerequisites listed.

### `sources/security/gnutls/tests/suite/asn1random.pl`
- **Purpose:** Generates random but structurally valid ASN.1 blobs for parser robustness testing.
- **Important symbols/config:** `emit_asn1_hdr`, `emit_asn1_prim`, recursive `emit_asn1_cons`, depth control via `$maxdepth=12`; avoids tag-number form `>=31`.
- **Dependencies:** Perl core only.
- **Integration role:** Used by fuzz-style shell tests (notably `testrandom.sh`) as malformed/untrusted ASN.1 input source.
- **Risks/study notes:** Data is “validly wrapped” but semantically random; useful for crash/exit-code checks, not semantic correctness.

### `sources/security/gnutls/tests/suite/cbc-record-check.sh`
- **Purpose:** Post-processes timing CSVs from `mini-record-timing` and statistically checks timing distinguishability.
- **Important symbols/config:** `OPTIONS` hash profiles, `plot()` embeds R script, KS-test threshold `p=0.05/255`.
- **Dependencies:** `R` with `lattice`; preexisting `out-<hash>.txt` or local `./mini-record-timing`.
- **Integration role:** Side-channel regression analysis helper for CBC record timing behavior.
- **Risks/study notes:** Statistical tests can be noisy/environment-sensitive; colors are random in plots; not listed in `TESTS` by default here.

### `sources/security/gnutls/tests/suite/chain.sh`
- **Purpose:** Verifies certificate-chain outcomes against expected pass/fail classifications across packaged X509 test sets.
- **Important symbols/config:** `SUCCESS`, `FAILURE`, `KNOWN_BUGS` sets; uses `certtool --verify-allow-broken`.
- **Dependencies:** `certtool`, `tar`, GNU userland (`find|sort -z|xargs --null`), optional valgrind wrapping.
- **Integration role:** Regression oracle for chain-validation behavior against fixed corpus (`x509tests.tgz`).
- **Risks/study notes:** Hardcoded expected lists can stale; parsing relies on specific output line (`Chain verification output:`).

### `sources/security/gnutls/tests/suite/eagain-cli.c`
- **Purpose:** Exercises nonblocking handshake behavior under forced intermittent `EAGAIN` on pull/push.
- **Important symbols/config:** custom transport callbacks (`_client_push/_client_pull`), libev loop `_process_data`, asserts direction via `gnutls_record_get_direction`.
- **Dependencies:** GnuTLS, libev, TCP localhost server, POSIX sockets.
- **Integration role:** Client-side counterpart to `eagain.sh`; validates handshake state machine under retry conditions.
- **Risks/study notes:** Uses time-based even/odd microsecond fault injection (nondeterministic pacing); asserts can fail on unexpected event ordering.

### `sources/security/gnutls/tests/suite/eagain.sh`
- **Purpose:** Launches local `gnutls-serv` then runs `eagain-cli` test.
- **Important symbols/config:** server launched with RSA cert/key from `doc/credentials`; `GETPORT`/`wait_server` from common helpers.
- **Dependencies:** `gnutls-serv`, `eagain-cli`, shared `../scripts/common.sh`.
- **Integration role:** End-to-end test harness for EAGAIN-handshake scenario.
- **Risks/study notes:** Requires local build artifacts present/executable; hard-fails on any nonzero client exit.

### `sources/security/gnutls/tests/suite/mini-record-timing.c`
- **Purpose:** Measures server-side processing timing for manipulated CBC records to detect padding-oracle-style timing differences.
- **Important symbols/config:** `MAX_PER_POINT`, `WARM_UP`, `NPOINTS=256`, `push_crippled` mutation logic, multiple `test_st` profiles (`sha1`, `sha256`, `sha384`, `sha1-one`, etc.), priority string with `%NO_ETM`.
- **Dependencies:** POSIX (`fork`, `socketpair`, clocks), GnuTLS PSK APIs; optional `RDTSC`.
- **Integration role:** Generates timing datasets (`out-*.txt`) consumed by analysis scripts like `cbc-record-check.sh`.
- **Risks/study notes:** Extremely environment-sensitive (scheduler, clock source, CPU noise); uses aggressive assumptions/asserts (clock resolution, buffer sizes, protocol version >= TLS1.1).

### `sources/security/gnutls/tests/suite/multi-ticket-reception.sh`
- **Purpose:** Tests TLS 1.3 client handling of multiple NewSessionTicket messages, including very large counts spanning records.
- **Important symbols/config:** Python tlslite-based server (`tls.py --tickets N`), tests for `1`, `3`, `1512` tickets.
- **Dependencies:** Python runtime, tlsfuzzer/tlslite-ng tree, `gnutls-cli`, valgrind (required in script path).
- **Integration role:** Interop/fuzz-adjacent regression for ticket parsing and buffering robustness.
- **Risks/study notes:** Skips without valgrind or tooling; creates symlinks in source tree for tlslite import layout.

### `sources/security/gnutls/tests/suite/params.dh`
- **Purpose:** Static DH parameter PEM used by compatibility server tests.
- **Important symbols/config:** Embedded RFC-style DH params blob.
- **Dependencies:** Consumed by `gnutls-serv --dhparams`.
- **Integration role:** Ensures DHE suites in compat tests have deterministic params source.
- **Risks/study notes:** Hardcoded parameters imply fixed security level and no rotation logic (acceptable for test fixtures).

### `sources/security/gnutls/tests/suite/prime-check.c`
- **Purpose:** Validates that built-in SRP/FFDHE group constants are prime and that FFDHE groups match `p=2q+1`.
- **Important symbols/config:** `test_prime()`, `mpz_probab_prime_p(...,18)`, checks against exported `gnutls_*_group_*` constants.
- **Dependencies:** GnuTLS public group constants, Nettle/GMP big integer functions.
- **Integration role:** Sanity test guarding correctness of shipped finite-field parameters.
- **Risks/study notes:** Assertion-based (abort on failure); probabilistic primality test rounds fixed at 18.

### `sources/security/gnutls/tests/suite/rng.c`
- **Purpose:** Utility to emit random bytes from GnuTLS RNG APIs for statistical testing.
- **Important symbols/config:** modes `nonce|key` -> `GNUTLS_RND_NONCE`/`GNUTLS_RND_KEY`; args `[mode] [nbytes] [outfile]`.
- **Dependencies:** GnuTLS global init + `gnutls_rnd`.
- **Integration role:** Data producer for `testrng.sh`/dieharder runs.
- **Risks/study notes:** Loop writes full 64-byte chunks up to `nbytes` boundary (potential overrun beyond exact requested byte count).

### `sources/security/gnutls/tests/suite/suppressions.valgrind`
- **Purpose:** Valgrind suppression rules to filter known third-party/library false positives/leaks.
- **Important symbols/config:** Entries for libgcrypt init leaks, p11-kit, nettle memxor, libidn, bash/ld artifacts.
- **Dependencies:** Used via `AM_VALGRINDFLAGS`.
- **Integration role:** Keeps valgrind-backed tests signal-rich by suppressing expected noise.
- **Risks/study notes:** Overbroad suppressions may hide real regressions if stack signatures overlap.

### `sources/security/gnutls/tests/suite/test-ciphersuite-names.sh`
- **Purpose:** Verifies ciphersuite name mapping/consistency using JS-based scanner/tests.
- **Important symbols/config:** Node runtime auto-detection (`nodejs` then `node`); generates `gnutls-ciphers.js`.
- **Dependencies:** Node.js, shell script `ciphersuite/scan-gnutls.sh`, `ciphersuite/test-ciphers.js`.
- **Integration role:** Cross-checks textual ciphersuite naming exposed by tooling.
- **Risks/study notes:** Runtime dependency on Node; exits `77` if missing.

### `sources/security/gnutls/tests/suite/testcompat-common`
- **Purpose:** Shared certificate/key/PSK/DH path definitions for compatibility scripts.
- **Important symbols/config:** Many vars (`RSA_CERT`, `ECC_*`, `ED25519_*`, `RSA_PSS_*`, `SERV_PSK`, `DH_PARAMS`, `PSKID`, `PSKKEY`).
- **Dependencies:** Test fixture files under `doc/credentials` and test cert dirs.
- **Integration role:** Single source of fixture paths/identities across interop scripts.
- **Risks/study notes:** Centralized constants reduce duplication but are sensitive to path/layout changes.

### `sources/security/gnutls/tests/suite/testcompat-oldgnutls.sh`
- **Purpose:** Interop matrix between current GnuTLS and legacy `/usr/local/OLDGNUTLS` binaries in both client and server modes.
- **Important symbols/config:** `LDPATH`, `run_client_suite`, `run_server_suite`, priority strings spanning TLS1.0/1.2 + RSA/DHE + long-record cases.
- **Dependencies:** External old GnuTLS install tree, `common.sh`, fixtures from `testcompat-common`.
- **Integration role:** Backward compatibility regression coverage.
- **Risks/study notes:** Highly environment-specific (hardcoded paths), old protocol/cipher focus, skips on missing deps.

### `sources/security/gnutls/tests/suite/testcompat-openssl-tls13-cli.sh`
- **Purpose:** Tests `gnutls-cli` interoperability against OpenSSL `s_server` for TLS 1.3 features.
- **Important symbols/config:** Cipher/group loops, HRR, rekey, PSK/DHE-PSK, client cert variants, resumption, keying material export.
- **Dependencies:** OpenSSL CLI tools, expect-like shell features, common helpers, test cert material.
- **Integration role:** Broad client-side TLS1.3 interop and feature regression against OpenSSL.
- **Risks/study notes:** Long-running and brittle; some early-data tests explicitly disabled; behavior depends on OpenSSL version/capabilities.

### `sources/security/gnutls/tests/suite/testcompat-openssl-tls13-serv.sh`
- **Purpose:** Tests `gnutls-serv` interoperability against OpenSSL `s_client` for TLS 1.3 server behavior.
- **Important symbols/config:** Cipher/group loops, HRR, key update (`expect`), PHA (`-enable_pha`), cert-type coverage, PSK, resumption + early data.
- **Dependencies:** OpenSSL, `expect`, common helpers, shared cert fixtures.
- **Integration role:** Server-side complement to CLI script; validates advanced TLS1.3 behaviors from OpenSSL client perspective.
- **Risks/study notes:** Relies on parsing `s_client` stderr/stdout for `:error:` and `Reused, TLSv1.3`; fragile across OpenSSL output changes.

### `sources/security/gnutls/tests/suite/testcompat-polarssl-serv-common.sh`
- **Purpose:** Core compatibility test battery for `gnutls-serv` against PolarSSL/mbedTLS client binary.
- **Important symbols/config:** Auto-detects `polarssl_ssl_client2`/`mbedtls_ssl_client2`, many TLS1.0/TLS1.2 suite checks across key exchange families and curves, optional `%` modifiers via `ADD`.
- **Dependencies:** PolarSSL/mbedTLS client tool, GnuTLS server binary, shared common scripts/fixtures.
- **Integration role:** Legacy interop coverage, including PSK and ECC combinations.
- **Risks/study notes:** Very long scripted matrix; depends on old client behavior and binary locations; includes commented-out DSS paths.

### `sources/security/gnutls/tests/suite/testcompat-polarssl-serv-compat.sh`
- **Purpose:** Wrapper running PolarSSL server-compat suite under `:%COMPAT` priorities with frozen date.
- **Important symbols/config:** `FAKETIME "2012-09-02" timeout 1800 ...common.sh ":%COMPAT"`.
- **Dependencies:** `datefudge/faketime`, `/proc/cpuinfo`, base common script.
- **Integration role:** Reproducibility layer for compatibility-mode interop.
- **Risks/study notes:** Skips on FIPS mode, missing faketime, or known problematic VIA CPUs.

### `sources/security/gnutls/tests/suite/testcompat-polarssl-serv-no-etm.sh`
- **Purpose:** Wrapper running PolarSSL suite with `:%NO_ETM` modifier.
- **Important symbols/config:** Same gating as compat wrapper; passes no-ETM policy tweak.
- **Dependencies:** Same as above.
- **Integration role:** Explicitly validates behavior when Encrypt-then-MAC extension is disabled.
- **Risks/study notes:** Same environment fragility and timeout-based skip semantics.

### `sources/security/gnutls/tests/suite/testcompat-polarssl-serv.sh`
- **Purpose:** Default wrapper running PolarSSL common suite without extra priority modifiers.
- **Important symbols/config:** Uses frozen date and 1800s timeout.
- **Dependencies:** Same common prerequisites.
- **Integration role:** Baseline PolarSSL interop entrypoint in test list.
- **Risks/study notes:** Same skip/gating conditions as sibling wrappers.

### `sources/security/gnutls/tests/suite/testdane.sh`
- **Purpose:** Networked DANE validation smoke test against real-world HTTPS/SMTP hosts.
- **Important symbols/config:** Runs `danetool --check` with fallback `--local-dns`; requires minimum pass ratios (>=1 good HTTPS and >=50% thresholds).
- **Dependencies:** `danetool`, `nc`, external DNS/network reachability.
- **Integration role:** Real-internet integration check for DANE functionality.
- **Risks/study notes:** Explicitly acknowledged as fragile/non-deterministic; external infra changes can cause flaky outcomes.

### `sources/security/gnutls/tests/suite/testrandom.sh`
- **Purpose:** Robustness testing of `certtool` against randomly generated X.509 and ASN.1 data.
- **Important symbols/config:** Loop counts: 400 chain-verification attempts, 200 random cert parses, 200 random ASN.1 parses; accepts only expected exit codes.
- **Dependencies:** `certtool`, `x509random.pl`, `asn1random.pl`, CA fixture.
- **Integration role:** Fuzz-lite parser/validator resilience checks in shell form.
- **Risks/study notes:** Probabilistic/random inputs can produce uneven coverage; validates crash/error handling more than strict semantics.

### `sources/security/gnutls/tests/suite/testrng.sh`
- **Purpose:** Statistical sanity testing of GnuTLS RNG output via `dieharder`.
- **Important symbols/config:** Chooses dieharder test IDs by version, generates large samples (`100000000` bytes), asserts non-repetition on small samples, includes negative control (`/dev/zero` should fail).
- **Dependencies:** `dieharder`, local `./rng`, coreutils (`cmp`, `dd`, `wc`).
- **Integration role:** Ensures RNG API output quality is not obviously broken.
- **Risks/study notes:** Computationally heavy; dieharder output parsing/version-specific behavior can be brittle.

### `sources/security/gnutls/tests/suite/x509random.pl`
- **Purpose:** Generates syntactically plausible but mostly random X.509 certificates (optionally with injected ASN.1 byte corruption).
- **Important symbols/config:** ASN.1 emitters, OID table (`rsaEncryption`, `sha1WithRSAEncryption`, common X.509 extensions), `maybe()` random optional fields, `$do_inject` toggled by CLI arg.
- **Dependencies:** Perl core only.
- **Integration role:** Input generator for certificate parser/verification robustness tests (`testrandom.sh`).
- **Risks/study notes:** Produces structurally valid wrappers with semantically invalid crypto material by design; good for parser hardening, not cert-chain semantics.

