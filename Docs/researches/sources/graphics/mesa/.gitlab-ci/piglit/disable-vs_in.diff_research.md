# Research: sources/graphics/mesa/.gitlab-ci/piglit/disable-vs_in.diff

Source group: `group-020566-3f7b5e434e99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/.gitlab-ci/piglit/disable-vs_in.diff`

- **Purpose**: CI-side patch that disables generation and sanity coverage of `vs_in_fp64` Piglit tests (vertex shader input 64-bit path), likely to avoid unstable/failing coverage in this pipeline context.
- **Important symbols/configuration**:
  - Removes `piglit_make_generated_tests(vs_in_fp64.list, gen_vs_in_fp64.py, ...)` from `generated_tests/CMakeLists.txt`.
  - Removes `vs_in_fp64.list` from `gen-gl-tests` target inputs.
  - Removes one explicit shader sanity test from `tests/sanity.py`: `spec/arb_vertex_attrib_64bit/...vs-input-uint_uvec4-double_dmat3x4_array2-position.shader_test`.
- **Dependencies affected**:
  - Piglit test generation flow (`piglit_make_generated_tests`, generated `.list` files).
  - `gen_vs_in_fp64.py` and its templates become unused by this CI path.
  - Sanity suite selection in `tests/sanity.py`.
- **Integration role**:
  - Acts as a targeted CI behavior override (likely applied in Mesa GitLab CI jobs) to reduce trace/test noise from ARB_vertex_attrib_64bit VS input coverage.
- **Risks**:
  - Coverage regression: fp64 vertex input handling may break without CI signal.
  - Drift risk: if upstream Piglit changes related paths/targets, this patch may fail to apply cleanly.
  - False confidence: green CI can mask real regressions in `vs_in` fp64 behavior.
- **Study notes**:
  - Track why this disable exists (driver bug vs infrastructure issue) and add/locate issue reference if missing.
  - Verify whether disable is scoped to specific drivers/platforms; current patch appears broad.
  - Re-enable plan should include restoring both generation and sanity entry to recover minimal fp64 guardrails.

## `sources/graphics/mesa/.gitlab-ci/piglit/piglit-traces.sh`

- **Purpose**: End-to-end CI runner script for Piglit replay traces: environment setup, platform selection, sanity version check, sharded execution, result summarization, artifact/image upload, and failure reporting.
- **Important symbols/configuration**:
  - Core env: `PIGLIT_REPLAY_DESCRIPTION_FILE`, `PIGLIT_REPLAY_EXTRA_ARGS`, `__LD_LIBRARY_PATH`, `VK_DRIVER_FILES`.
  - Execution controls: `PIGLIT_OPTIONS`, `PIGLIT_TESTS`, `FDO_CI_CONCURRENT`, fixed `--timeout 300`.
  - Platform branching via `EGL_PLATFORM`, `PIGLIT_PLATFORM`, optional Weston startup.
  - Sharding via `CI_NODE_INDEX`/`CI_NODE_TOTAL` by generating `/tmp/case-list.txt`.
  - Version guard: `wflinfo ... | grep "Mesa $MESA_VERSION"` to ensure testing built Mesa, not system Mesa.
  - Post-processing: `piglit summary aggregate/console/html`, result filtering into `$RESULTSFILE`, HTML URL rewrite for images.
- **Dependencies**:
  - Sourced CI helpers: `${SCRIPTS_DIR}/setup-test-env.sh`, `/install/common/weston.sh`.
  - External tools: `piglit`, `apitrace`, `wflinfo`, `yq`, `ci-fairy`, `curl`, `sed`, `xargs`, `find`.
  - Optional services/binaries: `virgl_test_server`, S3-compatible endpoints, caching proxy envs.
- **Integration role**:
  - Central glue script between Mesa build artifacts (`install/`) and Piglit replay infrastructure in GitLab CI.
  - Produces machine-readable (`junit.xml`, `results.json.bz2`) and human-readable summaries; controls CI pass/fail (`exit 0/1`).
  - Uploads changed/failing PNG evidence to artifact storage/reference-image bucket logic.
- **Risks**:
  - Heavy `eval` usage (`RUN_CMD`, generated commands) increases quoting/injection fragility if env values are malformed.
  - Environment-coupled behavior: many branches depend on CI vars; missing vars can silently alter coverage/execution mode.
  - Version check strictness can fail on formatting variance in `wflinfo` output.
  - HTML rewrite assumes specific path patterns; format drift in Piglit output could break image links.
  - Cleanup `rm -rf replayer-db` and conditional result directory deletion can hinder postmortem reproducibility if debugging needs retained cache.
- **Study notes**:
  - Map required/optional env vars and defaults; this script’s behavior is highly parametric.
  - Validate shellcheck suppressions periodically; some may now be removable with safer quoting patterns.
  - Consider hardening around `eval` and case-list generation for reproducibility and safer argument handling.
  - Review upload policy branch (`pass` vs failing trace) to confirm expected retention and provenance model.

