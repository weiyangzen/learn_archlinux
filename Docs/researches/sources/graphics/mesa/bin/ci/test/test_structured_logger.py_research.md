# Research: sources/graphics/mesa/bin/ci/test/test_structured_logger.py

Source group: `group-020575-878b9d24def5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/bin/ci/test/requirements.txt`
- **Purpose**: Pins CI test dependencies for Mesa `bin/ci` Python tests; inherits shared deps via `-r ../requirements.txt`.
- **Important symbols/config**: Strict pins for `pytest`, `pytest-asyncio`, `pytest-cov`, plus runtime libs used by tested tooling (`aiohttp`, `polars`, `fire`, `filelock`, `freezegun`, `mock`).
- **Dependencies**: Extends parent requirements file; local tests implicitly depend on versions here for behavior stability.
- **Integration role**: Reproducible test environment for command-line helpers, async GitLab-related logic, and structured logging.
- **Risks**: Partial wildcard pin (`aiohttp==3.13.*`) allows patch-level drift; mixed pin strategy may cause subtle CI/test divergence over time.
- **Study notes**: Confirm whether upstream `../requirements.txt` duplicates/conflicts with these pins and whether wildcard policy is intentional.

## `sources/graphics/mesa/bin/ci/test/test_custom_logger.py`
- **Purpose**: End-to-end and unit coverage for `custom_logger` behavior and CLI flags, including DUT job lifecycle, phases, timestamps, and failure/status bookkeeping.
- **Important symbols/config**:
  - Fixtures: `tmp_log_file`, `custom_logger`.
  - Helper: `run_script_with_args()` executes `custom_logger` as a script via `subprocess`.
  - Core APIs under test: `update`, `create_dut_job`, `update_dut_job`, `create_job_phase`, `update_dut_time`, `close_dut_job`, `close`, `update_status_fail`, `check_dut_timings`, `get_duration_time`.
  - CLI flags under test: `--update`, `--create-dut-job`, `--update-dut-job`, `--create-job-phase`.
- **Dependencies**: `pytest`, `datetime.fromisoformat`, subprocess execution of module script; relies on `custom_logger` implementation details and error messages.
- **Integration role**: Validates logger JSON schema evolution used by CI submitter/DUT tracking flows and script-level argument handling expected by CI jobs.
- **Risks**:
  - Heavy reliance on return codes without asserting stderr/stdout content can hide wrong failure reasons.
  - Time-based tests mainly validate parseability, not exact sequencing/determinism.
  - One timing test name/comment suggests “submission earlier than start” but values are opposite; potential semantic confusion in expectations/messages.
- **Study notes**: Map tested keys (`dut_jobs`, `dut_job_phases`, `dut_duration_time`, `job_combined_status`) to downstream consumers to ensure schema contracts are explicit.

## `sources/graphics/mesa/bin/ci/test/test_gantt_chart.py`
- **Purpose**: Tests Gantt chart generation and posting logic around GitLab pipeline events/messages.
- **Important symbols/config**:
  - `create_mock_job`, `fake_pipeline` fixture for synthetic pipeline/job timeline.
  - `generate_gantt_chart()` verification via figure dict inspection (`data`, timeout `layout.shapes`).
  - `ci_post_gantt.main()` behavior around marge bot user, project filtering, and pipeline URL extraction.
  - `MockGanttExit` used to short-circuit pipeline fetch path in tests.
- **Dependencies**: `pytest`, `unittest.mock`, `datetime/timedelta`, modules `ci_gantt_chart` and `ci_post_gantt`.
- **Integration role**: Protects CI notification/reporting behavior that annotates failed merge attempts with pipeline timing visuals/links.
- **Risks**:
  - Mock-heavy tests may miss real API contract changes from GitLab client objects.
  - URL parsing/HTML message shape assumptions could break with message-format changes.
  - Timeout-line test assumes datetime object identity/serialization details in figure output.
- **Study notes**: Review production handling of malformed notes and multiple pipeline URLs per message; tests cover representative but narrow message variants.

## `sources/graphics/mesa/bin/ci/test/test_marge_queue.py`
- **Purpose**: Validates merge-queue reconstruction logic for marge-assigned merge requests, including reassignment ordering edge case.
- **Important symbols/config**:
  - In-test `DATA` fixture models realistic MR note timelines.
  - Mocked GitLab object facsimiles: `ProjectMergeRequest*` dataclasses and managers.
  - Units under test: `MargeMergeRequest`, `MargeQueue`, `get_merge_queue`.
- **Dependencies**: `dataclasses`, `datetime.timedelta`, `unittest.TestCase`, `typing.Iterable`, `marge_queue` module.
- **Integration role**: Ensures queue ordering and enqueue-time derivation are robust for bot-driven merge automation status/reporting.
- **Risks**:
  - Only two MR samples; corner cases (missing notes, unexpected note text, timezone anomalies) are untested here.
  - String-matching on note bodies is likely brittle if GitLab wording changes.
- **Study notes**: Good targeted regression for reassignment sequencing; worth adding negative-path tests for undetermined queue entries.

## `sources/graphics/mesa/bin/ci/test/test_pipeline_message.py`
- **Purpose**: Tests pipeline-failure summarization logic, job filtering, async GitLab fetch paths, and log error extraction heuristics.
- **Important symbols/config**:
  - Functions under test: `get_problem_jobs`, `sort_failed_tests_by_status`, `get_failed_test_summary_message`, `unexpected_improvements`, `process_problem_jobs`, `get_trace_failures`, `search_job_log_for_errors`, async `main`.
  - Uses `AsyncMock` and patching for network/API calls.
  - Stage filtering expectation excludes some stages (e.g., `postmerge`, `performance` in test scenario).
- **Dependencies**: `pytest` async support, `logging`, `unittest.mock`, aiohttp-facing code via mocks.
- **Integration role**: Drives CI failure comment content quality (which jobs are highlighted and how failures are summarized for developers/review bots).
- **Risks**:
  - Log parsing is heuristic and fragile against formatting/color-code variations.
  - Tests for “no errors found” include noisy `error` tokens; correctness depends on precise exclusion rules that may regress silently.
  - Async behavior is mocked; retry/timeouts/rate-limit paths may be under-covered.
- **Study notes**: Central contract is human-facing message quality; verify ordering/verbosity expectations against actual MR comment consumers.

## `sources/graphics/mesa/bin/ci/test/test_structured_logger.py`
- **Purpose**: Verifies `StructuredLogger` persistence semantics and strategy selection across JSON/CSV/YAML, including autosave-on-mutation behavior.
- **Important symbols/config**:
  - Strategies: `CSVStrategy`, `JSONStrategy`, `YAMLStrategy`.
  - Mutation wrapper: `AutoSaveDict` triggers `save_callback` on `__setitem__`, `__delitem__`, `pop`, `update`.
  - Static helpers: `guess_strategy_from_file`, `get_strategy`.
  - Dependency-failure tests via `patch.dict("sys.modules", {"polars": None, "ruamel.yaml": None})`.
- **Dependencies**: `pytest`, `mock`, `json`, `pathlib`, optional libraries (`polars`, `ruamel.yaml`).
- **Integration role**: Underpins reliable structured artifact logging used by higher-level CI scripts (including `custom_logger`).
- **Risks**:
  - Optional dependency handling is tested only at init-time; runtime parser edge cases not visible here.
  - Recursive/list autosave behavior is tested for JSON path but may differ for CSV/YAML serialization semantics.
- **Study notes**: Strong focus on mutation persistence contract; useful anchor for any refactor of logger internals.

## `sources/graphics/mesa/bin/ci/test/test_update_tag.py`
- **Purpose**: Tests tag-update tooling for container build scripts and CI YAML variable updates (`bin/ci/update_tag.py`).
- **Important symbols/config**:
  - Name-transform helpers: `from_component_to_tag_var`, `from_component_to_build_tag`, `from_script_name_to_component`, `from_script_name_to_tag_var`.
  - File operations/config roots via global `PATHS` (patched in fixtures).
  - Core functions: `filter_components`, `load_image_tags_yaml`, `update_image_tag_in_yaml`, `run_build_script`, `main`.
  - Exit-code matrix (`EXIT_CODE_SCENARIOS`) validates CLI failure-mode semantics.
- **Dependencies**: `pytest`, `yaml`, `subprocess`, `sys.argv` patching, module path `bin.ci.update_tag`.
- **Integration role**: Governs automation that checks/builds container images and propagates resulting tags into CI variable files.
- **Risks**:
  - Global mutable `PATHS` requires careful restoration; fixture discipline is good but fragile if extended.
  - `run_build_script` behavior depends on “last stdout line is tag” convention.
  - Error-classification via stderr text matching (e.g., unbound variable) is shell/output-format sensitive.
- **Study notes**: Tests cover both pure transforms and side effects on YAML/CLI flow; this file is key for safe CI image-tag maintenance refactors.

