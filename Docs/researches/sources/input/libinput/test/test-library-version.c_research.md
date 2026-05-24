# Research: sources/input/libinput/test/test-library-version.c

Source group: `group-022676-16208db8698c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libinput/test/test-gestures.c`
- **Purpose**: End-to-end gesture behavior validation for swipe/pinch/spread/hold/3-finger-drag paths, including capability gating, event ordering, cancellation semantics, and config APIs.
- **Important symbols/config**: `enum cardinal`, `enum hold_gesture_behaviour`, helpers like `test_gesture_swipe_*`, `test_gesture_pinch_*`, `test_gesture_spread`, `drain_cancelled_swipe_gesture`; heavy use of `litest_*` gesture/timing helpers; `RUNNING_ON_VALGRIND` skip for timing-sensitive unaccel test.
- **Dependencies**: `libinput` gesture APIs, `libevdev` capability/event-code checks, `litest` framework, optional valgrind runtime checks.
- **Integration role**: `TEST_COLLECTION(gestures)` is a major regression matrix with parameterized directions/finger counts/tap states; validates both physical-slot devices and BTN_TOOL-emulated finger counts.
- **Risks**: Timing-dependent paths (`timeout_*`) can be flaky on slow CI; multiple applicability skips reduce coverage on limited devices; one likely assertion typo in `gestures_swipe_3fg_unaccel` (`ux < dx` asserted twice, `uy < dy` not explicitly checked) weakens Y-axis validation.
- **Study notes**: Good reference for libinput gesture lifecycle contracts: `BEGIN -> UPDATE* -> END(cancelled?)`, hold-to-gesture transitions, and drag-lock arbitration with swipe/tap/scroll.

### `sources/input/libinput/test/test-keyboard.c`
- **Purpose**: Keyboard event semantics validation: seat-wide key count, release synthesis on device removal, key capability queries, frame ordering, repeat handling edge cases, and rollover behavior.
- **Important symbols/config**: `keyboard_seat_key_count`, `keyboard_ignore_no_pressed_release`, `keyboard_key_auto_release`, `keyboard_alt_printscreen`, `keyboard_nkey_rollover`; parameterized `nkeys`.
- **Dependencies**: `libinput` keyboard API, `libevdev` key tables/names/codes, `litest` context/device builders and assertions.
- **Integration role**: `TEST_COLLECTION(keyboard)` covers both device-backed and no-device synthetic contexts; protects ABI/behavior expected by compositors handling key state and synchronization.
- **Risks**: Kernel behavior assumptions (Alt+PrintScreen reshuffling, packet buffer sizing) may vary by kernel/input stack and can become brittle; obfuscation test only active under `EVENT_DEBUGGING`.
- **Study notes**: Strong examples of validating “state machine correctness” rather than only event presence, especially seat-count increments/decrements and synthetic release guarantees.

### `sources/input/libinput/test/test-library-version.c`
- **Purpose**: Sanity-check libtool version triplet format and compatibility invariants.
- **Important symbols/config**: `LIBINPUT_LT_VERSION`, parsed as `C:R:A`; assertions `C>=17`, `A>=7`, `C-A==10`, and not `R==0 && A==0`.
- **Dependencies**: C runtime `sscanf/assert`; compile-time version macro.
- **Integration role**: Tiny ABI guard test to catch incorrect version metadata in build/release artifacts.
- **Risks**: Hard-coded numeric constraints can fail on intentional versioning policy changes; requires updates when upstream compatibility rules evolve.
- **Study notes**: This is policy-as-test, not functionality; maintainers must revise assertions with any libtool policy shift.

### `sources/input/libinput/test/test-log.c`
- **Purpose**: Validate logging API defaults, handler invocation, priority filtering, and deduplicated warning behavior.
- **Important symbols/config**: `simple_log_handler`, `axisrange_warning_log_handler`, custom `libinput_interface` open/close hooks, `log_axisrange_warning`.
- **Dependencies**: `libinput_log_*` APIs, `litest` log capture/assertions, `libevdev` absinfo.
- **Integration role**: Ensures libinput emits expected diagnostics and respects priority/handler configuration, including “warn once per window” behavior.
- **Risks**: Tests rely on specific log message substrings (string fragility); assumption about `/dev/input/event0` existence in one test environment note.
- **Study notes**: Useful for understanding how to structure custom logging handlers and verify noisy-warning throttling.

### `sources/input/libinput/test/test-misc.c`
- **Purpose**: Cross-cutting API correctness tests: event type conversion/accessors, context refcounting, config status strings, timer warning paths, fd lifecycle corner cases, and udev absinfo overrides.
- **Important symbols/config**: `create_simple_test_device`, event conversion tests for pointer/key/touch/gesture/tablet/pad/switch, `fd_no_event_leak`, `timer_offset_bug_warning`, `timer_delay_bug_warning`, `udev_absinfo_override`.
- **Dependencies**: `libinput`, `libevdev/uinput`, `udev`, `litest`, timing helpers (`msleep`, timeout helpers).
- **Integration role**: Safety net for API invariants across many subsystems, especially “wrong accessor returns NULL” guarantees and log-detected timer regressions.
- **Risks**: Timing/log-message dependent tests can be flaky; fd reuse test is subtle and can break with backend implementation changes; relies on specific synthetic devices.
- **Study notes**: Best file for learning libinput event object model and base-event conversion contracts.

### `sources/input/libinput/test/test-pad.c`
- **Purpose**: Tablet pad behavior coverage: capability detection, button numbering/mapping, mode groups, ring/strip/dial semantics, left-handed transforms, pad keys, and send-events disablement.
- **Important symbols/config**: `pad_*` tests, helpers `pad_has_groups`, `pad_has_keys`, `pad_key_down/up`; compile-time branches on `HAVE_LIBWACOM` and `HAVE_LIBWACOM_BUTTON_MODESWITCH_MODE`.
- **Dependencies**: `libinput` tablet pad API, `libevdev`, optional `libwacom`, `litest`.
- **Integration role**: Verifies high-level pad abstractions remain stable despite differing hardware mappings and optional libwacom metadata.
- **Risks**: Behavior differs significantly with/without libwacom; rounding/quantization assumptions in ring/strip tests may be hardware-sensitive; some tests effectively no-op when libwacom unavailable.
- **Study notes**: Good map of how raw evdev codes become pad button indices/modes and how mode-toggle buttons alter per-group mode state.

### `sources/input/libinput/test/test-path.c`
- **Purpose**: Path backend lifecycle tests: context creation, invalid path handling, add/remove behavior, suspend/resume flows, seat naming changes, and ignored-device filtering.
- **Important symbols/config**: counting `libinput_interface`, `path_*` tests for double suspend/resume/remove idempotence, `path_seat_change`, `path_seat_recycle`.
- **Dependencies**: `libinput_path_*` APIs, `libevdev_uinput`, `litest`, filesystem/syscalls.
- **Integration role**: Protects core path backend contract used by non-udev integrations and test harnesses.
- **Risks**: Depends on `/dev/uinput` and device node behavior; race-prone areas around suspend/resume and dynamic remove during resume; string/path edge tests rely on OS path semantics.
- **Study notes**: Strong reference for expected event sequences around add/remove and suspend/resume, including failure rollback behavior.

### `sources/input/libinput/test/test-plugins-lua.c`
- **Purpose**: Validate Lua plugin subsystem: load/registration rules, sandboxing, logging, timers, frame hooks, device metadata APIs, feature toggles, timeout enforcement, and binary Lua rejection.
- **Important symbols/config**: `_litest_write_plugin`, `libinput_plugin_system_load_plugins`, many `lua_*` tests; enums `content`, `connect_error`, `when`; precompiled bytecode fixture `binary_lua_plugin`.
- **Dependencies**: plugin-enabled `libinput`, `litest` logcapture/device helpers, tempdir/util helpers (`util-files`, `util-strings`, `util-time`), valgrind flag in timeout assertions.
- **Integration role**: Regression suite for new plugin API surface and security boundaries (disabled globals, no precompiled bytecode, execution timeout unload).
- **Risks**: High timing sensitivity (`timer`, `plugin timeout ~1s`), string-based log matching fragility, filesystem IO assumptions for temp plugin files; behavior varies with log priority.
- **Study notes**: This file is the clearest executable spec of plugin API contracts: registration/version negotiation, event hook signatures, permitted Lua environment, and safety controls (timeouts, sandbox, feature-disable hooks).

