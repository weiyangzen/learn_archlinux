# Research: sources/security/openssl/test/recipes/95-test_external_tlsfuzzer_data/tls-fuzzer-cert.sh

Source group: `group-027218-bddcf66987e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/95-test_external_tlsfuzzer_data/cert.json.in`

**Purpose**
Template manifest (JSON) for TLSFuzzer-driven OpenSSL server/client-certificate scenarios. `@SERVER@` and `@PORT@` are substituted at runtime.

**Important symbols/config**
- Top-level array of scenario objects with:
  - `server_command`: OpenSSL `s_server` invocation.
  - `environment`: always sets `PYTHONPATH=.`
  - `server_hostname`, `server_port`
  - `tests`: Python test script + args.
- Scenario 1 enforces client auth (`-verify 1`, `-CAfile tests/clientX509Cert.pem`) and runs TLS 1.3 certificate-verify tests with a long explicit signature algorithm list.
- Scenario 2 also enforces client auth, adds `-client_sigalgs RSA+SHA384:...` as a workaround (comment references OpenSSL issue `#25277`), runs malformed certificate-verify test.
- Scenario 3 runs broader conversation/invalid ClientHello tests without client-auth requirement.

**Dependencies**
- OpenSSL app binary (injected as `@SERVER@`).
- TLSFuzzer test scripts referenced by name.
- PEM material under `tests/` (keys/certs).
- Runtime substitution step from wrapper script.

**Integration role**
Consumed by `tests/scripts_retention.py` via generated temp JSON, driving server startup + per-test client runs.

**Risks**
- Hardcoded signature/cipher values can drift vs supported algorithms.
- Relative paths assume execution from expected TLSFuzzer directory layout.
- Port substitution relies on single shared port; collision risk.
- Workaround-specific config may become stale when upstream behavior changes.

**Study notes**
- Numeric tokens in `-s` list (e.g., `9+5`) are TLSFuzzer-specific encoding; verify mapping in TLSFuzzer docs when interpreting failures.

---

## FILE: `sources/security/openssl/test/recipes/95-test_external_tlsfuzzer_data/tls-fuzzer-cert.sh`

**Purpose**
Recipe-specific wrapper: defines `tls_fuzzer_prepare()` for certificate-focused test data generation, then delegates execution to shared harness.

**Important symbols/config**
- `tls_fuzzer_prepare()` runs:
  - `sed` replacements for `@SERVER@`, `@PORT@`, `@PRIORITY@`
  - input: `${TESTDATADIR}/cert.json.in`
  - output: `${TMPFILE}`
- Sources shared script: `. "${TESTDATADIR}/tlsfuzzer.sh"`.

**Dependencies**
- Environment variables set by test framework/shared harness: `TESTDATADIR`, `SERV`, `PORT`, `PRIORITY`, `TMPFILE`.
- `sed`, bash.

**Integration role**
Injects cert-specific manifest preparation into the generic TLSFuzzer execution flow (function is called by `tlsfuzzer.sh`).

**Risks**
- Contract is implicit: shared harness must call `tls_fuzzer_prepare`.
- `@PRIORITY@` replacement currently appears unused in this template (possible dead substitution).
- Unquoted variable expansions in `sed` expression can be fragile with unusual values.

**Study notes**
- This file is intentionally thin; behavior is mostly controlled by shared `tlsfuzzer.sh` and `cert.json.in`.

---

## FILE: `sources/security/openssl/test/recipes/95-test_external_tlsfuzzer_data/tlsfuzzer.sh`

**Purpose**
Common execution harness for OpenSSL external TLSFuzzer tests: environment setup, sanity checks, dependency symlinks, test runner invocation, cleanup.

**Important symbols/config**
- `set -e`, `set -x`: fail-fast + command tracing.
- Normalizes `SRCTOP`, `BLDTOP`; aborts if out-of-tree (`SRCTOP != BLDTOP`).
- Exports runtime env:
  - `PATH` includes `${BLDTOP}/apps`
  - `LD_LIBRARY_PATH` includes build lib dir
  - `OPENSSL_ROOT_DIR=${BLDTOP}`
- Uses built OpenSSL binary for both client/server paths:
  - `CLI="${O_EXE}/openssl"`, `SERV="${O_EXE}/openssl"`
- Temp files:
  - `TMPFILE="${PWD}/tls-fuzzer.$$.tmp"`
  - `PSKFILE="${PWD}/tls-fuzzer.psk.$$.tmp"`
- Fixed defaults:
  - `PYTHON=$(which python3)`
  - `PORT=4433`
- In `${SRCTOP}/tlsfuzzer`, ensures symlinks:
  - `ecdsa -> ../python-ecdsa/src/ecdsa`
  - `tlslite -> ../tlslite-ng/tlslite`
- Calls `tls_fuzzer_prepare` (provided by recipe wrapper), then runs:
  - `PYTHONPATH=. python tests/scripts_retention.py ${TMPFILE} ${SERV} 821`
- Cleans temp files and exits with captured status.

**Dependencies**
- OpenSSL build tree structure under `apps/`, `include/`, libs.
- TLSFuzzer repo + sibling deps `python-ecdsa`, `tlslite-ng`.
- `python3`, bash coreutils, `tests/scripts_retention.py`.
- Upstream test framework variables (`SRCTOP`, `BLDTOP`, `TESTDATADIR`).

**Integration role**
Core reusable runner; recipe files (like `tls-fuzzer-cert.sh`) only supply test-data generation logic.

**Risks**
- `set -e` may terminate before `retval=$?` on runner failure, reducing intended graceful status handling.
- Hardcoded port `4433` can conflict on shared CI hosts.
- `which python3` can select unexpected interpreter/environment.
- Out-of-tree builds explicitly unsupported.
- Symlink assumptions tie to specific checkout layout.

**Study notes**
- The final numeric argument `821` to `scripts_retention.py` is opaque here; confirm meaning (timeout/retention count/etc.) in that script before tuning behavior.

