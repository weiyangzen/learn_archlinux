# Research: sources/virtualization-containers/podman/.github/actions/check_cirrus_cron/rerun_failed_tasks.sh

Source group: `group-034557-f645e404323d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/.github/actions/check_cirrus_cron/cron_failures.sh`
- **Purpose:** Query Cirrus GraphQL for repo cron jobs, extract failed latest invocations, write `<build_id> <cron_name>` lines to `ID_NAME_FILEPATH`, and publish failure count to GitHub Actions output (`failures=<n>`).
- **Important symbols/config:** `GITHUB_REPOSITORY`, `ID_NAME_FILEPATH`, `GITHUB_OUTPUT`; generated artifacts `./artifacts/query_raw.json`, `query.json`, `reply.json`; jq filters `filt_head` and `filt`.
- **Dependencies:** `lib.sh` (`err`, `confirm_gha_environment`, `gql`), plus `cut`, `sed`, `grep`, `jq`, `awk`, `wc`, bash process substitution/heredoc.
- **Integration role:** First-stage detector in the action chain; produces canonical failed-build list consumed by downstream scripts (`make_email_body.sh`, `rerun_failed_tasks.sh`).
- **Risks:** Owner/repo string substitution into GraphQL is not escaped (low practical risk due GitHub naming constraints); assumes cron list is non-empty and `lastInvocationBuild` exists; writes to relative `./artifacts` after `cd` to workspace.
- **Study notes:** Output format intentionally preserves spaces in cron names by storing ID first and “rest of line” as name for downstream `read -r BID NAME`.

### FILE: `sources/virtualization-containers/podman/.github/actions/check_cirrus_cron/lib.sh`
- **Purpose:** Shared utility layer for error reporting, GHA environment validation, GraphQL query escaping, and GraphQL API execution.
- **Important symbols/config:** `msg`, `err`, `confirm_gha_environment`, `escape_query`, `gql`; expects `SECRET_CIRRUS_API_KEY`, `GITHUB_*` env vars.
- **Dependencies:** `jq`, `curl`, `python3`, `tr`; stderr grouping annotations for GitHub log folding (`::group::`, `::error::`, `::endgroup::`).
- **Integration role:** Central reliability boundary; all action scripts depend on its fail-fast semantics and structured query handling.
- **Risks:** No `warn` helper exists though another script calls `warn`; `escape_query` squashes whitespace (safe for GraphQL syntax, but may hinder exact query debugging); `gql` checks a filter result but does not explicitly inspect GraphQL `errors` field.
- **Study notes:** Uses jq validation of request JSON before POST, then jq filter-based contract checking on response; good pattern for shell-based API integrations.

### FILE: `sources/virtualization-containers/podman/.github/actions/check_cirrus_cron/make_email_body.sh`
- **Purpose:** Build an email body artifact listing failed cron builds with direct Cirrus links.
- **Important symbols/config:** `GITHUB_REPOSITORY`, `ID_NAME_FILEPATH`, `GITHUB_WORKSPACE`, `GITHUB_WORKFLOW`; output path `$GITHUB_WORKSPACE/artifacts/email_body.txt`.
- **Dependencies:** `lib.sh` (`err`, `confirm_gha_environment`), bash `while read -r BID NAME`.
- **Integration role:** Notification formatting stage between failure detection and outbound mail step (likely SendGrid or similar in workflow).
- **Risks:** Unquoted redirect target in final subshell write (`> $GITHUB_WORKSPACE/...`) can break on spaces in path; assumes input file format integrity.
- **Study notes:** Parsing strategy correctly supports cron names containing spaces because `read` assigns first token to `BID` and remainder to `NAME`.

### FILE: `sources/virtualization-containers/podman/.github/actions/check_cirrus_cron/rerun_failed_tasks.sh`
- **Purpose:** For each failed build ID, query task statuses and rerun tasks in `FAILED`/`ABORTED` via Cirrus `batchReRun` mutation.
- **Important symbols/config:** `SECRET_CIRRUS_API_KEY`, `ID_NAME_FILEPATH`, temp artifact `rerun_tids.txt`, GraphQL query/mutation strings, `canary` UUID verification.
- **Dependencies:** `lib.sh` (`err`, `confirm_gha_environment`, `gql`, `msg`), `jq`, `uuidgen`, `mapfile`, bash regex test.
- **Integration role:** Optional remediation stage after detection; automates recovery of transient cron failures.
- **Risks:** `warn` function is called but not defined in `lib.sh` (latent failure path); `rerun_tids.txt` is truncated once globally, so task IDs can accumulate across builds and be rerun against later builds incorrectly; several unquoted path expansions; test-mode gate depends on cron name containing literal `"testing"`.
- **Study notes:** Uses file-backed transfer from subshell pipeline to parent scope (`mapfile`) as a workaround for shell variable scope.

### FILE: `sources/virtualization-containers/podman/.github/actions/check_cirrus_cron/test.sh`
- **Purpose:** Functional smoke test of all three action scripts in a Cirrus prebuild environment.
- **Important symbols/config:** Requires `PREBUILD`; env setup with temp `GITHUB_OUTPUT`, `GITHUB_WORKSPACE`, `ID_NAME_FILEPATH`; regex-based assertions via `expect_regex`.
- **Dependencies:** External helpers not defined here (`die`, `fail`, `msg`, `req_env_vars`) from surrounding CI harness; runtime tools `grep`, `mktemp`, `tr`.
- **Integration role:** CI guardrail validating script contracts (query output present, email body generated, rerun path exercised).
- **Risks:** Strong dependence on environment bootstrap not shown in-file; rerun test behavior is somewhat indirect and can be sensitive to live build/task state.
- **Study notes:** Includes targeted regression check for job names with spaces in email rendering, which aligns with upstream parser assumptions.

