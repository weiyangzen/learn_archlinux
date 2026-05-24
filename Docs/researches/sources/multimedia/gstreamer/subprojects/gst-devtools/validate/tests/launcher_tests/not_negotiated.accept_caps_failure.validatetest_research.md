# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/tests/launcher_tests/not_negotiated.accept_caps_failure.validatetest

Source group: `group-023783-5a723307e3a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `appsink_forward.validatetest`
- **Purpose:** Validates bidirectional sample forwarding across pipelines (`appsink -> appsrc`) and scenario coordination of main + subpipelines.
- **Key symbols/config:** `appsrc_props` global low-latency/live settings; two `create-sub-pipeline` blocks (`source`, `selector`); `appsink-forward-to-appsrc` actions; `validateflow` checksums on `source-sink:sink` and `selector-sink:sink`.
- **Dependencies:** GStreamer elements `appsrc/appsink`, `videotestsrc`, `videoconvert`, `input-selector`, `timeoverlay`; validate scenario actions for subpipeline lifecycle.
- **Integration role:** Exercises launcher DSL support for cross-pipeline forwarding and end-to-end buffer-flow validation while ignoring non-deterministic events (`tag`, `stream-start`).
- **Risks:** Feedback-chain timing/backpressure (`drop=true`, `max-buffers`), and fragile pad naming assumptions in `validateflow`.
- **Study notes:** Confirm whether forwarding introduces implicit segment/event rewriting and how `handle-segment-change=true` affects correctness.

## `check_set_prop_never_called_error.validatetest`
- **Purpose:** Negative test for `set-property` action mismatch leading to an unfinished scenario expectation.
- **Key symbols/config:** Pipeline is `fakesrc ! fakesink`; action targets `target-element-factory-name=capsfilter`; expected issue `scenario::not-ended`.
- **Dependencies:** Scenario engine’s element lookup and issue reporting.
- **Integration role:** Guards error-path behavior when scripted actions cannot be applied to pipeline content.
- **Risks:** Test is tightly coupled to exact issue-id/termination semantics.

## `check_set_props_and_time_props.validatetest`
- **Purpose:** Verifies timed and immediate property mutation on compositor sink pads.
- **Key symbols/config:** `set-timed-value-properties` at `timestamp=0.0` and `1.0` using `GstTriggerControlSource` + `direct-absolute`; `crank-clock`; `check-properties`; `set-properties` including `c::latency`.
- **Dependencies:** `compositor` controllable properties, validate clock-driving actions.
- **Integration role:** Covers property control-source plumbing and deterministic timeline checks in launcher scenarios.
- **Risks:** Time-sensitive checks can be brittle across clock behavior/backend differences.
- **Study notes:** Clarify float-vs-int handling for `latency=50.0` and timestamp precision semantics.

## `foreach.validatetest`
- **Purpose:** Tests `foreach` loop expansion, expression substitution, and action call accounting.
- **Key symbols/config:** Range syntax `n=[start,end]`; deliberate failing `check-position` in first loop; `priv_check-action-type-calls` verifies cumulative counts.
- **Dependencies:** Scenario expression engine (`expr(...)`, `$(position)`, loop vars), seek/check actions.
- **Integration role:** Validates iterator semantics and internal action dispatch metrics.
- **Risks:** Range inclusivity/exclusivity is non-obvious; expected failure regexes are exact-string sensitive.
- **Study notes:** Current behavior appears end-exclusive (`[0,2]` => 2 iterations).

## `foreach_array.validatetest`
- **Purpose:** Validates `foreach` over explicit value arrays and string/enum coercion.
- **Key symbols/config:** `pattern=<green, blue>`, then numeric-like values `<1, 3, 5>`, then `<blue, white, black>`; property checks use canonical names (`Blue`, `Green`, `100% Black`).
- **Dependencies:** `videotestsrc::pattern` enum mapping and launcher interpolation.
- **Integration role:** Ensures array iteration and value normalization into GObject enum/string forms.
- **Risks:** Locale/canonicalization differences could alter expected property string rendering.
- **Study notes:** Good reference for enum alias handling and escaped `%` expectations.

## `foreach_deep.validatetest`
- **Purpose:** Stress-tests nested `foreach` subaction-depth tracking and expected failure reporting.
- **Key symbols/config:** Multi-level loops (`i/j/k/l`), `priv_check-subaction-level`, intentional mismatches expecting `level` errors, plus initial failing position checks.
- **Dependencies:** Internal scenario executor stack-depth bookkeeping.
- **Integration role:** Regression coverage for nested action context propagation.
- **Risks:** Highly coupled to internal depth numbering; likely to break on executor refactors without behavioral regression.
- **Study notes:** Use alongside executor code to document formal definition of “subaction level”.

## `foreach_repeat.validatetest`
- **Purpose:** Verifies `foreach` with `repeat` and combined repeat + range-variable behavior.
- **Key symbols/config:** `repeat="max(1, 2)"`; string-form actions; second loop with `repeat=2` and `pattern=[0, 10, 5]`; call-count assertions.
- **Dependencies:** Expression evaluator, repeat loop expansion, range parsing.
- **Integration role:** Confirms repeat semantics and variable substitution across mixed loop forms.
- **Risks:** `pattern=[0,10,5]` interpretation is subtle; call counts imply specific range semantics.
- **Study notes:** Infer end-exclusive stepped range behavior from expected totals.

## `meson.build`
- **Purpose:** Registers launcher test suite in Meson when `launcher` is available.
- **Key symbols/config:** Test name `validate/launcher_tests`; environment isolation (`GST_PLUGIN_*`, `GST_REGISTRY`, `GST_STATE_IGNORE_ELEMENTS`); runner args include `test_validate.py` and `--validate-tools-path`.
- **Dependencies:** Meson, validate launcher binary, plugin scanner path.
- **Integration role:** Build/test harness entrypoint wiring scenario files into CI.
- **Risks:** Environment-path misconfiguration can hide plugins or create false negatives.
- **Study notes:** Registry path is per-build-dir, reducing cross-test contamination.

## `multipipe.validatetest`
- **Purpose:** Validates multi-pipeline orchestration, including push from subpipeline `appsink` into main pipeline `appsrc`.
- **Key symbols/config:** Shared `appsrc_props`; `create-sub-pipeline` with `ignore-eos=true`; `run-on-sub-pipeline` seeks; two `foreach` push batches; `appsrc-eos` finalization.
- **Dependencies:** Subpipeline control actions, `appsrc-push`, seek handling.
- **Integration role:** Integration test for data handoff plus control-plane commands across pipeline boundaries.
- **Risks:** Depends on sample availability/order after seeks; potential flakiness from timing and buffer drop settings.
- **Study notes:** Good specimen for sequencing rules between `play`, seek, and cross-pipeline pushes.

## `not_negotiated.accept_caps_failure.validatetest`
- **Purpose:** Ensures NOT_NEGOTIATED bus error is surfaced and matched when caps are incompatible.
- **Key symbols/config:** Contradictory audio channel masks/channels through `capsfilter`; expected critical issue summary/details regex.
- **Dependencies:** GStreamer caps negotiation and validate issue mapping.
- **Integration role:** Canonical negotiation-failure regression case.
- **Risks:** Regex expectations may need updates if negotiation diagnostics wording changes.

## `overrides.validatetest`
- **Purpose:** Tests issue severity override behavior in scenario metadata.
- **Key symbols/config:** `overrides` changes severity for `runtime::not-negotiated` and `scenario::not-ended` to warning; invalid `cf::caps="audio/x-raw"` in video chain; `wait` for error message.
- **Dependencies:** Override engine, runtime error emission, state transitions.
- **Integration role:** Confirms policy-layer remapping of issue severity independent of raw runtime failure.
- **Risks:** Relies on specific issue-id taxonomy stability.

## `run_command_with_envvars.validatetest`
- **Purpose:** Verifies `run-command` action passes environment variables correctly.
- **Key symbols/config:** Inline Python assertion on `ENVVAR_CHECK`; `env=[vars, ENVVAR_CHECK="set"]`; `ignore-eos=true`.
- **Dependencies:** Host `python3`, launcher subprocess execution with env injection.
- **Integration role:** Coverage for external command integration hooks inside scenarios.
- **Risks:** External interpreter availability can make test environment-dependent.

## `simple_interlaced_action.validatetest`
- **Purpose:** Basic sanity check for `appsrc-push` from file input and action accounting.
- **Key symbols/config:** Pipeline `appsrc ! typefind ! fakesink`; pushes current `.validatetest` file into `src`; verifies one `appsrc-push`; sends `appsrc-eos`.
- **Dependencies:** File path vars (`$(test_dir)`, `$(test_name)`), appsrc push action.
- **Integration role:** Minimal reproducible path for scripted data injection.
- **Risks:** Depends on file readability/path expansion correctness.

## `simple_repeat.validatetest`
- **Purpose:** Tests action-level `repeat` on `seek` plus flow validation config.
- **Key symbols/config:** `seek ... repeat=10`; `priv_check-action-type-calls`; `check-position=1.0`; `validateflow` checksum on `sink:sink`.
- **Dependencies:** Seek repeat expansion, position tracking, validateflow module.
- **Integration role:** Regression guard for repeated-action machinery and resulting timeline.
- **Risks:** Position exactness can be timing/backend sensitive.

## `test_validate.py`
- **Purpose:** Python test-suite bootstrap for launcher-based GstValidate tests.
- **Key symbols/config:** `TEST_MANAGER="validate"`; `get_pipelines()` defines two NOT_NEGOTIATED pipeline cases with expected issues/return code `18`; `setup_tests()` registers scenario `play_15s`, pipeline generator, and `GstValidateSimpleTestsGenerator`.
- **Dependencies:** `launcher.apps.gstvalidate`, launcher test manager interfaces, local scenario directory.
- **Integration role:** Central glue connecting declarative `.validatetest` files and pipeline tests into one runnable suite.
- **Risks:** Hardcoded expected return codes/messages may drift with validator behavior.
- **Study notes:** This file is the primary entrypoint to understand how launcher discovers and schedules these tests.

