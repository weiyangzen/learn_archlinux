# Research: sources/virtualization-containers/containerd/script/test/cri-integration.sh

Source group: `group-028627-5abb2a246bff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/script/test/cri-integration.sh`

**Purpose**
- Entry-point wrapper to run `cri-integration.test` against a test containerd instance.
- Handles setup/teardown via `utils.sh`, passes runtime/test filters, and surfaces logs on failure.

**Important symbols / configuration**
- `FOCUS`: forwarded to `--test.run` to focus specific Go tests.
- `REPORT_DIR`: OS-specific default (`/tmp/test-integration` vs `C:/Windows/Temp/test-integration`).
- `RUNTIME`: passed as `--runtime-handler`.
- `RUNC_FLAVOR`, `TEST_IMAGE_LIST`, `GITHUB_WORKSPACE`: optional behavior toggles.
- `trap test_teardown EXIT`: guarantees cleanup.

**Dependencies**
- Strong dependency on `script/test/utils.sh` (`test_setup`, `test_teardown`, env like `IS_WINDOWS`, `CONTAINERD_SOCK`, `CONTAINERD_BIN`, `EXE_SUFFIX`, `sudo`).
- Requires built binaries in `bin/` (`containerd`, `cri-integration.test`).
- Uses GitHub Actions annotation grouping syntax when in CI.

**Integration role**
- Orchestrates CRI integration tests after spinning up test containerd; collects logs and exports them for CI diagnostics.

**Risks**
- Uses runtime-built shell command string (`CMD`) and executes it unquoted; spaces/special chars in paths/env could break invocation.
- The trailing literal `"@"` argument appears unusual; if intended to forward CLI args, this should typically be `"$@"`.
- On failure path, only `containerd.log` is surfaced; other artifacts may be missed.

**Study notes**
- This script is thin by design; most behavior complexity is centralized in `utils.sh`.
- Good file to read together with CI workflow definitions to understand env contract.

---

### `sources/virtualization-containers/containerd/script/test/test2annotation.jq`

**Purpose**
- Transforms `go tool test2json` stream into GitHub Actions `::error ...::...` annotations for failed tests.

**Important symbols / configuration**
- `group_tests`: groups events by `Package.Test`.
- `only_failed`: keeps only groups containing at least one `Action=="fail"`.
- `filter_test_item`: strips noisy harness lines (`=== RUN/PAUSE/CONT`, `--- FAIL:`).
- `capture_fail_details`: extracts `*_test.go:<line>` for file/line annotation.
- `merge_output`: concatenates output per failing test and carries best available file/line details.
- `to_error`: emits final annotation lines with encoded newlines (`%0A`).

**Dependencies**
- Requires `jq` with regex/capture support.
- Assumes input format matches Go `test2json` fields (`Package`, `Test`, `Action`, `Output`).
- Assumes package prefix `github.com/containerd/containerd/` for path derivation.

**Integration role**
- CI post-processing utility that upgrades raw test logs into navigable inline GitHub error annotations.

**Risks**
- `capture_fail_details` regex only matches `\w+_test.go`; paths with slashes/dashes or non-`_test.go` sources lose file/line mapping.
- Hard-coded package prefix means forks/renamed module paths may produce empty or wrong file path in annotations.
- Concatenation includes all non-filtered output; very noisy failures may generate large annotation payloads.

**Study notes**
- The grouping/filtering pipeline is clean and composable; easiest extension point is regex/path extraction logic.
- Useful pattern for other Go repos using test2json + GitHub Actions.

---

### `sources/virtualization-containers/containerd/script/test/test2annotation.sh`

**Purpose**
- Minimal shell wrapper to execute `test2annotation.jq` with `jq -s -r -f`.

**Important symbols / configuration**
- `f=$(dirname $0)/test2annotation.jq`: resolves sibling jq script.
- `exec jq -f "${f}" -s -r $@`: replaces shell process with jq.

**Dependencies**
- Requires `jq` in `PATH`.
- Depends on `test2annotation.jq` being colocated.

**Integration role**
- Convenience launcher for CI/scripts so callers use a shell script instead of invoking jq filter details directly.

**Risks**
- Uses unquoted `$@` (word-splitting risk); `"$@"` is safer for arbitrary arguments.
- No validation/error messaging if jq or filter file is missing.

**Study notes**
- Very small adapter; behavior/security characteristics are almost entirely inherited from jq invocation style.

---

### `sources/virtualization-containers/containerd/script/test/utils.sh`

**Purpose**
- Shared test harness for containerd integration scripts: OS detection, dynamic config generation, containerd lifecycle, readiness checks, and teardown.

**Important symbols / configuration**
- Platform/runtime toggles: `IS_WINDOWS`, `USE_HYPERV`, `RESTART_WAIT_PERIOD`.
- Config controls: `CONTAINERD_CONFIG_DIR`, `CONTAINERD_CONFIG_FILE`, `CONTAINERD_RUNTIME`, `CGROUP_DRIVER`.
- Test instance isolation: `CONTAINERD_TEST_SUFFIX`, `CONTAINERD_ROOT`, `CONTAINERD_STATE`, `CONTAINERD_SOCK`, `TRIMMED_CONTAINERD_SOCK`.
- Runtime/tooling: `CONTAINERD_BIN`, `EXE_SUFFIX`, `sudo`, `FAILPOINT_*`.
- Core functions: `run_containerd`, `test_setup`, `test_teardown`, `run_ctr`, `run_crictl`, `keepalive`, `readiness_check`.

**Dependencies**
- External binaries: `containerd`, `ctr`, `crictl`, `sudo` (optional), Linux tools (`truncate`, `ps`, `pkill`, `tee`), Windows tools (`cygpath.exe`, `cmd.exe`, `sc.exe`, `icacls.exe`), optional `sestatus`.
- Expects built artifacts in `${PWD}/bin`.
- Relies on bash behavior (dynamic scoping of `local` vars used by called functions).

**Integration role**
- Backbone for test scripts: normalizes Linux/Windows startup semantics and writes deterministic CRI-related config for reproducible integration runs.

**Risks**
- Heavy use of generated temp config in shared dirs (`/tmp`, Windows temp) can collide across concurrent runs.
- `keepalive` restarts containerd indefinitely after crashes; can mask root-cause timing unless logs are carefully inspected.
- Bash dynamic scoping dependency (`report_dir`, `crictl_path` visibility inside called functions) is subtle and brittle for maintainers.
- SELinux and overlayfs branches are conditional; behavior differs significantly by host capabilities, affecting reproducibility.

**Study notes**
- Key file for understanding test environment behavior; read first before debugging integration flakiness.
- Cross-platform logic is explicit but dense; mapping each env var to final containerd CLI flags is useful for troubleshooting.


