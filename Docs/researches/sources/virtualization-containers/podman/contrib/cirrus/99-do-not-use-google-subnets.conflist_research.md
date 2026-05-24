# Research: sources/virtualization-containers/podman/contrib/cirrus/99-do-not-use-google-subnets.conflist

Source group: `group-034596-baaa5d224817`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/contrib/cirrus/99-do-not-use-google-subnets.conflist`
- **Purpose:** CNI bridge network config forcing subnet `10.128.0.0/9` to avoid Google Cloud subnet collisions.
- **Important symbols/config:** `cniVersion: 0.4.0`, plugin `type: bridge`, `ipam.type: host-local`, `ranges[].subnet`.
- **Dependencies:** CNI bridge + host-local IPAM plugins.
- **Integration role:** CI-side network profile used to isolate Podman/CNI networking from provider defaults.
- **Risks:** Hardcoded subnet may still conflict in non-GCP environments; old CNI schema (`0.4.0`) may need updates.
- **Study notes:** Track where this conflist is selected in CI scripts/task definitions.

### `sources/virtualization-containers/podman/contrib/cirrus/CIModes.md`
- **Purpose:** Human documentation of Cirrus CI task-mode gating and trigger logic.
- **Important symbols/config:** `only_if` policy, `CI:ALL`, `CI:NEXT`, danger-file list, source-change predicate with `changesInclude`/`changesIncludeOnly`.
- **Dependencies:** Cirrus environment vars and `.cirrus.yml` expressions.
- **Integration role:** Governance reference for CI behavior and skip semantics.
- **Risks:** Explicitly notes incompleteness and potential staleness vs current `.cirrus.yml`.
- **Study notes:** Use alongside `cirrus_yaml_test.py` to compare documented vs enforced invariants.

### `sources/virtualization-containers/podman/contrib/cirrus/check_go_changes.sh`
- **Purpose:** PR-time lint gate on Go diffs for deprecated patterns.
- **Important symbols/config:** `check_diffs()`, regex checks for `io/ioutil` and `os.IsNotExist(` usage; PR-only branch detection via `CIRRUS_BRANCH =~ pull`.
- **Dependencies:** `lib.sh`, `git`, `grep`, Cirrus vars (`CIRRUS_CHANGE_IN_REPO`, `CIRRUS_PR`, `DEST_BRANCH`).
- **Integration role:** Called by post-build checks to fail fast on style/deprecation regressions.
- **Risks:** Diff-regex approach can miss edge cases or false-positive around commented/generated text.
- **Study notes:** Verify regex intent whenever Go recommendations evolve.

### `sources/virtualization-containers/podman/contrib/cirrus/cirrus_yaml_test.py`
- **Purpose:** Unit tests validating `.cirrus.yml` task dependency and conditional consistency.
- **Important symbols/config:** `TestDependsOn`, `SUCCESS_DEPS_EXCLUDE`, `NONSUCCESS_TASKS`, strict `only_if` prefix/suffix string checks.
- **Dependencies:** Python `unittest`, `yaml`, repository root layout.
- **Integration role:** Prevents accidental CI graph breakage and typo drift in repetitive `only_if` logic.
- **Risks:** Very brittle string-sensitive checks; legitimate refactors may fail tests until constants are updated.
- **Study notes:** Keep this in lockstep with `.cirrus.yml` edits, especially whitespace in `only_if`.

### `sources/virtualization-containers/podman/contrib/cirrus/get-local-registry-script`
- **Purpose:** Fetches `cache_images/local-cache-registry` script from `containers/automation_images`.
- **Important symbols/config:** `SCRIPTNAME`, `REPO`, `GITHUB_GRAPHQL`; `get_imgsfx()`, `get_script()`; fallback PR GraphQL search for image suffix.
- **Dependencies:** `curl`, `jq`, `sed`, `expr`, `mktemp`, GitHub token (`GITHUB_TOKEN`) for GraphQL.
- **Integration role:** Local dev/CI parity helper to bootstrap local registry cache behavior.
- **Risks:** Parsing `.cirrus.yml` via regex is fragile; GraphQL query assumptions about comment format/author may break.
- **Study notes:** Check token scope and API response assumptions when failures occur.

### `sources/virtualization-containers/podman/contrib/cirrus/lib.sh`
- **Purpose:** Core shared CI shell library exporting environment defaults and helper functions.
- **Important symbols/config:** global env bootstrap (`DEST_BRANCH`, `GOPATH`, `GOSRC`, passthrough regex sets), `setup_rootless`, `install_test_configs`, `remove_packaged_podman_files`.
- **Dependencies:** `/etc/automation_environment`, `common_lib.sh` (automation), many system tools (`systemctl`, `rpm/dpkg`, `ssh-keygen`, etc.).
- **Integration role:** Foundation loaded by most Linux CI scripts (`runner`, `prebuild`, `postbuild`, log collectors).
- **Risks:** Heavy side effects and global export model; failures in automation library availability degrade many scripts.
- **Study notes:** Treat as critical contract file; changes require broad regression testing.

### `sources/virtualization-containers/podman/contrib/cirrus/lib.sh.t`
- **Purpose:** Shell tests for env passthrough behavior from `lib.sh`.
- **Important symbols/config:** environment cleanup scaffolding, `check_passthrough`, tests for EXACT / ATSTART / ANYWHERE patterns and secret filtering.
- **Dependencies:** Bash features (`readarray`, associative arrays), `passthrough_envars()` from sourced `lib.sh/common_lib`.
- **Integration role:** Guards correctness of variable forwarding into nested execution contexts.
- **Risks:** Depends on shell semantics and preserved env cleanliness; can be brittle across shell/platform changes.
- **Study notes:** Good reference for intended passthrough policy semantics.

### `sources/virtualization-containers/podman/contrib/cirrus/logcollector.sh`
- **Purpose:** Collect targeted diagnostics (`audit`, `df`, `journal`, `podman`, `packages`, `time`) while tolerating individual command failures.
- **Important symbols/config:** local `showrun()` wrapper with non-fatal command execution; OS-conditional package listing.
- **Dependencies:** `lib.sh`, system logs/commands (`journalctl`, `rpm`/`dpkg-query`, `uname`, `stat`).
- **Integration role:** Standardized CI artifact/debug data collection.
- **Risks:** Command output may be large/noisy; unknown arg handling currently calls `die` with warning text.
- **Study notes:** Extend by adding new case blocks; preserve non-fatal behavior inside `showrun`.

### `sources/virtualization-containers/podman/contrib/cirrus/logformatter`
- **Purpose:** Perl stream filter converting raw CI logs (ginkgo/bats/python) into annotated HTML while passing original stdout through.
- **Important symbols/config:** large CSS theme, `format_log()`, parser state machine, source-link generation by commit/task envs, summary/anchor generation (`make_id`, `job_synopsis`).
- **Dependencies:** Perl core modules (`Getopt::Long`), CI env vars, known log formats.
- **Integration role:** Primary human-readable CI artifact for failure triage.
- **Risks:** Complex heuristic parser; log format drift can silently degrade highlighting/linking.
- **Study notes:** High-value but high-complexity component; pair edits with `logformatter.t` updates.

### `sources/virtualization-containers/podman/contrib/cirrus/logformatter.t`
- **Purpose:** Golden-output tests for `logformatter` across bats/ginkgo/python examples.
- **Important symbols/config:** parses inline fixtures from `__END__`, compares processed-output section with expected HTML lines.
- **Dependencies:** Perl `Test::More`, `File::Temp`, executable `logformatter`.
- **Integration role:** Regression net for formatter behavior and HTML transforms.
- **Risks:** Snapshot tests are verbose and brittle to intended formatting changes.
- **Study notes:** Update expected blocks carefully when parser/CSS/linking changes.

### `sources/virtualization-containers/podman/contrib/cirrus/mac_cleanup.sh`
- **Purpose:** Best-effort cleanup for persistent Mac M1 CI workers, run pre/post task.
- **Important symbols/config:** `set +e -x`, `killall ...`, chmod+rm of temp/task directories excluding current `CIRRUS_TASK_ID`.
- **Dependencies:** macOS tooling (`killall`, `find`, `chmod`, `rm`), Cirrus env.
- **Integration role:** Prevents cross-task contamination on persistent runners.
- **Risks:** Broad deletion patterns; safety depends on path assumptions.
- **Study notes:** Script intentionally tolerates failures; ensure exclusion logic stays correct.

### `sources/virtualization-containers/podman/contrib/cirrus/mac_env.sh`
- **Purpose:** Read-only environment diagnostics after setup on Mac CI workers.
- **Important symbols/config:** prints sorted env subset, `go version`, `go env`, `vfkit --version`.
- **Dependencies:** `awk`, `grep`, `go`, `vfkit`.
- **Integration role:** Debug visibility for environment-related mac failures.
- **Risks:** Output can include sensitive values if filtering misses something.
- **Study notes:** It must remain side-effect free by design.

### `sources/virtualization-containers/podman/contrib/cirrus/mac_runner.sh`
- **Purpose:** Mac-specific test runner wrapper (machine provider selection + log formatting).
- **Important symbols/config:** `output_name()` from `.cirrus.yml` `std_name_fmt`; `TEST_FLAVOR` mapping to `CONTAINERS_MACHINE_PROVIDER`.
- **Dependencies:** GNU-like shell tooling, `make localmachine`, `logformatter`.
- **Integration role:** Entry point for mac machine CI tasks.
- **Risks:** Parsing `std_name_fmt` via `sed` is fragile; limited flavor support.
- **Study notes:** Mirrors Linux runner patterns but intentionally minimal.

### `sources/virtualization-containers/podman/contrib/cirrus/mac_setup.sh`
- **Purpose:** Mac worker environment setup and Cirrus variable persistence.
- **Important symbols/config:** Rosetta validation, writes `PATH`/`HOME`/`TMPDIR`/`ORIGINAL_HOME` to `CIRRUS_ENV`, copies `policy.json`, sets git `safe.directory`.
- **Dependencies:** Cirrus env (`CIRRUS_ENV`, `CIRRUS_WORKING_DIR`), filesystem layout.
- **Integration role:** Prepares user-scoped runtime assumptions for downstream Mac steps.
- **Risks:** Path typo risk (copy destination uses `/$HOME/...`), shared-runner side effects if vars mis-set.
- **Study notes:** Critical for persistent-worker isolation and machine pulls.

### `sources/virtualization-containers/podman/contrib/cirrus/postbuild.sh`
- **Purpose:** Post-build consistency checks (vendor/completions/bindings/go deprecation checks).
- **Important symbols/config:** skip on `CIRRUS_CRON=treadmill`; calls `make -C test/tools vendor`, `hack/tree_status.sh`, `make generate-bindings`, `check_go_changes.sh`.
- **Dependencies:** `lib.sh`, automation `common_lib.sh`, Make targets/scripts.
- **Integration role:** Validates tree cleanliness and generated artifacts before expensive tests continue.
- **Risks:** May fail on benign generated drift if tool versions differ.
- **Study notes:** Ensures repo invariants beyond compile success.

### `sources/virtualization-containers/podman/contrib/cirrus/pr-removes-fixed-skips`
- **Purpose:** Fails PRs that claim to fix issues but leave `Skip`/`FIXME` references to those issue IDs.
- **Important symbols/config:** `fixed_issues()`, `unremoved_skips()`, regex for GitHub close keywords and grep in `test/cmd/libpod/pkg`.
- **Dependencies:** Perl + `Getopt::Long`, `git`, `grep`, CI env (`CIRRUS_CHANGE_MESSAGE`, `DEST_BRANCH`, etc.).
- **Integration role:** Hygiene gate to prevent stale skip debt after “Fixes #...”.
- **Risks:** Regex-based matching can miss variants or catch unrelated text.
- **Study notes:** Includes both GitHub message and git commit history to reduce false negatives.

### `sources/virtualization-containers/podman/contrib/cirrus/pr-removes-fixed-skips.t`
- **Purpose:** Tests parser and grep behavior of `pr-removes-fixed-skips`.
- **Important symbols/config:** parser fixtures + synthetic file-tree tests from `__END__`.
- **Dependencies:** Perl testing modules (`Test::More`, `Test::Differences`), temp filesystem operations.
- **Integration role:** Regression coverage for issue-ID parsing and skip detection scope.
- **Risks:** Uses handcrafted fixtures; may not cover all real-world comment/skip forms.
- **Study notes:** Good executable spec for expected matching boundaries.

### `sources/virtualization-containers/podman/contrib/cirrus/pr-should-include-tests`
- **Purpose:** Enforces PRs include test changes unless only “safe” files changed or override label is present.
- **Important symbols/config:** diff checks for `test/` or `*_test.go`; filtered safe paths; GitHub GraphQL label check for `"No New Tests"`.
- **Dependencies:** `git`, `grep`, `curl`, `jq`, Cirrus PR/token env vars.
- **Integration role:** CI policy gate for test coverage discipline.
- **Risks:** Path-based heuristics may reject legitimate changes or allow weak test additions.
- **Study notes:** Keep safe-file allowlist current with repo structure changes.

### `sources/virtualization-containers/podman/contrib/cirrus/pr-should-include-tests.t`
- **Purpose:** Integration-style test driver for `pr-should-include-tests` using historical commits.
- **Important symbols/config:** table-driven commit/base/PR cases; validates expected exit and message.
- **Dependencies:** Full git history availability, GitHub token for GraphQL label query.
- **Integration role:** Protects policy script behavior over known historical scenarios.
- **Risks:** Fragile in shallow clones or if external APIs/history assumptions break.
- **Study notes:** Comment already flags CI/shallow-clone limitations.

### `sources/virtualization-containers/podman/contrib/cirrus/pr-should-link-jira`
- **Purpose:** Enforces Jira links in PR messages for `v*-rhel` target branches.
- **Important symbols/config:** `BRANCH_REGEX="v.*-rhel"`, `LINK_REGEX` for `Fixes: https://issues.redhat.com/...`, override label `"No Jira Link"`.
- **Dependencies:** `curl`, `jq`, Cirrus PR metadata/token.
- **Integration role:** Branch-specific compliance gate for downstream release workflows.
- **Risks:** Regex strictness may miss valid phrasing; GraphQL dependency introduces external failure mode.
- **Study notes:** Non-PR contexts are intentionally mostly bypassed.

### `sources/virtualization-containers/podman/contrib/cirrus/pr-should-link-jira.t`
- **Purpose:** Table-driven tests for Jira-link enforcement logic.
- **Important symbols/config:** predefined message fixtures (`msg_no_jira`, `msg_jira`, etc.) and branch/PR matrix.
- **Dependencies:** token via `CIRRUS_REPO_CLONE_TOKEN` or `GITHUB_TOKEN`.
- **Integration role:** Verifies branch gating and message regex behavior.
- **Risks:** Still relies on live GraphQL paths for override-label scenarios.
- **Study notes:** Includes both colon/non-colon `Fixes` variants.

### `sources/virtualization-containers/podman/contrib/cirrus/prebuild.sh`
- **Purpose:** Early CI sanity checks (YAML tests, shellcheck, script tests, optional cron checks).
- **Important symbols/config:** required env assertions, `cirrus_yaml_test.py`, tab-check in `test/system/*`, Fedora-only deep checks.
- **Dependencies:** automation `common_lib.sh`, `lib.sh`, `shellcheck`, Python, bash tests.
- **Integration role:** Front-loads validation to avoid wasting compute on doomed test runs.
- **Risks:** Tool availability/version mismatch can block CI early.
- **Study notes:** Runs more aggressively on designated Fedora flavor.

### `sources/virtualization-containers/podman/contrib/cirrus/runner.sh`
- **Purpose:** Main Linux CI dispatcher executing task handlers by `TEST_FLAVOR`.
- **Important symbols/config:** many `_run_*` handlers, `dotest`, container re-exec (`exec_container`), `logformatter` pipeline with `timestamp.awk`, rootless ssh re-exec logic.
- **Dependencies:** `lib.sh`, `make` targets, podman binary, numerous env vars from setup.
- **Integration role:** Central orchestrator for build/test/release/altbuild/swagger/etc.
- **Risks:** Large monolithic control flow; env coupling is high; failures can be context-specific and hard to reproduce.
- **Study notes:** Pair analysis with `setup_environment.sh` for full lifecycle understanding.

### `sources/virtualization-containers/podman/contrib/cirrus/setup_environment.sh`
- **Purpose:** One-time VM/container runtime preparation before tests.
- **Important symbols/config:** writes `/etc/ci_environment`, storage driver setup, composefs mode translation, root/rootless setup, network/workaround tuning, flavor-specific setup.
- **Dependencies:** `lib.sh`, automation libs, system admin commands (`mount`, `modprobe`, `dnf`, `systemctl`, etc.), CI env inputs.
- **Integration role:** Establishes canonical test environment contract consumed by runner and child scripts.
- **Risks:** Extensive privileged mutations; subtle breakages across distro/kernel changes.
- **Study notes:** Highest-impact script in this set; any edits require broad CI matrix validation.

### `sources/virtualization-containers/podman/contrib/cirrus/swagger_stack_trace.png`
- **Purpose:** Binary PNG asset (likely CI/debug artifact for swagger-related failure context).
- **Important symbols/config:** N/A (image content not machine-readable from text dump).
- **Dependencies:** Used as static artifact/documentation where referenced.
- **Integration role:** Supplemental troubleshooting evidence, not executable logic.
- **Risks:** Large binary in repo can age quickly and lacks searchable metadata.
- **Study notes:** Locate references/usages to confirm current relevance.

### `sources/virtualization-containers/podman/contrib/cirrus/timestamp.awk`
- **Purpose:** Prefixes piped output with relative elapsed timing markers.
- **Important symbols/config:** `STARTTIME=systime()`, per-line `[+xxxxs]`, START/END absolute UTC stamps.
- **Dependencies:** `awk` with `systime()/strftime()`.
- **Integration role:** Feeds structured timing into log streams before logformatter processing.
- **Risks:** Second-level granularity only; relies on awk compatibility.
- **Study notes:** Minimal, stable utility script.

### `sources/virtualization-containers/podman/contrib/cirrus/win-collect-wsl-logs-start.ps1`
- **Purpose:** Starts WSL diagnostics collection (adapted from Microsoft script).
- **Important symbols/config:** optional `$LogProfile` (`null`/`storage`), downloads `.wprp`, exports registry/service/system metadata, starts `wpr.exe`.
- **Dependencies:** Admin rights, `Invoke-WebRequest`, `reg.exe`, `wpr.exe`, Windows WSL components.
- **Integration role:** Enables deep diagnostics during Windows machine-wsl tests.
- **Risks:** External URL dependency; profile/key availability differs across server images.
- **Study notes:** Includes CI-specific workaround for missing registry key.

### `sources/virtualization-containers/podman/contrib/cirrus/win-collect-wsl-logs-stop.ps1`
- **Purpose:** Stops WSL trace, archives logs, and relocates zip artifact.
- **Important symbols/config:** finds `WslLogs*` folder, `wpr.exe -stop`, `Compress-Archive`, cleanup/move.
- **Dependencies:** `wpr.exe`, PowerShell archive/file cmdlets.
- **Integration role:** Finalizes diagnostics artifacts for CI upload/inspection.
- **Risks:** Assumes one matching log folder and successful stop operation.
- **Study notes:** Pair with start script; both require admin context.

### `sources/virtualization-containers/podman/contrib/cirrus/win-installer-main.ps1`
- **Purpose:** Builds and tests Windows installer workflows, including update path.
- **Important symbols/config:** environment path setup for CI/local, hardcoded `LATEST_GH_RELEASE_ID` (`v5.6.2` note), `NEXT_WIN_INST_VER="9.9.10"`, invokes win-installer build/test scripts.
- **Dependencies:** `win-lib.ps1`, `contrib/win-installer/utils.ps1`, GitHub release artifact download helper.
- **Integration role:** Validates MSI build and upgrade scenarios in CI.
- **Risks:** Hardcoded release ID/version drift; provider assumptions.
- **Study notes:** Update release ID/version fields proactively with release cadence.

### `sources/virtualization-containers/podman/contrib/cirrus/win-lib.ps1`
- **Purpose:** Shared Windows CI helper library analogous to Linux `lib.sh`.
- **Important symbols/config:** environment normalization (`GOOS`, telemetry disables), CI env pruning, `Run-Command`, `Check-Exit`, `Invoke-Logformatter`.
- **Dependencies:** PowerShell runtime, Perl `logformatter`, git, Cirrus env.
- **Integration role:** Error-handling and logging backbone for Windows CI scripts.
- **Risks:** `Invoke-Expression` execution + quoting complexity; output capture/logformatter coupling can be fragile.
- **Study notes:** Central Windows contract; verify behavior when adding new scripts.

### `sources/virtualization-containers/podman/contrib/cirrus/win-podman-machine-main.ps1`
- **Purpose:** Launches podman-machine tests in interactive Windows session.
- **Important symbols/config:** exports selected env vars to CLIXML, invokes `win-sess-launch.ps1` with test script.
- **Dependencies:** `win-lib.ps1`, interactive-session launcher.
- **Integration role:** Bridge from Cirrus agent session 0 to session 1 for WSL-compatible execution.
- **Risks:** Env transfer allowlist may omit needed vars.
- **Study notes:** Essential workaround for appX/WSL non-interactive limitations.

### `sources/virtualization-containers/podman/contrib/cirrus/win-podman-machine-test.ps1`
- **Purpose:** Actual Windows machine test execution script (WSL or Hyper-V mode).
- **Important symbols/config:** imports env CLIXML, sets `CONTAINERS_MACHINE_PROVIDER` by `TEST_FLAVOR`, validates `podman.exe --version`, sets policy.json and temp dirs (`Z:\`), optional WSL log start/stop around `winmake localmachine`.
- **Dependencies:** `win-lib.ps1`, filesystem layout, WSL tooling for `machine-wsl`.
- **Integration role:** Core Windows machine test step executed in interactive session.
- **Risks:** Strong path assumptions (`repo`, `Z:\` disk setup).
- **Study notes:** `try/finally` ensures stop-logs script runs on failures.

### `sources/virtualization-containers/podman/contrib/cirrus/win-sess-launch.ps1`
- **Purpose:** Runs a script in interactive session 1 via PsExec and relays output.
- **Important symbols/config:** random password generation/reset for Administrator, temp output tailing via background jobs, base64-encoded command execution.
- **Dependencies:** `psexec`, local admin rights, ability to reset local user password.
- **Integration role:** Session-bridging utility enabling WSL-dependent CI flows.
- **Risks:** Security/operational sensitivity (password rotation, plaintext in process args/logs), job orchestration failure complexity.
- **Study notes:** Includes retry logic for password-setting flake linked in comment.

### `sources/virtualization-containers/podman/contrib/cirrus/win-unit-main.ps1`
- **Purpose:** Runs Windows unit and non-machine ginkgo tests.
- **Important symbols/config:** selects repo root by CI/local context; executes `winmake.ps1 localunit` and `winmake.ps1 ginkgo-run`.
- **Dependencies:** `win-lib.ps1`, `winmake.ps1` targets.
- **Integration role:** Standard Windows correctness gate outside machine-e2e path.
- **Risks:** Relies on winmake target stability and correct working directory selection.
- **Study notes:** Minimal wrapper; most logic delegated to `winmake.ps1` and `win-lib.ps1`.

