# Research: sources/input/libinput/test/test-trackpoint.c

Source group: `group-022681-60d4703b50c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/test/test-touchpad.c`

**Purpose**
- Comprehensive behavioral test suite for libinput touchpad handling: motion, 2-finger/edge scroll, natural scroll, palm/thumb detection, pressure/size filtering, hover/semi-MT quirks, left-handed mapping, DWT/DWTP interactions, suspend/send-events modes, and device-pairing behaviors (trackpoint buttons, keyboards, mice, switches).

**Important symbols/configuration**
- Core helpers:
  - `has_disable_while_typing()`, `dwt_init_paired_keyboard()`
  - `test_2fg_scroll()`, `is_single_axis_2fg_scroll()`
  - capability probes like `touchpad_has_*` (pressure, touch size, palm zones, thumb detect, etc.)
  - DWT toggles `enable_dwt()/disable_dwt()`
  - suspend assertions `assert_touchpad_moves()/assert_touchpad_does_not_move()`
- High-value config APIs exercised:
  - scroll: method, natural, edge/2fg behavior, axis source, axis lock/switch
  - tapping/click methods/button areas
  - left-handed mode (incl. delayed-apply semantics)
  - DWT/DWTP enable/disable + timeout range/validation
  - send-events modes (`DISABLED_ON_EXTERNAL_MOUSE`, etc.)
- Test registration split into `TEST_COLLECTION(touchpad)`, `TEST_COLLECTION(touchpad_dwt)`, `TEST_COLLECTION(touchpad_palm)` with many device-specific and parameterized cases.

**Dependencies**
- `libinput` public config/event APIs.
- `libevdev` device identity/capability checks and event codes.
- `litest` framework for synthetic events, timeouts, and assertions.
- Compile-time conditional paths (e.g., `HAVE_LIBWACOM`).

**Integration role**
- Acts as regression safety net for most touchpad state machines.
- Encodes expected semantics for event ordering, suppression windows, axis end sequences, and cross-device coordination (keyboard/trackpoint/mouse/lid/tablet-mode).

**Risks**
- Timing-sensitive logic (`msleep`, timeout helpers) can be flaky in slow/loaded CI.
- Many device-specific assumptions (thresholds, geometry, slot counts, vendor/product checks).
- Known-bad/legacy corner cases are intentionally preserved in tests (comments explicitly note buggy behavior).
- Large monolithic file increases maintenance complexity and review risk.

**Study notes**
- Start from bottom `TEST_COLLECTION(...)` blocks to map feature coverage quickly.
- Group mentally by subsystem: scrolling, palm/thumb, DWT, hover/semi-MT, suspend/send-events.
- Pay attention to assertions expecting paired high/low-resolution scroll events and explicit axis-end behavior.

---

## `sources/input/libinput/test/test-trackball.c`

**Purpose**
- Verifies trackball rotation configuration and motion transform behavior across angles.

**Important symbols/configuration**
- Rotation config tests:
  - defaults (`get_angle`, `get_default_angle`)
  - invalid range handling (`-1`, `360+`)
  - unsupported-device behavior (`POINTINGSTICK` path)
  - full angle acceptance for rotation-capable devices.
- Motion transform tests:
  - `trackball_rotation_x`, `trackball_rotation_y` validate unaccelerated coordinate rotation.
  - `trackball_rotation_accel` sanity-checks accelerated output sign at a representative angle.

**Dependencies**
- `libinput` rotation config API.
- `litest` for synthetic `REL_X/REL_Y` events and pointer-event assertions.

**Integration role**
- Guards correctness of device-coordinate rotation feature and API contract (success/unsupported/invalid).

**Risks**
- Uses exact float equality at cardinal angles; generally stable here but brittle if transform internals change precision behavior.
- Accelerated path test checks sign only (not magnitude), so subtle scaling regressions may escape.

**Study notes**
- Unaccelerated checks are the authoritative transform validation; accelerated test is intentionally lightweight.

---

## `sources/input/libinput/test/test-trackpoint.c`

**Purpose**
- Tests pointing-stick behavior: middle-button click/scroll semantics, scroll source classification, top softbutton routing with left-handed settings, and trackpoint-driven touchpad suppression (DWTP).

**Important symbols/configuration**
- Helper: `has_disable_while_trackpointing()` (DWTP capability).
- Middle-button tests differentiate:
  - normal click (`trackpoint_middlebutton`)
  - scroll mode (`trackpoint_scroll`)
  - no-scroll config (`trackpoint_middlebutton_noscroll`)
  - axis source must be `LIBINPUT_POINTER_AXIS_SOURCE_CONTINUOUS`.
- Left-handed top-softbutton tests verify mapping depends on trackpoint’s handedness, not just touchpad’s.
- DWTP controls:
  - `enable_dwtp_with_timeout()`, `enable_dwtp()`, `disable_dwtp()`
  - parameterized timeout tests and minimum-event gating before palm suppression activates.

**Dependencies**
- `libinput` scroll/left-handed/DWTP config APIs.
- `litest` for synthetic relative events and paired touchpad+trackpoint device setup.

**Integration role**
- Validates interaction between trackpoint activity and touchpad suppression logic; protects ThinkPad-style integrated input behavior.

**Risks**
- Temporal/event-count thresholds are sensitive to implementation changes.
- Relies on synthetic pairing (`LITEST_POINTINGSTICK` + `LITEST_SYNAPTICS_I2C`) rather than broad hardware matrix.

**Study notes**
- Read `TEST_COLLECTION(trackpoint)` first: it cleanly separates base button/scroll tests from DWTP suppression tests.


