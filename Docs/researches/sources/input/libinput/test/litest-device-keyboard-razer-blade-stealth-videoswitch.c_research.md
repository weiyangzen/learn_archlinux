# Research: sources/input/libinput/test/litest-device-keyboard-razer-blade-stealth-videoswitch.c

Source group: `group-022673-deda6e93f649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/test/.clang-tidy`
- **Purpose:** Local static-analysis overrides for test code.
- **Important symbols/config:** `InheritParentConfig: true`; disables `clang-analyzer-security.FloatLoopCounter` and `clang-analyzer-optin.performance.Padding`.
- **Dependencies/integration:** Extends parent `.clang-tidy`; only affects this subtree.
- **Risks/study notes:** Keeps tests practical, but can hide real regressions if production code drifts into test dirs.

## `sources/input/libinput/test/50-litest.conf`
- **Purpose:** Xorg snippet to ignore litest-created devices.
- **Important symbols/config:** `MatchProduct "litest"` + `Option "Ignore" "on"`.
- **Dependencies/integration:** Consumed by `xorg.conf.d`; aligns with test-suite safety model.
- **Risks/study notes:** Overbroad product match could hide unrelated devices named similarly.

## `sources/input/libinput/test/build-cxx.cc`
- **Purpose:** Build-only smoke test for C++ compilation against `libinput.h`.
- **Important symbols/config:** Includes `<libinput.h>`, trivial `main`.
- **Dependencies/integration:** Validates header C++ compatibility in CI.
- **Risks/study notes:** No runtime coverage; only compile/link surface is tested.

## `sources/input/libinput/test/build-pedantic.c`
- **Purpose:** Build-only C pedantic check against `libinput.h`.
- **Important symbols/config:** Includes `<libinput.h>`, trivial `main`.
- **Dependencies/integration:** Compiler-warning gate for strict C modes.
- **Risks/study notes:** Zero behavioral validation.

## `sources/input/libinput/test/check-leftover-udev-rules.sh`
- **Purpose:** Detect leaked litest udev/hwdb artifacts after tests.
- **Important symbols/config:** Checks `/run/udev/rules.d/*litest*.rules` and `/etc/udev/hwdb.d/*litest*REMOVEME*.hwdb`; exits `1` if found.
- **Dependencies/integration:** Shell + filesystem state; used as cleanup guard.
- **Risks/study notes:** Pattern-based check can miss differently named leftovers.

## `sources/input/libinput/test/generate-gcov-report.sh`
- **Purpose:** Aggregate `.gcov` files and emit a plain-text coverage summary.
- **Important symbols/config:** Args: `<rel-target-dir> <srcdir>...`; runs `gcov` on matching `.gcda`; computes hit/miss percentages.
- **Dependencies/integration:** Relies on `gcov`, `find`, `grep`, `wc`, `mv`; post-test reporting utility.
- **Risks/study notes:** Integer division; zero-total edge case can fail; shell backticks and glob behavior are brittle.

## `sources/input/libinput/test/helper-copy-and-exec-from-tmp.sh`
- **Purpose:** Execute a binary from a temporary copied path.
- **Important symbols/config:** `mktemp`, `cp`, `chmod +x`, forwards args, preserves exit code.
- **Dependencies/integration:** Useful when original path constraints affect execution.
- **Risks/study notes:** No trap for cleanup on signal/crash; leaves temp file in abnormal exits.

## `sources/input/libinput/test/libinput-test-suite.man`
- **Purpose:** Man page for `libinput test-suite`.
- **Important symbols/config:** Documents filters, jobs, root requirement, file modifications, and safety warnings.
- **Dependencies/integration:** Distribution/user documentation tied to runtime behavior.
- **Risks/study notes:** Explicitly warns of data-loss risk and host-side system modifications.

## `sources/input/libinput/test/litest-device-absinfo-override.c`
- **Purpose:** Fixture to validate `EVDEV_ABS_*` udev override parsing/application.
- **Important symbols/config:** `TEST_DEVICE(LITEST_ABSINFO_OVERRIDE)`; `udev_properties` define `EVDEV_ABS_00/01/35/36`.
- **Dependencies/integration:** Registered through litest device catalog; used by absinfo override tests.
- **Risks/study notes:** Marked `LITEST_IGNORED`; only meaningful in targeted tests.

## `sources/input/libinput/test/litest-device-acer-hawaii-keyboard.c`
- **Purpose:** Realistic internal keyboard capability map fixture.
- **Important symbols/config:** Large `EV_KEY` matrix; `LITEST_ACER_HAWAII_KEYBOARD`, feature `LITEST_KEYS`.
- **Dependencies/integration:** Exercises keyboard classification and key handling breadth.
- **Risks/study notes:** Huge static map can stale against kernel keycode evolution.

## `sources/input/libinput/test/litest-device-acer-hawaii-touchpad.c`
- **Purpose:** Clickpad touchpad fixture for Acer Hawaii combo device.
- **Important symbols/config:** Custom `down/move` sequences; abs ranges/resolution; features `TOUCHPAD|CLICKPAD|BUTTON`.
- **Dependencies/integration:** Feeds gesture/touchpad pipelines with realistic MT events.
- **Risks/study notes:** Duplicated `BTN_TOOL_QUINTTAP` declaration in `events` is odd but usually harmless.

## `sources/input/libinput/test/litest-device-aiptek-tablet.c`
- **Purpose:** Tablet fixture with imperfect real-device behavior.
- **Important symbols/config:** Custom proximity in/out/motion; forced pressure reset on prox-out; `LITEST_FORCED_PROXOUT`.
- **Dependencies/integration:** Tests robustness against inconsistent tablet signaling.
- **Risks/study notes:** Comments acknowledge uncertainty of real hardware behavior.

## `sources/input/libinput/test/litest-device-alps-3fg.c`
- **Purpose:** Emulate ALPS “announces 4 slots but effectively 2” behavior.
- **Important symbols/config:** Private `struct alps`; overrides `touch_down/move/up`; manual `SYN_REPORT` flushes.
- **Dependencies/integration:** Stress-tests slot accounting and BTN_TOOL state handling.
- **Risks/study notes:** Stateful logic (`active_touches`, `first/second`) is error-prone if callbacks diverge.

## `sources/input/libinput/test/litest-device-alps-dualpoint.c`
- **Purpose:** Semi-MT ALPS dualpoint fixture with quirk injection.
- **Important symbols/config:** `INPUT_PROP_SEMI_MT`; `quirk_file` sets `ModelTouchpadVisibleMarker=1`.
- **Dependencies/integration:** Validates quirk-driven model changes and semi-MT handling.
- **Risks/study notes:** Pressure defaults are synthetic; may not reflect all hardware revisions.

## `sources/input/libinput/test/litest-device-alps-semi-mt.c`
- **Purpose:** Baseline ALPS semi-MT touchpad fixture.
- **Important symbols/config:** Semi-MT props + pressure default callback.
- **Dependencies/integration:** Generic regression target for semi-MT code paths.
- **Risks/study notes:** Similar to dualpoint fixture; easy to duplicate test coverage unintentionally.

## `sources/input/libinput/test/litest-device-anker-mouse-kbd.c`
- **Purpose:** Keyboard/control interface of a composite mouse device.
- **Important symbols/config:** Very broad key set + odd abs axes; features `LITEST_KEYS|LITEST_WHEEL`.
- **Dependencies/integration:** Exercises hybrid HID parsing and nonstandard report maps.
- **Risks/study notes:** Artificially reduced slot count documents kernel uinput constraints.

## `sources/input/libinput/test/litest-device-apple-appletouch.c`
- **Purpose:** Apple one-button touchpad model fixture.
- **Important symbols/config:** Single-touch-ish touchpad with pressure; `quirk_file` sets `ModelAppleTouchpadOneButton=1`.
- **Dependencies/integration:** Validates Apple-specific button/quirk paths.
- **Risks/study notes:** Quirk-dependent behavior; tests can fail if quirk parser semantics change.

## `sources/input/libinput/test/litest-device-apple-internal-keyboard.c`
- **Purpose:** Internal Apple keyboard capability map.
- **Important symbols/config:** Extensive key + LED + scan codes; `LITEST_KEYS`.
- **Dependencies/integration:** Coverage for laptop-internal keyboard tagging/handling.
- **Risks/study notes:** Static event table maintenance burden is high.

## `sources/input/libinput/test/litest-device-apple-magicmouse.c`
- **Purpose:** Hybrid relative mouse + multitouch surface fixture.
- **Important symbols/config:** MT down/move templates; forced `MOUSE_DPI=1000` udev property.
- **Dependencies/integration:** Tests mixed rel + touch behavior and DPI-derived logic.
- **Risks/study notes:** Explicit DPI override intentionally diverges from some upstream defaults.

## `sources/input/libinput/test/litest-device-asus-rog-gladius.c`
- **Purpose:** Secondary event node of a gaming mouse exposing keyboard-like controls.
- **Important symbols/config:** Massive key table plus rel axes; features include keys/wheel/relative.
- **Dependencies/integration:** Validates composite interfaces beyond simple mouse semantics.
- **Risks/study notes:** Large synthetic map may include rarely-used codes with limited runtime relevance.

## `sources/input/libinput/test/litest-device-atmel-hover.c`
- **Purpose:** Hover-capable touchpad fixture.
- **Important symbols/config:** Includes `ABS_MT_DISTANCE` and pressure; custom up events preserve hover semantics.
- **Dependencies/integration:** Exercises hover transitions and clickpad behavior.
- **Risks/study notes:** Hover state transitions are timing-sensitive in higher-level tests.

## `sources/input/libinput/test/litest-device-bcm5974.c`
- **Purpose:** Apple bcm5974 clickpad fixture with orientation/ellipse axes.
- **Important symbols/config:** `ABS_MT_ORIENTATION`, `TOUCH_MAJOR/MINOR`; feature `LITEST_APPLE_CLICKPAD`.
- **Dependencies/integration:** Core regression target for Apple touchpad processing.
- **Risks/study notes:** Orientation defaults rely on zeroed callback behavior; subtle interpretation changes can regress.

## `sources/input/libinput/test/litest-device-calibrated-touchscreen.c`
- **Purpose:** Precalibrated touchscreen fixture.
- **Important symbols/config:** `LIBINPUT_CALIBRATION_MATRIX` and `WL_OUTPUT` udev props; feature `LITEST_PRECALIBRATED`.
- **Dependencies/integration:** Tests calibration ingestion and output-scoped mapping.
- **Risks/study notes:** Matrix is synthetic; only parse/apply paths are validated.

## `sources/input/libinput/test/litest-device-cyborg-rat-5.c`
- **Purpose:** Gaming mouse fixture with extra buttons.
- **Important symbols/config:** Includes uncommon button codes `0x118..0x11a`; rel wheel.
- **Dependencies/integration:** Validates button classification beyond 3-button mice.
- **Risks/study notes:** Raw numeric keycodes require careful interpretation across kernels.

## `sources/input/libinput/test/litest-device-dell-canvas-totem-touch.c`
- **Purpose:** Touch companion node for Dell Canvas Totem setup.
- **Important symbols/config:** Direct touch props + shared `LIBINPUT_DEVICE_GROUP`.
- **Dependencies/integration:** Couples with totem pad fixture for grouped-device behavior.
- **Risks/study notes:** Group string must match companion file exactly.

## `sources/input/libinput/test/litest-device-dell-canvas-totem.c`
- **Purpose:** Totem/dial-like tablet device fixture.
- **Important symbols/config:** Fixed slot `TOTEM_SLOT`; `MT_TOOL_DIAL`; tablet proximity/motion interface reuse.
- **Dependencies/integration:** Exercises totem/tablet tool processing and device grouping.
- **Risks/study notes:** uinput min/max workaround for `ABS_MT_TOOL_TYPE` may diverge from hardware truth.

## `sources/input/libinput/test/litest-device-elan-tablet.c`
- **Purpose:** ELAN tablet fixture for non-pen tool proximity quirks.
- **Important symbols/config:** Custom `proximity_in/out`; dual-tool behavior; issue reference in comments.
- **Dependencies/integration:** Validates BTN_TOOL combinations and proximity sequencing.
- **Risks/study notes:** `proximity_in` emits `ABS_X` twice (second likely intended `ABS_Y`), worth auditing.

## `sources/input/libinput/test/litest-device-elantech-touchpad.c`
- **Purpose:** Standard Elantech touchpad fixture.
- **Important symbols/config:** Pressure defaults + 2-slot-ish MT setup.
- **Dependencies/integration:** Baseline for classic PS/2-style touchpad paths.
- **Risks/study notes:** Limited quirks means behavior is mostly generic, not model-specific.

## `sources/input/libinput/test/litest-device-format-string.c`
- **Purpose:** Security-hardening fixture for unsafe device-name formatting.
- **Important symbols/config:** Device name contains format specifiers (`%s %d %x %p %`).
- **Dependencies/integration:** Ensures logging/UI paths treat device name as data.
- **Risks/study notes:** High value for format-string regression checks.

## `sources/input/libinput/test/litest-device-generic-pressurepad.c`
- **Purpose:** Generic pressure touchpad with non-zero pressure resolution.
- **Important symbols/config:** `ABS_PRESSURE`/`ABS_MT_PRESSURE` resolution `40`; default pressure forced to `0`.
- **Dependencies/integration:** Tests generic pressure handling independent of Synaptics-specific quirk paths.
- **Risks/study notes:** Behavior intentionally synthetic until click-pressure semantics are modeled.

## `sources/input/libinput/test/litest-device-generic-singletouch.c`
- **Purpose:** Minimal direct single-touch fixture.
- **Important symbols/config:** Emits `BTN_TOUCH` on down/move; no MT slots.
- **Dependencies/integration:** Exercises non-MT touchscreen path.
- **Risks/study notes:** Useful for fallback logic; limited realism for modern multitouch hardware.

## `sources/input/libinput/test/litest-device-generic-usb-keyboard.c`
- **Purpose:** Generic external USB keyboard fixture.
- **Important symbols/config:** Large keymap; feature `LITEST_KEYS`; integration marked external.
- **Dependencies/integration:** Baseline external keyboard behavior.
- **Risks/study notes:** Copyright year `2026` indicates recent edits; verify intentional provenance.

## `sources/input/libinput/test/litest-device-generic-usb-touchpad.c`
- **Purpose:** Generic USB combo touchpad fixture.
- **Important symbols/config:** Clickpad MT profile + quirk `AttrTPKComboLayout=below`.
- **Dependencies/integration:** Paired conceptually with generic USB combo keyboard.
- **Risks/study notes:** Quirk dependency influences pointer-keyboard combo heuristics.

## `sources/input/libinput/test/litest-device-gpio-keys.c`
- **Purpose:** GPIO switch/hotkey fixture with lid/tablet mode signals.
- **Important symbols/config:** `EV_SW` + power/volume keys; quirk `AttrLidSwitchReliability=reliable`.
- **Dependencies/integration:** Tests switch-device classification and reliability handling.
- **Risks/study notes:** Duplicate `KEY_POWER` entry likely harmless but redundant.

## `sources/input/libinput/test/litest-device-hp-wmi-hotkeys.c`
- **Purpose:** HP WMI hotkeys/switches fixture.
- **Important symbols/config:** Key events + `SW_TABLET_MODE`/`SW_DOCK`; `ID_INPUT_SWITCH=1`.
- **Dependencies/integration:** Exercises mixed key/switch node behavior.
- **Risks/study notes:** `KEY_UNKNOWN` presence checks unknown-key handling paths.

## `sources/input/libinput/test/litest-device-huion-pentablet.c`
- **Purpose:** Huion pen tablet fixture with forced prox-out handling.
- **Important symbols/config:** Proximity out forces pressure zero; features include `LITEST_FORCED_PROXOUT`.
- **Dependencies/integration:** Tablet hover/proximity regression coverage.
- **Risks/study notes:** VID/PID shared across multiple devices; model ambiguity is documented.

## `sources/input/libinput/test/litest-device-huion-q620m-dial.c`
- **Purpose:** Tablet pad dial fixture (wheel + hi-res wheel).
- **Important symbols/config:** Minimal touch interface (no touch data), `ID_INPUT_TABLET_PAD=1`, `LITEST_DIAL`.
- **Dependencies/integration:** Targets dial/tablet-pad event interpretation.
- **Risks/study notes:** Double `clang-format off` comment duplication; cosmetic only.

## `sources/input/libinput/test/litest-device-ignored-mouse.c`
- **Purpose:** Fixture to verify explicit device-ignore paths.
- **Important symbols/config:** `LIBINPUT_IGNORE_DEVICE=1`; features include `LITEST_IGNORED`.
- **Dependencies/integration:** Ensures ignored devices don’t participate in normal pipelines.
- **Risks/study notes:** Must remain isolated from broad device enumeration tests.

## `sources/input/libinput/test/litest-device-keyboard-all-codes.c`
- **Purpose:** Dynamically constructs keyboard with nearly all non-`BTN_*` key codes.
- **Important symbols/config:** `all_codes_create`; uses `libevdev_event_code_get_name` and `litest_create_uinput_device_from_description`.
- **Dependencies/integration:** High-coverage stress fixture for keycode handling.
- **Risks/study notes:** Assumes event names exist; depends on libevdev naming stability.

## `sources/input/libinput/test/litest-device-keyboard-quirked.c`
- **Purpose:** Keyboard fixture to test quirk-based event/property add/remove behavior.
- **Important symbols/config:** Large `quirk_file` with `AttrEventCode` and `AttrInputProp` toggles; marked `LITEST_IGNORED`.
- **Dependencies/integration:** Central for quirk parser and precedence tests.
- **Risks/study notes:** Multi-block quirk script is easy to break with parser changes.

## `sources/input/libinput/test/litest-device-keyboard-razer-blackwidow.c`
- **Purpose:** Composite Razer keyboard secondary interface fixture.
- **Important symbols/config:** Huge key table + abs miscellany + rel wheel.
- **Dependencies/integration:** Tests complex HID consumer-control style nodes.
- **Risks/study notes:** Artificial slot reduction note reflects uinput constraints, not hardware capability.

## `sources/input/libinput/test/litest-device-keyboard-razer-blade-stealth-videoswitch.c`
- **Purpose:** “Video switch” interface node for Blade Stealth composite keyboard.
- **Important symbols/config:** Full key/LED map without wheel extras.
- **Dependencies/integration:** Paired with normal keyboard node to test multi-node devices.
- **Risks/study notes:** Shared VID/PID with companion fixture requires grouping awareness in tests.

## `sources/input/libinput/test/litest-device-keyboard-razer-blade-stealth.c`
- **Purpose:** Main keyboard interface node for Blade Stealth.
- **Important symbols/config:** Includes `REL_HWHEEL`, wide key set, abs ranges.
- **Dependencies/integration:** Complements videoswitch node for composite behavior.
- **Risks/study notes:** Overlaps heavily with other large keyboard fixtures; maintenance duplication risk.

## `sources/input/libinput/test/litest-device-keyboard.c`
- **Purpose:** Canonical baseline keyboard fixture.
- **Important symbols/config:** Broad key + LED + `MSC_SCAN`; `LITEST_KEYBOARD`.
- **Dependencies/integration:** Foundational fixture used by many generic keyboard tests.
- **Risks/study notes:** Changes here can ripple across many test suites.

## `sources/input/libinput/test/litest-device-keypad-slide-switch.c`
- **Purpose:** Switch device fixture for keypad slide/camera cover states.
- **Important symbols/config:** `EV_SW` (`SW_KEYPAD_SLIDE`, `SW_CAMERA_LENS_COVER`) plus `KEY_CAMERA_FOCUS`.
- **Dependencies/integration:** Validates non-lid switch handling.
- **Risks/study notes:** Small, targeted fixture; good for edge-case switch policy tests.

## `sources/input/libinput/test/litest-device-lenovo-scrollpoint.c`
- **Purpose:** Scrollpoint mouse fixture with custom wheel behavior.
- **Important symbols/config:** Has rel wheel axes but intentionally omits `LITEST_WHEEL` feature.
- **Dependencies/integration:** Prevents generic wheel tests; enables dedicated custom-wheel tests.
- **Risks/study notes:** Feature omission is intentional and critical to avoid false failures.

## `sources/input/libinput/test/litest-device-lid-switch-surface3.c`
- **Purpose:** Surface3 lid switch fixture with write-open reliability quirk.
- **Important symbols/config:** `SW_LID`; quirk `AttrLidSwitchReliability=write_open`.
- **Dependencies/integration:** Exercises non-default lid reliability policy.
- **Risks/study notes:** Quirk-sensitive; parser/value changes will alter semantics.

## `sources/input/libinput/test/litest-device-lid-switch.c`
- **Purpose:** Generic reliable lid switch fixture.
- **Important symbols/config:** `SW_LID`; quirk `AttrLidSwitchReliability=reliable`.
- **Dependencies/integration:** Baseline lid state behavior.
- **Risks/study notes:** Minimal fixture; good control against model-specific lid quirks.

## `sources/input/libinput/test/litest-device-logitech-media-keyboard-elite.c`
- **Purpose:** Consumer-control-heavy media keyboard fixture.
- **Important symbols/config:** Mix of media keys and unusual key codes (`319`, stylus/tool codes).
- **Dependencies/integration:** Tests classification of atypical consumer control sets.
- **Risks/study notes:** Presence of stylus-like codes in keyboard node is intentionally pathological.

## `sources/input/libinput/test/litest-device-logitech-trackball.c`
- **Purpose:** Trackball fixture.
- **Important symbols/config:** Relative axes + buttons; feature `LITEST_TRACKBALL`.
- **Dependencies/integration:** Allows trackball-specific acceleration/behavior tests.
- **Risks/study notes:** No wheel axis here; keeps scope focused on trackball motion/buttons.

## `sources/input/libinput/test/litest-device-magic-trackpad.c`
- **Purpose:** Apple Magic Trackpad fixture.
- **Important symbols/config:** MT orientation and touch major/minor; feature `LITEST_APPLE_CLICKPAD`.
- **Dependencies/integration:** Core Apple clickpad regression target.
- **Risks/study notes:** Orientation/touch-size defaults are important for gesture heuristics.

## `sources/input/libinput/test/litest-device-mouse-low-dpi.c`
- **Purpose:** Low-DPI mouse fixture for accel/scaling behavior.
- **Important symbols/config:** `MOUSE_DPI="400@125"` with wheel hi-res axes.
- **Dependencies/integration:** Tests DPI metadata effects on pointer processing.
- **Risks/study notes:** DPI string parsing failures can silently alter expected motion curves.

## `sources/input/libinput/test/litest-device-mouse-ps2.c`
- **Purpose:** Internal PS/2 mouse fixture.
- **Important symbols/config:** Typical explorer mouse buttons + rel wheel/hwheel; integration internal.
- **Dependencies/integration:** Covers non-USB/internal pointer path assumptions.
- **Risks/study notes:** Legacy device profile helps guard regressions in old stacks.

## `sources/input/libinput/test/litest-device-mouse-roccat.c`
- **Purpose:** Complex gaming mouse fixture with many extra key events.
- **Important symbols/config:** Rel axes including `REL_DIAL`; huge consumer key set; small abs map.
- **Dependencies/integration:** Stresses mixed pointer/keyboard classifications on one node.
- **Risks/study notes:** Broad event space raises risk of accidental classification regressions.

## `sources/input/libinput/test/litest-device-mouse-virtual.c`
- **Purpose:** Virtual mouse fixture for tests that should ignore virtual devices.
- **Important symbols/config:** Quirk file sets `AttrIsVirtual=1`; features `LITEST_WHEEL|LITEST_IGNORED`.
- **Dependencies/integration:** Used for wheel tests where virtual tagging matters.
- **Risks/study notes:** Intentional limited capability (wheel-only) narrows side effects.

## `sources/input/libinput/test/litest-device-mouse-wheel-click-angle.c`
- **Purpose:** Validate wheel click-angle udev property handling.
- **Important symbols/config:** `MOUSE_WHEEL_CLICK_ANGLE=-7`, horizontal `13`.
- **Dependencies/integration:** Targets wheel configuration parser and normalization.
- **Risks/study notes:** Negative test values are intentional for robustness checks.

## `sources/input/libinput/test/litest-device-mouse-wheel-click-count.c`
- **Purpose:** Validate wheel click-count and angle metadata handling.
- **Important symbols/config:** Sets both `MOUSE_WHEEL_CLICK_*` angle/count properties, including negative values.
- **Dependencies/integration:** Exercises precedence/consistency logic for wheel metadata.
- **Risks/study notes:** Conflicting/odd values useful for defensive parsing tests.

## `sources/input/libinput/test/litest-device-mouse-wheel-hires-disabled.c`
- **Purpose:** Ensure quirks can disable hi-res wheel event codes.
- **Important symbols/config:** Quirk removes `REL_WHEEL_HI_RES` and `REL_HWHEEL_HI_RES`.
- **Dependencies/integration:** Tests event-code suppression via quirks.
- **Risks/study notes:** If quirk application order changes, this fixture’s expected capabilities shift.

## `sources/input/libinput/test/litest-device-mouse-wheel-tilt.c`
- **Purpose:** Wheel-tilt metadata fixture.
- **Important symbols/config:** `MOUSE_WHEEL_TILT_HORIZONTAL=1`, `...VERTICAL=1`.
- **Dependencies/integration:** Used to verify tilt interpretation and axis mapping.
- **Risks/study notes:** Metadata-only behavior depends on property parser correctness.

## `sources/input/libinput/test/litest-device-mouse.c`
- **Purpose:** Canonical baseline external mouse fixture.
- **Important symbols/config:** Standard buttons + rel + hi-res wheel.
- **Dependencies/integration:** Primary generic mouse regression fixture.
- **Risks/study notes:** Core baseline; broad test impact if changed.

## `sources/input/libinput/test/litest-device-ms-nano-transceiver-mouse.c`
- **Purpose:** Microsoft nano transceiver mouse fixture.
- **Important symbols/config:** Includes `REL_DIAL`, `REL_HWHEEL`; feature `LITEST_NO_DEBOUNCE`.
- **Dependencies/integration:** Tests specific debounce exceptions and wheel behavior.
- **Risks/study notes:** `NO_DEBOUNCE` flag affects click/timing expectations in tests.

## `sources/input/libinput/test/litest-device-ms-surface-cover.c`
- **Purpose:** Highly composite Surface Type Cover fixture (keys + pointer-like capabilities).
- **Important symbols/config:** Enormous event map, many abs codes, fake touch interface.
- **Dependencies/integration:** Stress-tests classification and robustness on mixed-capability devices.
- **Risks/study notes:** High complexity makes it sensitive to parser/classifier changes.

## `sources/input/libinput/test/litest-device-nexus4-touch-screen.c`
- **Purpose:** Multitouch direct touchscreen fixture with ellipse/pressure.
- **Important symbols/config:** MT touch-major + pressure; feature `LITEST_ELLIPSE`.
- **Dependencies/integration:** Exercises ellipse-based touch processing.
- **Risks/study notes:** Good coverage for MT geometry handling, limited to synthetic ranges.

## `sources/input/libinput/test/litest-device-ploopy-pavonis-stylus.c`
- **Purpose:** Stylus fixture for Ploopy Pavonis issue reproduction.
- **Important symbols/config:** Tablet proximity/motion events; `get_axis_default` calls `abort()`.
- **Dependencies/integration:** Ensures no unexpected default-axis queries for this device path.
- **Risks/study notes:** File contains duplicated license/include blocks; `abort()` is intentional but sharp.

## `sources/input/libinput/test/litest-device-protocol-a-touch-screen.c`
- **Purpose:** Protocol-A touchscreen emulator with manual slot bookkeeping.
- **Important symbols/config:** `protocolA_*` callbacks maintain active slots and emit `SYN_MT_REPORT`.
- **Dependencies/integration:** Critical for legacy protocol-A behavior regression tests.
- **Risks/study notes:** Two likely typos write `ABS_X` where `ABS_Y` expected in move/up paths.

## `sources/input/libinput/test/litest-device-qemu-usb-tablet.c`
- **Purpose:** QEMU USB tablet fixture (absolute pointer-style).
- **Important symbols/config:** Custom touch callbacks constrained to slot `0`; wheel/button events present.
- **Dependencies/integration:** Validates absolute-position device handling in VM-like profiles.
- **Risks/study notes:** Asserts enforce single-slot usage; misuse fails fast.

## `sources/input/libinput/test/litest-device-sony-vaio-keys.c`
- **Purpose:** Sony VAIO special-keys fixture.
- **Important symbols/config:** Vendor/FN/media keys + scan events.
- **Dependencies/integration:** Tests handling of laptop vendor key namespaces.
- **Risks/study notes:** Nonstandard keys can challenge keymap/filter assumptions.

## `sources/input/libinput/test/litest-device-synaptics-hover.c`
- **Purpose:** Synaptics semi-MT hover-capable touchpad fixture.
- **Important symbols/config:** Semi-MT props with pressure defaults.
- **Dependencies/integration:** Coverage for hover-like behaviors on Synaptics-class devices.
- **Risks/study notes:** Hover semantics on semi-MT hardware can be subtly model-specific.

## `sources/input/libinput/test/litest-device-synaptics-i2c.c`
- **Purpose:** Synaptics I2C clickpad fixture with visible-marker quirk.
- **Important symbols/config:** `ModelTouchpadVisibleMarker=1` in quirk file.
- **Dependencies/integration:** Exercises I2C touchpad classification plus quirk ingestion.
- **Risks/study notes:** Quirk coupling means parser or match-name changes can invalidate expectations.

## `sources/input/libinput/test/litest-device-synaptics-phantomclicks.c`
- **Purpose:** Synaptics touchpad fixture for phantom-click mitigation behavior.
- **Important symbols/config:** Quirk sets `ModelTouchpadPhantomClicks=1` and visible marker settings.
- **Dependencies/integration:** Targets phantom-click workaround code paths.
- **Risks/study notes:** Depends heavily on quirk matching by exact device name.

## `sources/input/libinput/test/litest-device-synaptics-pressurepad.c`
- **Purpose:** Synaptics pressurepad fixture where pressure resolution is zero.
- **Important symbols/config:** `ABS_PRESSURE`/`ABS_MT_PRESSURE` resolution `0`; defaults forced to `0`.
- **Dependencies/integration:** Exercises quirk/fallback logic for unusable pressure axes.
- **Risks/study notes:** Explicitly mirrors issue-driven behavior; synthetic pressure may mask future real-device nuances.

## `sources/input/libinput/test/litest-device-synaptics-rmi4.c`
- **Purpose:** Synaptics RMI4 clickpad fixture with MT pressure/orientation.
- **Important symbols/config:** MT touch major/minor, orientation, pressure axes.
- **Dependencies/integration:** Covers modern RMI4 touchpad event shape.
- **Risks/study notes:** Orientation fixed at `0` in templates limits rotation-path coverage.

## `sources/input/libinput/test/litest-device-synaptics-st.c`
- **Purpose:** Single-touch Synaptics touchpad fixture (non-MT legacy style).
- **Important symbols/config:** Uses `ABS_TOOL_WIDTH`; simple down/move/up templates.
- **Dependencies/integration:** Regression target for legacy single-touch code paths.
- **Risks/study notes:** Minimal event model; may not represent modern devices.

## `sources/input/libinput/test/litest-device-synaptics-t440.c`
- **Purpose:** Topbuttonpad-style Synaptics clickpad fixture.
- **Important symbols/config:** `INPUT_PROP_TOPBUTTONPAD`; MT pressure included.
- **Dependencies/integration:** Validates top-button area logic and clickpad behavior.
- **Risks/study notes:** Shared name with other SynPS fixtures can make matching/quirk assumptions tricky.

## `sources/input/libinput/test/litest-device-synaptics-x1-carbon-3rd.c`
- **Purpose:** Synaptics trackpoint-button touchpad variant fixture.
- **Important symbols/config:** Includes `BTN_0/1/2`; quirk `ModelLenovoT450Touchpad=1`.
- **Dependencies/integration:** Tests combined clickpad + trackpoint-button model handling.
- **Risks/study notes:** Quirk-based model emulation is critical; rename breaks matching.

## `sources/input/libinput/test/litest-device-synaptics-x220.c`
- **Purpose:** Synaptics clickpad fixture for X220-like profile.
- **Important symbols/config:** Clickpad + MT pressure with SynPS ranges.
- **Dependencies/integration:** Baseline for older Lenovo/Synaptics clickpad behavior.
- **Risks/study notes:** Similarity to other Synaptics fixtures invites accidental test overlap.

## `sources/input/libinput/test/litest-device-tablet-doubledial.c`
- **Purpose:** Generic tablet pad fixture with both vertical and horizontal dials.
- **Important symbols/config:** `REL_WHEEL[_HI_RES]` + `REL_HWHEEL[_HI_RES]`; `LITEST_TABLET_PAD|LITEST_DIAL`.
- **Dependencies/integration:** Exercises multiple-dial pad event handling.
- **Risks/study notes:** Minimal abs/touch templates mean dial logic is primary coverage.

