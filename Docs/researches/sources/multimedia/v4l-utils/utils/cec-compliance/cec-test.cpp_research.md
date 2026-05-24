# Research: sources/multimedia/v4l-utils/utils/cec-compliance/cec-test.cpp

Source group: `group-026295-6622a36668bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/v4l-utils/utils/cec-compliance/cec-test.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/v4l-utils/utils/cec-compliance/cec-test.cpp)

- **Purpose**: Main remote-device compliance test suite for HDMI-CEC behavior. Defines many feature-level subtests, aggregates them into a registry, and executes them per local/remote logical address pair.
- **Key symbols and structure**:
  - `remote_test` groups feature name, tag mask, and `vec_remote_subtests`.
  - Large set of test functions (`system_info_*`, `core_*`, `deck_ctl_*`, `routing_control_*`, etc.) each returning framework result codes (`OK`, `FAIL`, `OK_NOT_SUPPORTED`, `FAIL_CRITICAL`, etc.).
  - `tests[]` is the canonical ordered feature matrix used by runner logic.
  - `collectTests()`, `listTests()`, `setExpectedResult()` handle CLI-facing test discovery/expectation mapping.
  - `testRemote()` is the orchestration loop: power-state prep, preconditions, per-subtest mode setup, execution, expected-result comparison, reporting, and critical-stop behavior.
- **Important configuration/behavior knobs**:
  - Tag filtering via `test_tags` and `tests[].tags`.
  - CEC version gates (`for_cec20`, explicit `cec_version` checks, `fail_on_test_v2`).
  - Logical-address applicability via `la_mask`.
  - Interactive mode prompts (`question`, `interactive_info`) vs non-interactive presumptive outcomes.
  - Timeouts (`long_timeout`, explicit milliseconds, sleep-based waits).
- **Dependencies**:
  - Strongly coupled to `cec-compliance.h` framework utilities/macros (`transmit_timeout`, `fail_on_test`, `mode_set_initiator`, `util_receive`, status parsing helpers).
  - Relies on Linux CEC uAPI/ioctls (`CEC_TRANSMIT`, `CEC_RECEIVE`, `CEC_S_MODE`, `CEC_ADAP_G_LOG_ADDRS`) and libcec message helpers (`cec_msg_*`, `cec_ops_*`).
  - Uses global/shared runner state (`warnings`, `mapTests`, `mapTestsNoWarnings`).
- **Integration role**:
  - This file is the central “feature compliance matrix” for `cec-compliance`; companion files (`cec-test-power.cpp`, `cec-test-audio.cpp`, `cec-test-tuner-record-timer.cpp`, etc.) provide additional subtest vectors referenced here.
  - Acts as the bridge between low-level CEC message primitives and high-level pass/fail compliance reporting.
- **Risks and edge cases**:
  - Spec drift risk: comments explicitly note assumptions tied to CEC 2.0 and fixed opcode ranges.
  - Flakiness risk from timing/sleep-based assertions and standby wake delays.
  - Interactive tests can produce ambiguous/non-reproducible outcomes.
  - Some checks assume device media/state availability (e.g., deck tests), which may vary in lab runs.
  - Global mutable state/maps can complicate reuse/threaded execution.
- **Study notes**:
  - Start from `tests[]` and `testRemote()` to understand execution flow.
  - Then inspect a representative feature cluster (`system_info_*`, `deck_ctl_*`) to learn result semantics.
  - Track `OK_*` variants carefully; they encode “supported/refused/presumed/not applicable” distinctions, not just binary pass/fail.

## [sources/multimedia/v4l-utils/utils/cec-compliance/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/v4l-utils/utils/cec-compliance/meson.build)

- **Purpose**: Meson build definition for the `cec-compliance` utility binary and its manpage registration.
- **Important symbols/configuration**:
  - `cec_compliance_sources`: explicit source list, including `cec-test.cpp` plus feature-specific test translation units.
  - `cec_compliance_deps`: links against `dep_libcecutil` and `dep_librt`.
  - `executable('cec-compliance', ...)`: installs binary and uses shared include dir `v4l2_utils_incdir`.
  - `man_pages += [[ ..., 'cec-compliance', 1 ]]`: adds section-1 manpage metadata.
- **Dependencies/integration role**:
  - Integrates this tool into the broader v4l-utils Meson project.
  - Build graph indicates modularization across multiple `cec-test-*.cpp` files compiled into one executable.
- **Risks**:
  - Source list is manual; new test files must be added explicitly or they won’t build.
  - Dependency names (`dep_libcecutil`, `dep_librt`) assume upstream Meson variables are defined consistently.
- **Study notes**:
  - Use this file as the authoritative compile-unit map when tracing where specific test vectors are defined.
  - Cross-check with `tests[]` in `cec-test.cpp` to ensure referenced subtest vectors are present in listed source files.

