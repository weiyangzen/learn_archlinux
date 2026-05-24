# Research: sources/multimedia/v4l-utils/utils/cec-compliance/cec-test-tuner-record-timer.cpp

Source group: `group-026294-6f33e0fb838b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/utils/cec-compliance/cec-compliance.1.in`
- **Purpose:** Manpage template for `cec-compliance`; documents workflow, outcomes, and CLI surface for remote-device and adapter API compliance testing.
- **Important symbols/config:** Option taxonomy (device selection, test selection, interactive mode, `--expect`, timing, tracing, warnings/fail-fast); result classes (`OK`, `OK (Not Supported)`, `OK (Presumed)`, etc.); dependency on `cec-ctl` preconfiguration and recommended `cec-follower`.
- **Dependencies:** Built/manpage-substituted via `@MAN_PACKAGE_VERSION@`; semantically coupled to actual option parser and test names in `cec-compliance.cpp`.
- **Integration role:** User-facing contract for CI scripts and manual lab validation (especially `--list-tests` + `--expect` flows).
- **Risks:** Doc drift risk is high due to many options/features; e.g. naming mismatches can occur (`dynamic audio` wording vs code option naming style).
- **Study notes:** Treat as normative UX spec, but always cross-check options/results against parser + test registry in code.

### `sources/multimedia/v4l-utils/utils/cec-compliance/cec-compliance.cpp`
- **Purpose:** Main executable entrypoint: parses CLI, opens CEC device, discovers topology, runs adapter/remote/fuzz tests, and emits summary/exit code.
- **Important symbols/config:** `Option` enum + `long_options`; global runtime flags (`show_info`, `show_warnings`, `exit_on_fail`, `reply_threshold`, `long_timeout`); `test_tags` bitmask composition; result accounting (`tests_total/tests_ok/app_result`).
- **Dependencies:** Linux CEC ioctls (`CEC_*`), libCEC helper funcs (`cec_msg_*`, `cec_ops_*`, `cec_*2s`), test modules via declarations in `cec-compliance.h` (`testAdapter`, `testRemote`, `testFuzzing`, etc.).
- **Integration role:** Central orchestrator and shared transport utility layer (`cec_named_ioctl`, `transmit_timeout`, `util_receive`, topology probing) used by all feature test files.
- **Risks:**  
  - Heavy global state increases coupling and makes behavior order-sensitive.  
  - Kernel-version/device quirks require workarounds (e.g., TX status bug path), so regressions may be environment-specific.  
  - Option/docs drift possible due to large switch/bitmask mapping.
- **Study notes:** Start from `main()` flow, then `transmit_timeout()` and `cec_named_ioctl()` to understand all test behavior and status classification semantics.

### `sources/multimedia/v4l-utils/utils/cec-compliance/cec-compliance.h`
- **Purpose:** Shared contract/header for all compliance modules: tags, result codes, node/remote state model, helper macros, and test function declarations.
- **Important symbols/config:**  
  - Tag bitmasks (`TAG_*`, `TAG_ALL`, `TAG_INTERACTIVE`) drive test selection.  
  - `remote` and `node` structs are the cross-test state backbone.  
  - Result constants (`OK_*`, `FAIL_*`, `NOTAPPLICABLE`) and logging/assertion macros (`fail_on_test`, `warn`, `fail_or_warn`).
- **Dependencies:** Linux CEC headers and v4l-utils CEC helper headers (`linux/cec-funcs.h`, `cec-info.h`, `cec-htng-funcs.h`).
- **Integration role:** Defines the shared behavioral vocabulary across all test compilation units.
- **Risks:**  
  - Macro-based control flow can obscure returns/exits and complicate debugging.  
  - Shared mutable `remote/node` fields can leak assumptions between subtests.
- **Study notes:** Learn macros first (`fail_on_test`, `fail_on_test_v2`, `unrecognized_op`) since they encode most pass/fail logic patterns.

### `sources/multimedia/v4l-utils/utils/cec-compliance/cec-test-adapter.cpp`
- **Purpose:** Validates local CEC adapter API/ioctl behavior, including modes, TX/RX semantics, queue behavior, and event signaling.
- **Important symbols/config:** `testCap`, `testInvalidIoctls`, `testAdapLogAddrs`, `testTransmit`, `testReceive`, `testNonBlocking`, `testModes`, `testLostMsgs`; queue constants (`CEC_MAX_MSG_TX_QUEUE_SZ`, `CEC_MAX_MSG_RX_QUEUE_SZ`); `tx_ok_retry_mask`.
- **Dependencies:** Strictly tied to kernel CEC API contracts and device capabilities flags (`CEC_CAP_*`), with special branches for vivid.
- **Integration role:** Called by `--test-adapter`; establishes whether adapter stack is trustworthy before remote feature compliance interpretation.
- **Risks:**  
  - Timing/queue tests are sensitive to scheduler, bus conditions, and driver implementation details.  
  - Root privilege gates monitor-mode paths, so coverage varies by execution context.
- **Study notes:** `testLostMsgs()` is key: it stress-tests RX/TX queues and indirectly checks signal free time behavior.

### `sources/multimedia/v4l-utils/utils/cec-compliance/cec-test-audio.cpp`
- **Purpose:** Implements Dynamic Auto Lipsync, ARC, System Audio Control, and Audio Rate Control remote subtests.
- **Important symbols/config:** SAD parsing/format decoding (`short_audio_desc`, `sad_decode`, `short_audio_desc2s`); ARC topology helpers (`pa_common_mask`, `pa_are_adjacent`, `pa_is_upstream_from`); exported subtest vectors (`dal_subtests`, `arc_subtests`, `sac_subtests`, `audio_rate_ctl_subtests`).
- **Dependencies:** CEC opcode encode/decode helpers and remote capability bits (`cec_version`, feature flags from Report Features).
- **Integration role:** Supplies feature-specific subtest suites consumed by central test runner/tag selection.
- **Risks:**  
  - Many branches depend on topology and device role classification; wrong physical-address assumptions can cause false negatives.  
  - Several tests are “presumed”/behavioral (timing or side-effect based), so determinism is limited.
- **Study notes:** Track how CEC 2.0 mandatory checks are encoded via `fail_on_test_v2`; this file is a good example of version-gated compliance logic.

### `sources/multimedia/v4l-utils/utils/cec-compliance/cec-test-fuzzing.cpp`
- **Purpose:** Infinite fuzz loop sending randomized CEC payloads to a remote logical address until an error occurs.
- **Important symbols/config:** `testFuzzing(node, me, la)`; random opcode/length generation; skips `CEC_MSG_STANDBY`; periodic sanity probe every 10 cases via `Get CEC Version`.
- **Dependencies:** Requires previously discovered remote state (`vendor_id`, standby/power-status hints) and robust transmit path.
- **Integration role:** Optional stress mode (`--test-fuzzing`) for robustness testing beyond structured compliance.
- **Risks:**  
  - Non-terminating by design; unsuitable for unattended CI without wrapper timeout.  
  - Can destabilize DUT behavior/state; assumes device should be awake.
- **Study notes:** Useful for fault-injection campaigns, but isolate from normal compliance runs and capture logs externally.

### `sources/multimedia/v4l-utils/utils/cec-compliance/cec-test-power.cpp`
- **Purpose:** Power-related feature tests: power status, one-touch-play, standby/resume transitions, wakeup behavior, and some interactive verification flows.
- **Important symbols/config:** `util_interactive_ensure_power_state`, `standby_resume_*`, `power_state_transitions`; long timeout dependence (`long_timeout`), poll interval (`SLEEP_POLL_POWER_STATUS`); exported vectors (`power_status_subtests`, `one_touch_play_subtests`, `standby_resume_subtests`).
- **Dependencies:** CEC power/status opcodes, raw transmit behavior for unregistered LA wakeup paths, and physical bus behavior (HPD/ENONET handling).
- **Integration role:** Handles high-impact stateful scenarios that gate many other feature assumptions (standby state, wake-up capability).
- **Risks:**  
  - Most environment-sensitive module (device latency, HPD quirks, vendor behavior, kernel backport differences).  
  - Interactive branches can be required for conclusive validation; non-interactive often yields `OK_PRESUMED`.
- **Study notes:** Understand fallback wakeup sequence (`Image View On` → `Text View On` → RC power) and why standby tests may temporarily mark failures as warnings in transitional states.

### `sources/multimedia/v4l-utils/utils/cec-compliance/cec-test-tuner-record-timer.cpp`
- **Purpose:** Implements Tuner Control, One Touch Record, and Timer Programming compliance subtests.
- **Important symbols/config:** service logging/validation (`log_tuner_service`), record request helpers (`one_touch_rec_on_send`), timer validation helpers (`timer_status_is_valid`, `timer_has_error`, overlap/error generators); exported vectors (`tuner_ctl_subtests`, `one_touch_rec_subtests`, `timer_prog_subtests`).
- **Dependencies:** Deeply dependent on CEC service ID/data-structure semantics and recorder/tuner emulation expectations (often aligned with `cec-follower` behavior).
- **Integration role:** Provides complex scenario-based subtests for recording and scheduling features, including negative/invalid operand checks.
- **Risks:**  
  - Calendar/time-based timer tests can be timezone/clock sensitive.  
  - Assumes realistic tuner/recorder support; many real devices may return partial support or vendor-specific behavior.
- **Study notes:** This file is a strong reference for operand-level validation rules (digital/analog service IDs, timer fields, overlap/error status handling).

