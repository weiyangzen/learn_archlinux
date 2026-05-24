# Research: sources/virtualization-containers/moby/hack/test/e2e-run.sh

Source group: `group-032688-5cd5f2229548`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/hack/test/e2e-run.sh`

**Purpose**
Runs Moby end-to-end integration binaries (`test.main`) across integration API suite directories and legacy `integration-cli`, with tightly controlled environment propagation.

**Important symbols / configuration**
- `TESTFLAGS`, `TESTDEBUG`: optional runtime controls.
- `integration_api_dirs`: derived from `TEST_INTEGRATION_DIR` or discovered under `/tests/integration`, excluding `/internal` and `/testdata`.
- `TIMEOUT`: used for integration suites (`-test.timeout=${TIMEOUT}`); legacy suite hardcodes `360m`.
- `run_test_integration*` functions: orchestrate modern + legacy suites.
- `test_env()`: runs command under `env -i` allowlist and can enable shell tracing via `TESTDEBUG`.
- Telemetry control: `HOME="$ABS_DEST/fake-HOME" go telemetry off` before test execution.

**Dependencies**
- External commands: `find`, `grep`, `go`, shell `env`.
- Test artifacts/binaries expected at:
  - `/tests/integration/*/test.main`
  - `/tests/integration-cli/test.main`
- Relies on many pre-set env vars (`DOCKER_HOST`, `DOCKER_API_VERSION`, TLS paths, graphdriver, etc.).
- Uses `ABS_DEST`, `GOPATH`, `PATH`, `TEMP`, `TEST_CLIENT_BINARY`.

**Integration role**
Acts as a CI/container harness entrypoint that standardizes execution context for e2e integration tests and prevents host env leakage (`env -i`), improving reproducibility.

**Risks**
- `TIMEOUT` is referenced under `set -u`; if unset and not provided externally, script can fail before running tests.
- Directory list uses unquoted `for dir in $integration_api_dirs`; whitespace/newline edge cases could break traversal.
- Hardcoded absolute paths (`/tests/...`) assume specific container/workspace layout.
- `env -i` allowlist omissions can cause subtle test/runtime failures when new required vars are introduced.

**Study notes**
- Compare with CI job definitions to confirm where `TIMEOUT`, `ABS_DEST`, and Docker env vars are injected.
- Validate why legacy suite still uses fixed `360m` while modern suites use configurable timeout.
- Track telemetry-off behavior relative to pinned Go toolchain versions in this repo.

---

### `sources/virtualization-containers/moby/hack/test/unit`

**Purpose**
Runs unit tests across Moby modules (`api`, `client`, root packages, and `libnetwork`) and emits coverage, JSON, and JUnit reports under `bundles/`.

**Important symbols / configuration**
- `BUILDFLAGS=(-tags 'netgo journald')`
- `TESTFLAGS+=" -test.timeout=${TIMEOUT:-5m}"`
- `TESTDIRS` default `./...`, used to scope packages.
- Module-specific package resolution:
  - `go -C ./api list -mod=readonly`
  - `go -C ./client list -mod=readonly`
- Report outputs:
  - `bundles/*-go-test-report.json`
  - `bundles/*-junit-report.xml`
  - `bundles/*-coverage.out`
- Package split:
  - `pkg_list`: non-libnetwork packages
  - `libnetwork_pkg_list`: `/libnetwork` packages
- Libnetwork special handling:
  - Sequential tests with `-p=1`
  - Skip flaky tests in main run (`-skip=TestFlaky.*`)
  - Optional flaky rerun with `--rerun-fails=4` and `-test.run 'TestFlaky.*'`
  - If explicit `-run`/`-test.run` provided, disable separate flaky rerun.
- Bridge driver prerequisite:
  - If testing `libnetwork/drivers/bridge` and `docker-proxy` missing, builds via `hack/make.sh binary-proxy install-proxy`.

**Dependencies**
- Tooling: `go`, `gotestsum`, `grep`, `type`, `hack/make.sh`.
- Assumes module layout with separate `api` and `client` go modules plus root/libnetwork packages.
- Depends on vendor/module semantics (`-mod=readonly`) to avoid accidental module mutation.

**Integration role**
Primary unit-test orchestrator for local/CI flows, unifying test execution policy, coverage/report generation, and libnetwork-specific reliability workarounds.

**Risks**
- `set -e -u -x`: strict mode can fail fast on unset or transient conditions.
- Heavy dependence on `gotestsum`; missing tool breaks workflow.
- Root package selection excludes `/integration` and `/vendor`; incorrect patterns could accidentally omit needed packages.
- Flaky-test handling is policy-sensitive; combining custom `-run` with existing flags may unintentionally bypass intended flaky rerun behavior.
- Auto-building `docker-proxy` introduces side effects during test runs.

**Study notes**
- Map produced `bundles/*` artifacts to CI collectors to ensure none are orphaned.
- Confirm whether `netgo journald` build tags are required globally or legacy defaults.
- Review libnetwork flaky tests over time; policy may need tuning if failures shift outside `TestFlaky.*`.

