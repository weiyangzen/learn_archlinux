# Research: sources/graphics/mesa/bin/ci/update_traces_checksum.py

Source group: `group-020574-5a6e3615d474`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/bin/ci/.gitignore`
- **Purpose:** Ignore generated CI helper artifacts.
- **Important symbols/config:** `schema.graphql`, `gitlab_gql.py.cache*`.
- **Dependencies:** None.
- **Integration role:** Keeps locally generated GraphQL schema/cache out of VCS churn.
- **Risks:** Cache/schema drift can hide query breakage if users assume checked-in schema exists.
- **Study notes:** Pair with `download_gl_schema.sh` and `gitlab_gql.py` cache usage.

### `sources/graphics/mesa/bin/ci/ci_gantt_chart.py`
- **Purpose:** Build a Plotly Gantt chart of GitLab pipeline job lifecycle phases.
- **Important symbols/config:** `generate_gantt_chart()`, `add_gantt_bar()`, `--ci-timeout`, phase colors, `GITLAB_URL`.
- **Dependencies:** `python-gitlab`, `plotly`, `gitlab_common` token/pipeline helpers.
- **Integration role:** Reused by `ci_post_gantt.py` to generate charts for MR discussions.
- **Risks:** Uses `diff.seconds` (drops day component), assumes timestamps exist/parse cleanly, dynamic height can become very large.
- **Study notes:** Phase split is explicit: waiting dependencies vs queued vs running/in-progress.

### `sources/graphics/mesa/bin/ci/ci_gantt_chart.sh`
- **Purpose:** Wrapper to run `ci_gantt_chart.py` in repo-managed venv.
- **Important symbols/config:** `python-venv.sh`, `requirements.txt`.
- **Dependencies:** Shell + venv bootstrap script.
- **Integration role:** Standard launcher pattern for CI utilities.
- **Risks:** Fails hard (`set -eu`) if pathing/venv setup breaks.
- **Study notes:** Same wrapper structure appears across most scripts here.

### `sources/graphics/mesa/bin/ci/ci_post_gantt.py`
- **Purpose:** Watch Marge note events, generate/upload Gantt HTML, reply in MR thread.
- **Important symbols/config:** `LAST_MARGE_EVENT_FILE`, `--since`, `--marge-user-id`, `--project-id`, `gitlab_post_reply_to_note()`.
- **Dependencies:** `python-gitlab`, `pytz`, local `ci_gantt_chart` + `gitlab_common`.
- **Integration role:** Automation bridge from CI pipeline URL mentions to threaded diagnostics.
- **Risks:** Event query ignores exact saved timestamp in API `after` (uses last 3 days then filters locally); regex URL extraction is brittle; local file state controls dedupe.
- **Study notes:** Includes test escape hatch via `MockGanttExit`.

### `sources/graphics/mesa/bin/ci/ci_post_gantt.sh`
- **Purpose:** Venv wrapper for `ci_post_gantt.py`.
- **Important symbols/config:** `python-venv.sh`, `requirements.txt`.
- **Dependencies:** Bash + repo venv helper.
- **Integration role:** Operational entrypoint for scheduled/server execution.
- **Risks:** None beyond common wrapper fragility.
- **Study notes:** Matches launcher convention.

### `sources/graphics/mesa/bin/ci/ci_run_n_monitor.py`
- **Purpose:** Selective pipeline execution: enable target jobs/deps, cancel others, monitor status/logs, optional stress reruns.
- **Important symbols/config:** `monitor_pipeline()`, `enable_job()`, `find_dependencies()`, `--target`, `--include-stage`, `--exclude-stage`, `--job-tags`, `--stress`.
- **Dependencies:** `python-gitlab` REST + local GraphQL helpers (`gitlab_gql.py`), `rich`, `git` CLI.
- **Integration role:** Core developer productivity tool for narrowing CI runs and debugging.
- **Risks:** High behavioral complexity/statefulness; retries/play actions can race with GitLab state changes; global padding vars; many code paths tied to live API behavior.
- **Study notes:** Dependency closure comes from GraphQL DAG, not only stage matching; supports parallelized job cancellation.

### `sources/graphics/mesa/bin/ci/ci_run_n_monitor.sh`
- **Purpose:** Venv wrapper for `ci_run_n_monitor.py`.
- **Important symbols/config:** Standard `python-venv.sh` exec chain.
- **Dependencies:** Bash + venv helper.
- **Integration role:** User-facing command shim.
- **Risks:** Minimal.
- **Study notes:** Required for consistent dependency resolution.

### `sources/graphics/mesa/bin/ci/custom_logger.py`
- **Purpose:** CLI-friendly higher-level workflow API over `StructuredLogger` for DUT job lifecycle tracking.
- **Important symbols/config:** `create_dut_job`, `update_dut_time`, `create_job_phase`, `close`, argparse command surface.
- **Dependencies:** `structured_logger.py`, `datetime`, `argparse`.
- **Integration role:** Structured telemetry writer for CI/LAVA-like DUT pipelines.
- **Risks:** `get_last_dut_job()` catches missing key but not empty list; time sanity checks compare ISO strings lexically; `close()` mutates `submitter_end_time` via loop variable side effect.
- **Study notes:** Uses edit-context locks from `StructuredLogger`, so concurrent writers are intended.

### `sources/graphics/mesa/bin/ci/download_gl_schema.sh`
- **Purpose:** Download GraphQL schema for IDE assistance.
- **Important symbols/config:** `gql-cli ... --print-schema > schema.graphql`.
- **Dependencies:** `gql-cli`, network access.
- **Integration role:** Developer tooling support for `.gql` authoring.
- **Risks:** Depends on live endpoint/tool availability; output intentionally ignored by git.
- **Study notes:** Simple one-shot helper, not runtime dependency.

### `sources/graphics/mesa/bin/ci/gitlab_common.py`
- **Purpose:** Shared GitLab constants/utilities (token handling, URL parsing, duration formatting, pipeline wait).
- **Important symbols/config:** `GITLAB_URL`, `TOKEN_DIR`, `TOKEN_PREFIXES`, `read_token()`, `wait_for_pipeline()`.
- **Dependencies:** stdlib + GitLab token conventions.
- **Integration role:** Foundational utility module used across almost all CI scripts.
- **Risks:** Token validation heuristic may warn on legacy/atypical tokens; URL regex enforces exact pipeline URL format.
- **Study notes:** `is_gitlab_job()` and `print_once()` are cached helpers used for output behavior control.

### `sources/graphics/mesa/bin/ci/gitlab_gql.py`
- **Purpose:** GraphQL client/utilities for pipeline DAG, merged YAML inspection, and job manifest reconstruction.
- **Important symbols/config:** `GitlabGQL`, `create_job_needs_dag()`, `filter_dag()`, `fetch_merged_yaml()`, cache decorators (`filecache(DAY)`).
- **Dependencies:** `gql`, `requests transport`, `yaml`, `filecache`, `rich`, local `.gql` query files.
- **Integration role:** Primary GraphQL layer consumed by `ci_run_n_monitor.py` and standalone debugging workflows.
- **Risks:** Cache invalidation path may not clear expected stores in all cases; some helper code appears lightly used/complex (`recursive_fill` signature/call pattern merits review).
- **Study notes:** DAG logic compensates for jobs without explicit `needs` by injecting prior-stage dependencies.

### `sources/graphics/mesa/bin/ci/gitlab_gql.sh`
- **Purpose:** Venv wrapper for `gitlab_gql.py`.
- **Important symbols/config:** Standard launcher pattern.
- **Dependencies:** Bash + venv helper.
- **Integration role:** CLI entrypoint for GraphQL inspection features.
- **Risks:** Minimal.
- **Study notes:** Keeps Python deps isolated.

### `sources/graphics/mesa/bin/ci/job_details.gql`
- **Purpose:** GraphQL query to fetch merged CI YAML and validation errors.
- **Important symbols/config:** `getCiConfigData`, variables: `$projectPath`, `$sha`, `$content`.
- **Dependencies:** GitLab GraphQL schema.
- **Integration role:** Used by `gitlab_gql.py` for merged config introspection.
- **Risks:** Schema/API changes can break query fields.
- **Study notes:** Returns `errors` + `mergedYaml`; caller handles fallback/error path.

### `sources/graphics/mesa/bin/ci/marge_queue.py`
- **Purpose:** List and optionally wait for MRs assigned to marge-bot.
- **Important symbols/config:** `MARGE_BOT_USER_ID=9716`, `MargeMergeRequest`, `MargeQueue`, `--wait`.
- **Dependencies:** `python-gitlab`, `python-dateutil`, `rich`, `gitlab_common`.
- **Integration role:** Queue observability/automation signal (exit code reflects queue length).
- **Risks:** Assignment-time detection depends on note text prefix; minor typo path in error handling (`responce_body`).
- **Study notes:** Exit status capped at 127 for shell compatibility when not waiting.

### `sources/graphics/mesa/bin/ci/marge_queue.sh`
- **Purpose:** Venv wrapper for `marge_queue.py`.
- **Important symbols/config:** Standard wrapper invocation.
- **Dependencies:** Bash + venv script.
- **Integration role:** Convenience executable.
- **Risks:** Minimal.
- **Study notes:** Same pattern as neighboring wrappers.

### `sources/graphics/mesa/bin/ci/nightly_compare.py`
- **Purpose:** Compare latest two scheduled pipelines, highlight failed jobs and test failure artifacts.
- **Important symbols/config:** `--target` regex filter, `print_failures_csv()`, commit walk between pipeline SHAs.
- **Dependencies:** `python-gitlab`, `requests`, `tabulate`, `rich`.
- **Integration role:** Nightly regression triage aid.
- **Risks:** Assumes at least 2 scheduled pipelines; broad `except` suppresses diagnostics; artifact URL path assumptions may drift.
- **Study notes:** Colors result categories, truncates excessive “Missing” rows.

### `sources/graphics/mesa/bin/ci/nightly_compare.sh`
- **Purpose:** Venv wrapper for `nightly_compare.py`.
- **Important symbols/config:** `python-venv.sh` + requirements.
- **Dependencies:** Bash.
- **Integration role:** Standard executable shim.
- **Risks:** Minimal.
- **Study notes:** No extra logic.

### `sources/graphics/mesa/bin/ci/pipeline_details.gql`
- **Purpose:** GraphQL query for pipeline stages/jobs including `needs`, tags, and pagination info.
- **Important symbols/config:** query `jobs`, variables `$projectPath`, `$iid`, `$cursor`.
- **Dependencies:** GitLab GraphQL API.
- **Integration role:** Backbone for DAG construction in `gitlab_gql.py`.
- **Risks:** Query may need updates if GitLab schema changes fields.
- **Study notes:** Includes `pageInfo` to enable iterative sweep.

### `sources/graphics/mesa/bin/ci/pipeline_message.py`
- **Purpose:** Generate markdown summary of why a pipeline failed (job-level reasons + artifacts/log hints).
- **Important symbols/config:** `get_problem_jobs()`, `process_single_job()`, ignore stage list (`postmerge`, `performance`), `PER_PAGE=6000`.
- **Dependencies:** `aiohttp`, `asyncio`, GitLab REST endpoints, Mesa Pages artifact URLs.
- **Integration role:** Intended for Marge bot comments / automated CI failure messaging.
- **Risks:** Semaphore instantiated per job call (`process_job_with_limit`) weakens global concurrency limiting intent; error extraction heuristics may miss root causes.
- **Study notes:** Prioritizes failure signals: test CSV > trace problems page > log scan.

### `sources/graphics/mesa/bin/ci/pipeline_message.sh`
- **Purpose:** Venv wrapper for `pipeline_message.py`.
- **Important symbols/config:** Standard wrapper.
- **Dependencies:** Bash + venv helper.
- **Integration role:** CLI execution entrypoint.
- **Risks:** Minimal.
- **Study notes:** No business logic.

### `sources/graphics/mesa/bin/ci/pipeline_utils.gql`
- **Purpose:** Map commit SHA to latest pipeline IID.
- **Important symbols/config:** query `sha2pipelineIID($projectPath,$sha)` returning `pipelines(last:1, sha:...)`.
- **Dependencies:** GitLab GraphQL.
- **Integration role:** Utility step for DAG lookups by revision.
- **Risks:** Assumes at least one matching pipeline node.
- **Study notes:** Used by `gitlab_gql.py` CLI path.

### `sources/graphics/mesa/bin/ci/requirements.txt`
- **Purpose:** Pin Python deps for CI helper scripts.
- **Important symbols/config:** Core libs: `python-gitlab`, `gql`, `plotly/kaleido/pandas`, `PyYAML/ruamel`, `rich`, `tabulate`, `tomledit`.
- **Dependencies:** Python packaging environment.
- **Integration role:** Shared dependency contract for all wrapper-launched scripts.
- **Risks:** Broad wildcard pins (`==x.*`) can still permit minor-version behavior changes.
- **Study notes:** Includes both YAML stacks (`PyYAML` and `ruamel.yaml`) for different workflows.

### `sources/graphics/mesa/bin/ci/structured_logger.py`
- **Purpose:** Format-agnostic structured logging engine with autosave + file locking.
- **Important symbols/config:** `StructuredLogger`, `AutoSaveDict`, `ContainerProxy`, strategies (`CSV/JSON/YAML`), `edit_context()`.
- **Dependencies:** `filelock`, optional `polars` (CSV), optional `ruamel.yaml` (YAML), `fire` CLI exposure.
- **Integration role:** Base persistence layer consumed by `custom_logger.py`.
- **Risks:** Frequent autosave on nested mutation can be I/O heavy; strategy availability depends on optional imports.
- **Study notes:** Locking + context manager design is key for multi-process CI writers.

### `sources/graphics/mesa/bin/ci/update_tag.py`
- **Purpose:** Discover container components, run build scripts to compute/check tags, update conditional tag YAML.
- **Important symbols/config:** `ProjectPaths`, include/exclude regex filters, `--all`, `--check`, `--list`, env priming via `DUMMY_ENV_VARS`.
- **Dependencies:** `PyYAML`, subprocess to `git` and `build-*.sh`, repo `.gitlab-ci/container/*`.
- **Integration role:** Maintains CI container image tag variables for conditional builds.
- **Risks:** Depends on build script conventions/output (last stdout line as tag); unbound variable handling exits hard; YAML custom-tag loading intentionally lossy in one path.
- **Study notes:** Supports local and CI environments; component discovery intersects CI job naming with script presence.

### `sources/graphics/mesa/bin/ci/update_traces_checksum.py`
- **Purpose:** Pull failed trace-job artifacts and update expected checksums in YAML/TOML trace description files.
- **Important symbols/config:** `gather_job_results_toml()`, `gather_job_results_yml()`, regexes `DESCRIPTION_FILE`/`DEVICE_NAME`, target job regex `.*-traces...`.
- **Dependencies:** `python-gitlab`, `ruamel.yaml`, `tomledit`, `bz2/json`, local repo file globbing.
- **Integration role:** Semi-automated maintenance tool for replay trace baselines after legitimate output changes.
- **Risks:** Fallback from TOML to YAML on generic exception may mask real errors; assumes artifact names/paths; first matching glob file may be ambiguous.
- **Study notes:** Handles two artifact formats (`checksum-changes.json` and legacy `results.json.bz2`).

### `sources/graphics/mesa/bin/ci/update_traces_checksum.sh`
- **Purpose:** Venv wrapper for `update_traces_checksum.py`.
- **Important symbols/config:** Standard `python-venv.sh` execution.
- **Dependencies:** Bash + requirements setup.
- **Integration role:** Stable command entrypoint for checksum update workflow.
- **Risks:** Minimal.
- **Study notes:** Keeps tool invocation consistent with other CI helpers.

