# Research: sources/security/gnupg/tests/tpm2dtests/longpassphrase.scm

Source group: `group-026508-2cccbd4f252e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/tests/tpm2dtests/Makefile.am`
- **Purpose**: Defines how TPM2 daemon tests are discovered, gated, and executed in Automake.
- **Important symbols/config**:
  - `required_pgms`: built binaries required before tests.
  - `TESTS_ENVIRONMENT`: exports runtime env (`GNUPG_BUILD_ROOT`, `TPMSERVER`, `SWTPM`, `GPGSCM_PATH`, etc.).
  - `XTESTS`: canonical test list (`rsa.scm`, `ecc.scm`, `longpassphrase.scm`, `unimportable.scm`).
  - `check: xcheck`: bypasses Automake default `TESTS` flow; custom launcher via `run-tests.scm`.
  - `tpm_server_found`: hard-fails if no software TPM unless `FORCE=1`.
- **Dependencies**: `gpg`, `gpg-agent`, `gpg-connect-agent`, `gpgscm`, fake pinentry, optional swtpm/tpm_server tooling.
- **Integration role**: Top-level orchestration glue between build artifacts and Scheme-based TPM tests.
- **Risks**:
  - Custom `check` hack may be fragile across Automake behavior changes.
  - Environment-driven gating can produce false negatives if TPM vars misconfigured.
- **Study notes**: `XTESTS` is the authoritative source consumed by test loaders; keep it in sync with actual scripts.

## `sources/security/gnupg/tests/tpm2dtests/all-tests.scm`
- **Purpose**: Builds the complete test matrix from `Makefile` entries.
- **Important symbols/config**:
  - Loads `makefile.scm` parser and extracts `XTESTS`.
  - `setup`, `setup-use-keyboxd`, `setup-use-keyring`: cached setup variants.
  - `*run-all-tests*` triggers extra passes (`keyboxd`, legacy keyring) beyond “standards”.
- **Dependencies**: gpgscm test framework (`test::scm`, `make-environment-cache`), parsed Makefile.
- **Integration role**: Converts static test names into executable test objects for runner infrastructure.
- **Risks**:
  - Implicit dependency on exact Makefile variable naming (`XTESTS`).
  - Variant behavior depends on global `*run-all-tests*`.
- **Study notes**: Good entry point to understand multi-backend coverage strategy (standard/keyboxd/keyring).

## `sources/security/gnupg/tests/tpm2dtests/defs.scm`
- **Purpose**: Core shared test utility layer for TPM2 tests (env setup, tool resolution, key ops, assertions).
- **Important symbols/config**:
  - Tool map and resolution: `tools`, `tool-hardcoded`, `tool`.
  - GPG config wrappers: `gpg-conf`, `gpg-config`, percent encode/decode helpers.
  - Environment control: `GNUPGHOME`, `GPG_AGENT_INFO`, `TPM_INTERFACE_TYPE=socsim` when software TPM exists.
  - Test lifecycle: `create-gpghome`, `setup-environment`, `start-agent`, `stop-agent`, `start-tpm`.
  - TPM workflows: `keytotpm`, `quick-gen`, `quick-add`, `test-tpm`, `check-sig`, `check-encrypt`.
- **Dependencies**: gpgscm runtime primitives, GnuPG tools (`gpg`, `gpgconf`, `gpg-agent`, `gpgtar`, `gpg-connect-agent`), `start_sw_tpm.sh`.
- **Integration role**: Shared foundation imported by all scenario scripts and setup helpers.
- **Risks**:
  - Uses global mutable env/state; easy for tests to interfere if run unexpectedly in shared dirs.
  - `start-tpm`/kill logic assumes PID handling from script output is reliable.
  - Passphrase expectations rely on `fake-pinentry` behavior via `PINENTRY_USER_DATA`.
- **Study notes**: Most important file for behavior; read this first when diagnosing any TPM test failure.

## `sources/security/gnupg/tests/tpm2dtests/ecc.scm`
- **Purpose**: Validates TPM-backed ECC key generation/sign/encrypt flows.
- **Important symbols/config**:
  - `key-list`: constrained to `"nistp256"`, `"nistp384"`.
  - Sets `PINENTRY_USER_DATA` to deterministic passphrase.
  - Runs `test-tpm` per algo.
- **Dependencies**: `defs.scm` helpers, swtpm capability for selected curves.
- **Integration role**: Coverage for ECC TPM paths distinct from RSA.
- **Risks**:
  - Curve list tightly coupled to swtpm support; environment/version drift may break expectations.
- **Study notes**: Minimal script; behavior is mostly inherited from `test-tpm` in `defs.scm`.

## `sources/security/gnupg/tests/tpm2dtests/longpassphrase.scm`
- **Purpose**: Tests long-passphrase handling/truncation semantics for TPM-protected keys.
- **Important symbols/config**:
  - Generates ECC key with passphrase longer than TPM name-alg limit.
  - Re-signs with alternate long passphrase expected to still work.
  - Boundary test at 32 chars, then 31-char negative check expecting `"Bad passphrase"`.
- **Dependencies**: `defs.scm`, `fake-pinentry` passphrase injection.
- **Integration role**: Regression guard for TPM passphrase truncation/validation behavior.
- **Risks**:
  - Error-string match (`"Bad passphrase"`) may be locale/version sensitive.
  - Assumes SHA-256 name-alg 32-byte limit in current TPM path.
- **Study notes**: Valuable for subtle auth edge cases; check alongside pinentry and TPM name-alg logic.

## `sources/security/gnupg/tests/tpm2dtests/rsa.scm`
- **Purpose**: Smoke test for TPM-backed RSA (`rsa2048`) end-to-end workflow.
- **Important symbols/config**:
  - Sets fixed passphrase via `PINENTRY_USER_DATA`.
  - Calls `test-tpm` once with RSA identity.
- **Dependencies**: `defs.scm`.
- **Integration role**: Baseline RSA path counterpart to ECC test.
- **Risks**: Narrow coverage (single key size/algorithm variant).
- **Study notes**: Fast sanity check; useful as first reproducer when TPM test suite fails.

## `sources/security/gnupg/tests/tpm2dtests/run-tests.scm`
- **Purpose**: Suite entrypoint used by `xcheck` to run selected/all TPM test scripts.
- **Important symbols/config**:
  - Validates `abs_top_srcdir`.
  - Sets `objdir` to current working directory.
  - If no explicit test args: `load-tests "tests" "tpm2dtests"`.
  - If tests provided: wraps each via `test::scm` and passes `"--use-keyring"`.
- **Dependencies**: gpgscm runner APIs (`run-tests`, `load-tests`, `test::scm`), `setup.scm`.
- **Integration role**: Command-line dispatch layer between Makefile invocation and per-test scripts.
- **Risks**:
  - Explicit-test path always adds `--use-keyring`, which may differ from default matrix behavior.
- **Study notes**: Important for understanding why ad-hoc `TESTS=...` runs can differ from full suite runs.

## `sources/security/gnupg/tests/tpm2dtests/setup.scm`
- **Purpose**: Creates a prebuilt test-home tarball (`--create-tarball`) with initialized config.
- **Important symbols/config**:
  - Strict arg contract: `--create-tarball <file> [--use-keyring]`.
  - Optional verbose tool path logging.
  - Lifecycle: `create-gpghome` -> `start-agent` -> `stop-agent` -> `gpgtar --create`.
- **Dependencies**: `defs.scm`, `gpgtar`.
- **Integration role**: Reusable environment bootstrap artifact producer for tests needing seeded homes.
- **Risks**:
  - Hard failure on arg mismatch; easy to misuse manually.
  - Tarball content depends on current working directory state.
- **Study notes**: Not a normal test case; it is infrastructure for environment caching.

## `sources/security/gnupg/tests/tpm2dtests/shell.scm`
- **Purpose**: Interactive debug shell inside a fully prepared TPM test environment.
- **Important symbols/config**:
  - Runs `setup-environment`.
  - Optionally removes `batch` from `gpg.conf` for interactive use.
  - Prepends tool directories to `PATH`; enters `interactive-shell`.
- **Dependencies**: `defs.scm`, user terminal interaction.
- **Integration role**: Manual diagnosis/experimentation aid, not CI-style automated assertion test.
- **Risks**:
  - Interactive mode can introduce nondeterministic side effects.
  - Depends on operator choices (e.g., config mutation prompt).
- **Study notes**: Useful for reproducing CI failures locally with same generated configs/tools.

## `sources/security/gnupg/tests/tpm2dtests/start_sw_tpm.sh`
- **Purpose**: Starts software TPM backend and prints PID for cleanup.
- **Important symbols/config**:
  - If `SWTPM` executable exists: launches `swtpm socket` on ports `2321/2322`, state in cwd.
  - Else fallback: launches `${TPMSERVER}`, retries `tsspowerup` up to 10s, runs `${TSSSTARTUP}`.
  - Cleans previous TPM state files first.
- **Dependencies**: `SWTPM` or `TPMSERVER`, plus `tsspowerup`/`TSSSTARTUP` in fallback mode.
- **Integration role**: External process bootstrap consumed by `defs.scm:start-tpm`.
- **Risks**:
  - Fixed ports may conflict with other local services.
  - Fallback path assumes legacy TPM tools are installed and behaving.
- **Study notes**: PID output contract is critical because Scheme teardown uses it for `/bin/kill`.

## `sources/security/gnupg/tests/tpm2dtests/unimportable.scm`
- **Purpose**: Ensures unsupported keys cannot be migrated into TPM (`keytotpm` should fail).
- **Important symbols/config**:
  - Tests two representative algos: `ed25519`, `rsa4096`.
  - Generates key, runs interactive `--edit-key ... keytotpm`, expects nonzero return.
- **Dependencies**: `defs.scm`, TPM backend restrictions, gpg edit-key behavior.
- **Integration role**: Negative-path validation for TPM import constraints.
- **Risks**:
  - Script currently doesn’t assert specific failure reason; only nonzero exit.
  - Name formatting (`algo "<ecc" algo "@example.com>"`) is unusual but functional.
- **Study notes**: Complements positive `rsa/ecc` tests by validating policy rejection paths.

