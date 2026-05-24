# Research: sources/virtualization-containers/moby/hack/validate/deprecate-integration-cli

Source group: `group-032689-15779b47a44c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/hack/validate/.validate`
- **Purpose**: Shared bootstrap for validation scripts; computes commit range (`upstream -> head`) once and exposes helper functions.
- **Important symbols/config**: `VALIDATE_REPO` (default `https://github.com/moby/moby.git`), `VALIDATE_BRANCH` (`master`), optional `VALIDATE_ORIGIN_BRANCH`; derived `VALIDATE_HEAD`, `VALIDATE_UPSTREAM`, `VALIDATE_COMMIT_LOG`, `VALIDATE_COMMIT_DIFF`; functions `validate_diff()` and `validate_log()`.
- **Dependencies**: `git` (`rev-parse`, `fetch`, `diff`, `log`), Bash env handling.
- **Integration role**: Core contract used by other `hack/validate/*` scripts to scope checks to only branch delta.
- **Risks**: Default branch hardcoded to `master` may drift if repo default changes; reliance on network fetch unless `VALIDATE_ORIGIN_BRANCH` preset; unquoted variable expansion in one `rev-parse` call could be fragile if malformed input.
- **Study notes**: This file controls “what changed” semantics for most validations; understanding two-dot vs three-dot usage is key (`log` vs `diff` ranges).

### `sources/virtualization-containers/moby/hack/validate/all`
- **Purpose**: Aggregator entrypoint to run full validation suite.
- **Important symbols/config**: `SCRIPTDIR`; sources `default` then `vendor`.
- **Dependencies**: Bash `source`, script ordering.
- **Integration role**: CI/local “run everything” hook, including slower vendoring checks after default checks.
- **Risks**: No argument passthrough or selective toggles here; behavior entirely delegated to sourced scripts.
- **Study notes**: Execution order is explicit and matters for runtime cost and failure timing.

### `sources/virtualization-containers/moby/hack/validate/dco`
- **Purpose**: Enforces Developer Certificate of Origin sign-off lines in commit messages for non-empty commits.
- **Important symbols/config**: `adds`, `dels`; `githubUsernameRegex`; `dcoPrefix='Signed-off-by:'`; `dcoRegex`; `check_dco()`; `badCommits` collection.
- **Dependencies**: `.validate` helpers, `git log`, `awk`, `grep -E`.
- **Integration role**: Policy gate ensuring contribution traceability and legal attestation.
- **Risks**: Regex strictness can reject unusual-but-valid identities; skip logic depends on line additions/deletions being both zero; merge/no-content commit detection via empty `--name-status` may miss edge cases.
- **Study notes**: Script checks commit body text, not author metadata; can be bypassed in `default` because CI may run it separately.

### `sources/virtualization-containers/moby/hack/validate/default`
- **Purpose**: Runs standard fast-ish validations, excluding vendoring and DCO.
- **Important symbols/config**: Sources `pkg-imports`, `deprecate-integration-cli`, `golangci-lint`, `shfmt`; DCO line intentionally commented.
- **Dependencies**: All referenced validator scripts.
- **Integration role**: Baseline validation bundle for common CI/local checks.
- **Risks**: Assumes DCO enforced elsewhere; if external job disabled, coverage gap appears.
- **Study notes**: Good map of “core quality gates” vs expensive/specialized checks.

### `sources/virtualization-containers/moby/hack/validate/deprecate-integration-cli`
- **Purpose**: Prevents adding new tests to deprecated `integration-cli` suite.
- **Important symbols/config**: Diff paths `integration-cli/*_api_*.go`, `integration-cli/*_cli_*.go`; pattern `^\+func (.*) Test`.
- **Dependencies**: `.validate`, `git diff` via helper, `grep`.
- **Integration role**: Migration pressure toward newer integration testing layout (`./integration/COMPONENT/`).
- **Risks**: Pattern-based detection may miss nonstandard test declarations or false-positive commented lines in diffs.
- **Study notes**: Enforces architectural direction via lightweight textual guardrail.

### `sources/virtualization-containers/moby/hack/validate/golangci-lint`
- **Purpose**: Runs `golangci-lint` across all Go modules in repo.
- **Important symbols/config**: `GOLANGCI_LINT_OPTS` default `--timeout=10m`; optional `TESTDEBUG`; conditional `DOCKER_BUILDTAGS+=" journald"` if `libsystemd` found; config file `.golangci.yml`.
- **Dependencies**: `find`, `grep`, `sort`, `pkg-config`, `golangci-lint`, Go toolchain.
- **Integration role**: Main static-analysis quality gate across multi-module tree.
- **Risks**: Environment-sensitive results (installed libs alter build tags); module discovery is filesystem-based and excludes `/man`; performance can be high on large trees.
- **Study notes**: Module loop plus per-module `pushd/popd` ensures lint context correctness for each `go.mod`.

### `sources/virtualization-containers/moby/hack/validate/module-replace`
- **Purpose**: Ensures local `go.mod` replace rules are present when `api/` or `client/` change, avoiding stale module wiring.
- **Important symbols/config**: `filter_diff()`, `only_changes_module()`, `api_diff`, `client_diff`, `has_errors`, `TEST_FORCE_VALIDATE`; checks `go list -m -json ... | jq -e '.Replace'`.
- **Dependencies**: `.validate`, `sed`, `grep`, `go`, `jq`.
- **Integration role**: Protects multi-module development workflow and correct local dependency resolution.
- **Risks**: Heuristic for “only api version bump in client diff” is string-match based; prints full `go.mod` and diffs (noisy in CI logs); requires `jq`.
- **Study notes**: Key coupling point between source tree diffs and module graph correctness.

### `sources/virtualization-containers/moby/hack/validate/pkg-imports`
- **Purpose**: Prevents `pkg/*.go` changes from importing internal Moby code paths (directly/indirectly), preserving `pkg` isolation.
- **Important symbols/config**: Changed files from `validate_diff`; dependency scan via `go list -e -f '{{ join .Deps "\n" }}'`; allowlist/deny pattern filters.
- **Dependencies**: `.validate`, Go toolchain, `sort`, `grep`.
- **Integration role**: Enforces layering boundary for reusable `pkg` code.
- **Risks**: Checks only modified top-level `pkg/*.go` files (not nested `pkg/**`); dependency-based detection can flag transitive imports that are not obvious from file imports.
- **Study notes**: Strong architectural lint: boundary policy is encoded as import-path regex rules.

### `sources/virtualization-containers/moby/hack/validate/shfmt`
- **Purpose**: Validates shell script formatting using `shfmt`.
- **Important symbols/config**: `shfmtflags="-bn -ci -sr"`; shebang file discovery with exclusions `(vendor|\.go|Jenkinsfile|\.py|\.bats)`.
- **Dependencies**: `git grep`, `egrep`, `xargs`, `shfmt`.
- **Integration role**: Style/consistency gate for shell tooling.
- **Risks**: Shebang heuristic can still catch non-shell files; exclusion regex requires maintenance as repo evolves.
- **Study notes**: Non-mutating check (`-d`); remediation command is explicit in failure output.

### `sources/virtualization-containers/moby/hack/validate/vendor`
- **Purpose**: Verifies `go mod tidy`, vendored tree regeneration, and basic vendored-license presence.
- **Important symbols/config**: `modules_files`, `tidy_files`, `vendor_files`; functions `validate_tidy_modules`, `validate_vendor_diff`, `validate_vendor_license`.
- **Dependencies**: `.validate` (sourced though not directly used for diff scoping), `./hack/vendor.sh`, `git`, `awk`, `compgen`, Bash process substitution.
- **Integration role**: High-cost integrity gate for dependency lockfiles and vendor reproducibility.
- **Risks**: Requires clean/controlled working tree semantics against `HEAD`; license check only warns and relies on filename heuristics; may be slow and environment-sensitive.
- **Study notes**: Pass condition combines no diffs plus no untracked files after regeneration, making it a strong reproducibility assertion.

