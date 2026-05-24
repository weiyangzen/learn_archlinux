# Research: sources/graphics/mesa/.marge/hooks/pipeline_message.py

Source group: `group-020571-6dcf2e19e76a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/.marge/hooks/pipeline_message.py`

**Purpose**
- Async helper script for Marge/Mesa CI that converts a failed GitLab pipeline into a Markdown/HTML-ish summary message.
- Intended to improve bot comments by surfacing likely failure causes (failed tests, trace issues, log errors), not just “pipeline failed”.

**Important symbols and configuration**
- `PER_PAGE = 6000`: fetch size for pipeline jobs API.
- `main(pipeline_id, project_id="176")`: orchestration entrypoint; exits early on successful pipelines.
- `get_problem_jobs(...)`: filters non-`success` jobs, excluding stages containing `postmerge`/`performance`.
- `process_single_job(...)`: core per-job diagnosis flow:
  1. handle status (`running`, `manual`, `canceled`)
  2. handle non-`script_failure` via GitLab `failure_reason`
  3. parse `failures.csv`
  4. detect trace `problems.html`
  5. fallback log scan for `fatal`/`error`
- Test parsing helpers:
  - `sort_failed_tests_by_status`
  - `get_failed_test_summary_message`
  - `get_failed_test_details`
- CLI args:
  - `--project-id` (default `176`, mesa/mesa)
  - `--pipeline-id` (required)

**Dependencies**
- Standard lib: `argparse`, `asyncio`, `logging`, `typing.Any`.
- Third-party: `aiohttp` for all HTTP calls.
- External APIs/pages:
  - GitLab REST API (`/projects/.../pipelines`, `/jobs`, `/artifacts/...`)
  - Mesa pages artifacts (`mesa.pages.freedesktop.org`)

**Integration role**
- Hook script under `.marge/hooks`; likely invoked by wrapper (`./bin/ci/pipeline_message.sh`) during CI/MR automation.
- Produces a single printed message string consumed by bot/comment workflow.

**Risks / weaknesses**
- Concurrency limit bug: `process_job_with_limit` creates a new `Semaphore(10)` per call, so it does **not** globally cap concurrent jobs.
- Repeated metadata fetches: `get_project_json` is called per job path (trace/log), increasing API overhead.
- Timeout classification gap: `sort_failed_tests_by_status` stores `timeouts` but summary/details never render them.
- Off-by-one display behavior: `if i > max_tests_to_display` shows 6 items when max is 5 (indexes `0..5`).
- Assumes keys like `job["stage"]`, `job["status"]`, `job["failure_reason"]` always exist; malformed payloads can raise.
- Error extraction is heuristic string matching; may miss true root cause or pick noisy lines.

**Study notes**
- Message format mixes Markdown links with HTML tags (`<details>`, `<summary>`, `<br>`); rendering depends on target platform.
- The script intentionally suppresses common generic error phrases (`ignore_list`) to find more specific log lines.
- Returns empty string on exception or success/no-problem cases, so caller must treat empty output as “no comment needed.”

