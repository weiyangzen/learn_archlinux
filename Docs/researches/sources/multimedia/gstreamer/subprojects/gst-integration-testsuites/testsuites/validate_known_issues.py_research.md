# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate_known_issues.py

Source group: `group-024136-215f65132f25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/__init__.py`
- **Purpose:** Package marker for `testsuites`; file is empty.
- **Important symbols/config:** None.
- **Dependencies/integration:** Enables Python package imports of sibling testsuite modules.
- **Risks/study notes:** No logic to review; behavior depends entirely on sibling modules.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive.py`
- **Purpose:** Configures adaptive-streaming GstValidate suite (`TEST_MANAGER = "validate"`), mainly scenario selection + blacklist wiring.
- **Important symbols/config:** `BLACKLIST` (two DASH trick-mode tests linked to issue 4670); `setup_tests()` mutates scenario set by removing `change_state_intensive`/`scrub_forward_seeking` and adding `trick_mode_seeks`, `seek_end_live`, `full_live_rewind`, `play_15s_live`.
- **Dependencies:** `launcher` test manager APIs (`set_default_blacklist`, `register_defaults`, `get_scenarios`, `set_scenarios`), filesystem lookup for `testsuites/adaptive` path.
- **Integration role:** Narrower adaptive-focused overlay on top of default validate runner behavior.
- **Risks/study notes:** Assumes removed scenarios exist (`list.remove` can raise if upstream defaults change); imports `MediaFormatCombination` but does not use it.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/dashifutils.py`
- **Purpose:** Utility script to fetch and normalize DASH-IF testvector metadata.
- **Important symbols/config:** `TESTVECTOR_URL`; `cleanup_entries()` parses embedded HTML snippets, adds `A__ID` and `testvector_description`, rewrites `url` field.
- **Dependencies:** `requests`, `json`, `xml.etree.ElementTree`, CLI via `sys.argv`.
- **Integration role:** Data-prep helper for maintaining local DASH-IF vector lists, not direct runtime test registration.
- **Risks/study notes:** Fragile parsing (`split("<a href=")...`) and no HTTP status/timeout handling; writes file via `open(outputfile, "w")` without context manager.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/ges.py`
- **Purpose:** Main GES testsuite setup (`TEST_MANAGER = "ges"`), including optional media sync and default registration.
- **Important symbols/config:** `setup_tests()` chooses sync strategy based on `utils.USING_SUBPROJECT`; registers `projects_path` + `scenarios_path`; loads `KNOWN_ISSUES`.
- **Dependencies:** `testsuiteutils.update_assets`, `launcher.utils`, `subprocess` for `git submodule` + `git lfs pull`, filesystem paths under `media/defaults` and `ges/*`.
- **Integration role:** Entry point for GES validation execution and expected-issues policy.
- **Risks/study notes:** External git/lfs commands are hard requirements in subproject mode; sync failure aborts suite setup.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/ges.testslist`
- **Purpose:** Large explicit manifest of GES test IDs across playback, nested playback, rendering, and scenario tests.
- **Important symbols/config:** Naming encodes suite/scenario/content (`ges.playback...`, `ges.render...`, `ges.test...`); extensive codec/container matrix coverage.
- **Dependencies:** Consumed by test harness naming/selection flow (indirectly via GES manager defaults).
- **Integration role:** Defines breadth and combinatorics of GES regression surface.
- **Risks/study notes:** Very high maintenance load; easy for drift between real generators/scenarios and static list.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/ges_known_issues.py`
- **Purpose:** Expected-failure/flakiness policy for GES suite.
- **Important symbols/config:** `KNOWN_ISSUES` keyed by issue URL/label; supports `tests` patterns, issue signatures (`issue-id`, `summary`, `level`), and `max_retries`.
- **Dependencies:** Consumed by `ges.py` via `test_manager.add_expected_issues`.
- **Integration role:** Stabilizes CI signal by downgrading known intermittent/known-broken cases.
- **Risks/study notes:** Regex-heavy test targeting can overmatch/undermatch; “General flakiness” applies retries broadly to non-render and nested playback.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/gesextras.py`
- **Purpose:** Registers “extra” GES projects (larger/more complex timelines).
- **Important symbols/config:** `setup_tests()` adds media root path and registers defaults from `ges/ges-extra-projects`.
- **Dependencies:** `os`, GES test manager API.
- **Integration role:** Supplemental workload beyond baseline GES projects.
- **Risks/study notes:** No expected-issues map here; failures rely on global/default behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/gesextras.testslist`
- **Purpose:** Explicit list of GES extra-project playback/render scenarios.
- **Important symbols/config:** Covers a small set of real projects (`desktop_summit_2011`, `pitivi-0.91.motivational`, etc.) across seek/scrub/render variants.
- **Dependencies:** Harness test selection by symbolic test IDs.
- **Integration role:** Regression checks for complex historical projects likely to surface timeline/render edge cases.
- **Risks/study notes:** Narrow content set; strong dependence on availability/compatibility of legacy project assets.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/testsuiteutils.py`
- **Purpose:** Shared utility layer for asset syncing/downloading and progress output.
- **Important symbols/config:** `GST_VALIDATE_TESTSUITE_VERSION` fallback to `"master"`; environment mutation of `GST_VALIDATE_CONFIG`; `download_files()` uses `media/files.json`; `update_assets()` checks out branch/tag then downloads files.
- **Dependencies:** `urllib.request.urlretrieve`, git subprocess, local `media/files.json`, launcher config import.
- **Integration role:** Core infra used by multiple suites (`ges.py`, `validate.py`, `validateextra.py`) to ensure media assets match expected sizes/version.
- **Risks/study notes:** `force_sync` runs `git reset --hard` (destructive); shell-based checkout command interpolates version string; no checksum beyond filesize; network/transient failures propagate as setup failure.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate.py`
- **Purpose:** Primary GstValidate suite bootstrap with asset sync, generators, blacklist, expected issues, and custom scenario/test generation.
- **Important symbols/config:** `BLACKLIST` regex/reason pairs; `add_accurate_seek_tests()` builds accurate-seek generator from `.media_info.skipped` files; `extra_data` paths for flow expectations/results + SSIM outputs; adds simple tests, mixer tests (`compositor`, `glvideomixer`, `audiomixer`), and extra encoding format (`quicktime/rawaudio/prores`).
- **Dependencies:** `testsuiteutils.update_assets`, `launcher` test manager/generator APIs, `MediaFormatCombination`, `validate_known_issues`, filesystem under `media`, `validate/flow-expectations`.
- **Integration role:** Central orchestrator for most validate coverage (file/http/hls/dash/rtsp/transcode/mixing/accurate-seek).
- **Risks/study notes:** Scenario/generator complexity is high; multiple hardcoded paths and assumptions about media-info overrides; git-lfs sync path required in subproject mode; some imports appear unused (`glob`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate.testslist`
- **Purpose:** Massive explicit manifest of validate suite test IDs spanning protocols, scenarios, and transcode targets.
- **Important symbols/config:** Prefixes show domains (`validate.file`, `validate.http`, `validate.hls`, `validate.dash`, `validate.rtsp`, `validate.rtsp2`, `validate.imagesequence`, etc.); lines prefixed with `~` appear intentionally disabled/skipped entries.
- **Dependencies:** Harness-side list consumption and naming conventions.
- **Integration role:** Defines execution surface and selection granularity for validate regression runs.
- **Risks/study notes:** Extremely large static list is drift-prone; toggled (`~`) entries need consistent semantics in runner to avoid ambiguity.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate_known_issues.py`
- **Purpose:** Expected issues/flakiness map for validate suite.
- **Important symbols/config:** `KNOWN_ISSUES` entries mix broad retries (`General flakiness`) and specific issue signatures (timeouts, return code 238, bus errors, stacktrace symbols, regex test selectors).
- **Dependencies:** Consumed in `validate.py` via `add_expected_issues`.
- **Integration role:** Keeps CI actionable by quarantining known unstable protocol/scenario combinations.
- **Risks/study notes:** Duplicate dict key for issue `4672` appears twice; in Python, later entry overwrites earlier (currently same content, but maintenance hazard). Broad negative-lookahead regexes in “General flakiness” are hard to reason about.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validateelements.py`
- **Purpose:** Auto-generates element-property stress tests by constructing simple audio/video pipelines for writable+readable properties.
- **Important symbols/config:** `KNOWN_ISSUES` large per-test exception map; `pspec_is_numeric()` type filter; `get_pipe_and_populate()` builds test names/pipeline strings using bool/min/default/max values; `setup_tests()` scans `Gst.Registry` factories and registers `GstValidatePipelineTestsGenerator` with scenario `play_15s`.
- **Dependencies:** GI bindings (`Gst`, `GObject`), runtime plugin registry, validate test manager APIs.
- **Integration role:** Broad fuzz-like coverage for plugin property boundary behavior.
- **Risks/study notes:** Uses `is` for integer comparisons (`loop is 1/2`), which is identity-based and non-idiomatic; generated test volume can explode with plugin/property count; many known issues indicate fragile/non-hermetic coverage.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validateextra.py`
- **Purpose:** Validate suite variant for “big” media assets.
- **Important symbols/config:** `BLACKLIST` disables known reverse-playback and subtitle RTSP problem cases for Sintel asset; `setup_tests()` syncs/loads `media/big` and registers defaults.
- **Dependencies:** `testsuiteutils.update_assets`, validate test manager API.
- **Integration role:** Extends default validate suite to heavyweight sample(s) with targeted exclusions.
- **Risks/study notes:** Depends on large asset availability and stable demux/subtitle behavior; blacklist references legacy bug tracker link.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validateextra.testslist`
- **Purpose:** List of RTSP/RTSP2 validateextra tests for Sintel scenarios.
- **Important symbols/config:** Every entry is prefixed with `~`, suggesting all listed tests are disabled/opt-out in current config.
- **Dependencies:** Harness interpretation of `~` prefix.
- **Integration role:** Documents optional/known-problem coverage area rather than active default workload.
- **Risks/study notes:** If `~` semantics change or are ignored, these unstable tests may unexpectedly execute.

