# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/radeonsi-run-tests.py

Source group: `group-021124-7aaaef6fbcf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/radeonsi-run-tests.py`

- **Purpose**: Main CI orchestration script for running radeonsi test suites (`piglit`, `GLCTS`, `ESCTS`, `dEQP`, optional `VKCTS`) with GPU/driver-specific baselines, flakes, and skip lists.
- **Important symbols/configuration**:
  - CLI surface is large (`argparse`): suite toggles (`--piglit`, `--glcts`, etc.), GPU selector (`--gpu`), driver modes (`--llvmpipe`, `--softpipe`, `--virgl`, `--zink`), path overrides (`--parent-path`, `--mustrun-path`, `--cts-binaries-path`), and filters (`--include-tests`).
  - GPU discovery from `/dev/dri/by-path/*-render*`; exports `DRI_PRIME` and `WAFFLE_GBM_DEVICE`.
  - Uses `piglit/bin/glinfo` output to derive renderer/GPU naming and `gfx_level`; baseline chosen via `select_baseline(...)`.
  - Core helpers: `run_cmd`, `verify_results`, `parse_test_filters`, `select_baseline`, `gfx_level_to_str`.
  - Shared dEQP args fix surface/config and hidden visibility.
- **Dependencies**:
  - External tools: `deqp-runner`, `piglit-runner`, `piglit/bin/glinfo`.
  - Runtime env/files: `DISPLAY`, DRM device nodes, mustpass caselists, baseline/flakes/skips CSVs, Mesa CI skip file `.gitlab-ci/all-skips.txt`.
  - Python stdlib only otherwise.
- **Integration role**: Bridges local/CI execution and test infra by normalizing environment, selecting appropriate case lists per backend, and enforcing pass/fail via `failures.csv` diffs against baseline.
- **Risks/fragility**:
  - Assumes `/dev/dri/by-path` exists and `--gpu` index is valid.
  - `assert "gpu" in args` is unusual for `argparse.Namespace` and may be brittle.
  - `verify_results` treats missing results file as success, which can mask runner/output failures.
  - `select_baseline` walks subdirs but joins with `basepath` instead of `subdir`, so nested baseline files may resolve incorrectly.
  - Uses `capture_output="True"` (string, not bool) in subprocess calls; works by truthiness but is sloppy.
  - Hard dependency on functional GL context creation (`glinfo`) before any suite runs.
- **Study notes**:
  - Read with focus on mode matrix (`is_amd` vs software/virgl/zink), because baseline/skip semantics shift by mode.
  - The script’s value is mostly policy: what to run, with which caselists, and what is considered a regression.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/ci/skips.csv`

- **Purpose**: Central skip-pattern list consumed by test runners to suppress known-irrelevant, disruptive, or unstable tests.
- **Important symbols/configuration**:
  - Patterns include platform exclusions (`spec@!opengl 1.1@windowoverlap`, `wgl@...`), stability guards (`robustness.*infinite_loop`, `gs-max-output`), resource-limit tests (`maxsize`, `max[_-].*size`, `maxuniformblocksize`), UX-disruptive fullscreen case, and one long-running GL46 case.
  - Uses mixed literal and regex-like patterns compatible with runner skip matching.
- **Dependencies**: Referenced by `radeonsi-run-tests.py` via `--skips`; behavior depends on `piglit-runner`/`deqp-runner` pattern semantics.
- **Integration role**: Prevents CI noise/timeouts/hangs and avoids running tests known to be invalid or harmful in Linux CI context.
- **Risks**:
  - Broad regexes can hide real regressions if they overmatch.
  - Comments document rationale, but no bug/issue IDs are attached, so long-term cleanup is harder.
  - Stale skips can silently reduce coverage over time.
- **Study notes**:
  - Good candidate for periodic auditing: validate each skip against current driver behavior and convert rationale comments into tracked issue references.

