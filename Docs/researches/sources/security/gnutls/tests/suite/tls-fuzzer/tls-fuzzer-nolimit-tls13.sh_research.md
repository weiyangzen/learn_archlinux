# Research: sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-nolimit-tls13.sh

Source group: `group-026739-d95a11561bf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/suite/tls-fuzzer/gnutls-alpn.json`
- **Purpose:** TLS-fuzzer manifest focused on ALPN negotiation behavior, especially malformed extension lengths and ALPN changes on resumption.
- **Important symbols/config:** Uses placeholders `@SERVER@`, `@PORT@`, `@PRIORITY@`; server enables `--alpn=http/1.1`, `--alpn=http/2`, and `--alpn-fatal`.
- **Dependencies:** `gnutls-serv` test cert/key files and tlsfuzzer script `test-alpn-negotiation.py`.
- **Integration role:** Consumed by `tls-fuzzer-alpn.sh` (template substitution), then executed through common harness.
- **Risks/known gaps:** Comments document accepted deviations (`do not fail when ALPN name changes on resumption`, partial object parsing); expected-failure cases are encoded via `-x/-X`.
- **Study notes:** Good map of policy-vs-implementation mismatches for ALPN error handling.

### `sources/security/gnutls/tests/suite/tls-fuzzer/gnutls-cert.json`
- **Purpose:** Certificate and CertificateVerify robustness matrix across TLS 1.2/1.3, RSA/ECDSA/RSA-PSS/ML-DSA-adjacent expectations.
- **Important symbols/config:** Two server blocks (general priority and forced `NORMAL:+VERS-TLS1.2`); heavy use of per-test excludes (`-e`) and expected mismatches (`-x/-X`).
- **Dependencies:** Multiple client/server keypairs (`clientX509`, `serverEC`, `clientRSAPSS`, etc.), tlsfuzzer certificate scripts, `PYTHONPATH="."`.
- **Integration role:** Main cert-behavior compatibility manifest for `tls-fuzzer-cert.sh`.
- **Risks/known gaps:** Explicit toolchain drift notes (`tlsfuzzer does not expect ML-DSA`, `doesn't know ed25519`), alert-code mismatches, unsupported curves/hashes.
- **Study notes:** Dense reference for signature-algorithm interoperability and “expected nonconformance” documentation style.

### `sources/security/gnutls/tests/suite/tls-fuzzer/gnutls-nocert-ssl3.json`
- **Purpose:** SSL 3.0 specific no-client-cert fuzz coverage split from broader nocert suite.
- **Important symbols/config:** Server disables tickets, includes both RSA and ECC cert pairs, priority injected externally.
- **Dependencies:** SSLv3-focused tlsfuzzer scripts (`padding`, export cipher behavior, compatibility, DHE/ECDHE padding cases).
- **Integration role:** Isolates legacy protocol behavior from modern-profile runs.
- **Risks/known gaps:** Comments note deliberate divergences (accepting zero-filled padding, negotiating AES in SSL3 context).
- **Study notes:** Useful for legacy hardening decisions and compatibility debt tracking.

### `sources/security/gnutls/tests/suite/tls-fuzzer/gnutls-nocert-tls13.json`
- **Purpose:** Large TLS 1.3 no-client-cert fuzz suite covering handshake flow, HRR, key share/groups, alerts, tickets, signatures, padding, and resumption.
- **Important symbols/config:** Multi-cert server identity set (RSA, RSA-PSS, EC P-256/384/521), `--httpdata=../http.dat`, many per-test expected exceptions.
- **Dependencies:** Broad tlsfuzzer TLS 1.3 script set; cert/key corpus; priority from shell wrapper.
- **Integration role:** Primary TLS 1.3 conformance/stability regression surface for server-side behavior.
- **Risks/known gaps:** Documented known issues (#617, #632, #1788, #1789), race with early NST, unsupported brainpool, duplicate-entry handling weaknesses, timeout sensitivity.
- **Study notes:** High-signal source for current protocol edge-case posture and intentionally tolerated failures.

### `sources/security/gnutls/tests/suite/tls-fuzzer/gnutls-nocert.json`
- **Purpose:** Broad no-client-cert regression suite spanning pre-TLS1.3 + mixed-version behaviors (extensions, key exchange, malformed records/messages, resumption, SSLv2/v3 interactions).
- **Important symbols/config:** Huge test matrix; `--noticket`; multiple cert chains; many comments encode expected behavior deltas.
- **Dependencies:** Extensive tlsfuzzer corpus, HTTP data file, many test cert/key artifacts, substituted priority string.
- **Integration role:** Baseline “wide-net” server robustness suite; complements TLS1.3-only and SSL3-only manifests.
- **Risks/known gaps:** Known unsupported/interleaving behaviors, size-limit edge failures, duplicate sigalg handling weakness, OCSP infra dependency, SSLv3 split-outs.
- **Study notes:** Central index of historical/security regression scenarios and issue references (e.g., #771, #1247, #1609).

### `sources/security/gnutls/tests/suite/tls-fuzzer/gnutls-nolimit-tls13.json`
- **Purpose:** Focused TLS 1.3+record-size-limit behavior under relaxed record constraints.
- **Important symbols/config:** Single `test-record-size-limit.py` entry; many scenario toggles with expected exceptions for HRR extension changes and PRF interaction.
- **Dependencies:** Requires server built with `%ALLOW_SMALL_RECORDS` via wrapper priority.
- **Integration role:** Targeted variant validating behavior when small-record limits are intentionally loosened.
- **Risks/known gaps:** Comments state unsupported “changed extension after HRR”; explicit expected mismatches.
- **Study notes:** Pair with normal-limit manifests to isolate effects of record-size policy.

### `sources/security/gnutls/tests/suite/tls-fuzzer/gnutls-nolimit.json`
- **Purpose:** Non-TLS1.3-only record-size-limit regression suite under small-record allowance.
- **Important symbols/config:** Single large `test-record-size-limit.py` config; includes TLS1.3 checks plus expected TLS1.0 discrepancies.
- **Dependencies:** `%ALLOW_SMALL_RECORDS` priority and HTTP payload service.
- **Integration role:** Differential test profile against default nocert record-size behavior.
- **Risks/known gaps:** Encoded expectation mismatches for TLS1.0 sizing and HRR extension mutation handling.
- **Study notes:** Good for policy boundary testing and validating compatibility of old-version behavior under modified limits.

### `sources/security/gnutls/tests/suite/tls-fuzzer/gnutls-psk.json`
- **Purpose:** PSK handshake coverage for TLS 1.3 `psk_ke` and `psk_dhe_ke`.
- **Important symbols/config:** Placeholders `@PSKFILE@`, `@PSKKEY@`, `@PSKID@`; server uses `--pskpasswd`.
- **Dependencies:** Generated PSK file from wrapper, tlsfuzzer PSK scripts.
- **Integration role:** Separate authentication-mode test lane independent of X.509 flows.
- **Risks/known gaps:** Minimal matrix (two tests), so limited negative/fuzz breadth.
- **Study notes:** Clean starting point for expanding PSK corner cases.

### `sources/security/gnutls/tests/suite/tls-fuzzer/http.dat`
- **Purpose:** Static application payload served by `gnutls-serv --httpdata`.
- **Important symbols/config:** Plain “99 bottles of beer” text block.
- **Dependencies:** Referenced by nocert/tls13/nolimit manifests using `--httpdata=../http.dat`.
- **Integration role:** Deterministic app-data body for record-size and data-path validations.
- **Risks/known gaps:** Content is small and predictable; not suited for high-entropy payload path testing.
- **Study notes:** Serves as stable fixture for protocol-layer assertions, not content testing.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-alpn.sh`
- **Purpose:** Wrapper that prepares ALPN manifest with runtime substitutions and compatibility fallback priority.
- **Important symbols/config:** `tls_fuzzer_prepare()` builds priority, probes with `gnutls-cli --list`, falls back if `-CURVE-SECP192R1` unsupported.
- **Dependencies:** `CLI`, `SERV`, `PORT`, `TMPFILE` from common script; template `../gnutls-alpn.json`.
- **Integration role:** Entry-point script for ALPN fuzz job.
- **Risks/known gaps:** Priority-string compatibility handled heuristically; could mask feature drift across builds.
- **Study notes:** Pattern reused by several wrappers: detect-supported-priority then `sed` template expansion.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-cert.sh`
- **Purpose:** Wrapper for certificate-focused manifest generation.
- **Important symbols/config:** Similar priority probe/fallback logic to ALPN script; outputs from `../gnutls-cert.json`.
- **Dependencies:** Shared common harness and local gnutls binaries.
- **Integration role:** Cert-specific fuzz pipeline launcher.
- **Risks/known gaps:** Same dynamic-priority fragility and dependence on local algorithm availability.
- **Study notes:** Shows intentional inclusion of legacy algorithms for broad interoperability testing.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-common.sh`
- **Purpose:** Core execution harness used by all tls-fuzzer wrapper scripts.
- **Important symbols/config:** Defines `CLI`, `SERV`, temp files, sources `../scripts/common.sh`, allocates port via `GETPORT`, runs `tests/scripts_retention.py ${TMPFILE} ${SERV} 821`.
- **Dependencies:** Built binaries, Python interpreter, tlsfuzzer checkout (`tls-fuzzer/tlsfuzzer`), helper functions (`wait_for_free_port`).
- **Integration role:** Central orchestrator: environment checks, skip logic (`exit 77`), execution, cleanup, and exit propagation.
- **Risks/known gaps:** Hardcoded retention parameter `821`; skips in FIPS mode; test availability tied to in-tree tlsfuzzer clone.
- **Study notes:** Most critical control point for diagnosing failures unrelated to a specific JSON manifest.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-nocert-ssl3.sh`
- **Purpose:** Wrapper for SSL3 no-cert manifest.
- **Important symbols/config:** Sets strict SSL3-only priority (`-VERS-ALL:+VERS-SSL3.0`) and expands `gnutls-nocert-ssl3.json`.
- **Dependencies:** Common harness variables and server binary.
- **Integration role:** Dedicated legacy-protocol test entrypoint.
- **Risks/known gaps:** Intentionally legacy; results may vary with SSL3 build/runtime support policies.
- **Study notes:** Keeps SSL3 behaviors isolated from broader nocert job noise.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-nocert-tls13.sh`
- **Purpose:** Wrapper for TLS1.3-centric nocert suite.
- **Important symbols/config:** Pre-check rejects FIPS mode; priority enables TLS1.3/1.2/1.1 and CCM suites; generates from `gnutls-nocert-tls13.json`.
- **Dependencies:** Common harness + tlsfuzzer tests.
- **Integration role:** Main launcher for TLS1.3 server behavior fuzzing.
- **Risks/known gaps:** Explicit FIPS incompatibility; algorithm/cipher availability can alter coverage.
- **Study notes:** Clean separation of TLS1.3 workload from mixed-version nocert job.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-nocert.sh`
- **Purpose:** Wrapper for broad mixed-version nocert manifest.
- **Important symbols/config:** FIPS skip; builds expansive priority with legacy ciphers/signatures and full version set including SSL3; fallback if curve token unsupported.
- **Dependencies:** Common harness and `gnutls-nocert.json`.
- **Integration role:** Highest-coverage default nocert launcher.
- **Risks/known gaps:** Heavy reliance on legacy/optional algorithms; environmental capability differences can affect test semantics.
- **Study notes:** Best script to inspect first when nocert matrix behavior changes across platforms.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-nolimit-tls13.sh`
- **Purpose:** Wrapper for TLS1.3 no-limit record-size profile.
- **Important symbols/config:** Priority includes `%ALLOW_SMALL_RECORDS`, TLS1.3/1.2/1.1 only; template `gnutls-nolimit-tls13.json`.
- **Dependencies:** Common harness plus server support for small-record modifier.
- **Integration role:** Specialized launcher for relaxed-record-limit TLS1.3 checks.
- **Risks/known gaps:** Coverage narrow (single test file); sensitive to priority keyword support.
- **Study notes:** Useful A/B harness against standard TLS1.3 nocert run.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-nolimit.sh`
- **Purpose:** Wrapper for mixed-version no-limit record-size tests.
- **Important symbols/config:** Includes `%ALLOW_SMALL_RECORDS`, broad legacy-inclusive priority, fallback without `-CURVE-SECP192R1`.
- **Dependencies:** Common harness and `gnutls-nolimit.json`.
- **Integration role:** Mixed-version counterpart to `tls-fuzzer-nolimit-tls13.sh`.
- **Risks/known gaps:** Same environment/priority compatibility caveats as other wrappers.
- **Study notes:** Encodes how record-size policy experiments are integrated without changing core harness.

### `sources/security/gnutls/tests/suite/tls-fuzzer/tls-fuzzer-psk.sh`
- **Purpose:** Wrapper generating PSK manifest and runtime PSK credential file.
- **Important symbols/config:** Priority disables non-PSK KX and enables `DHE-PSK`, `ECDHE-PSK`, `PSK`; hardcoded `PSKKEY` and `PSKID`; writes `${PSKFILE}`.
- **Dependencies:** Common harness, `gnutls-psk.json`, server `--pskpasswd` support.
- **Integration role:** Entrypoint for PSK authentication fuzz path.
- **Risks/known gaps:** Static test secret is fine for CI but not reusable outside test context; small scenario set.
- **Study notes:** Demonstrates manifest templating plus auxiliary file generation pattern (not just JSON substitution).

