# Research: sources/multimedia/libcamera/test/controls/control_info_map.cpp

Source group: `group-025469-2e0e6ac0485d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/test/controls/control_info.cpp`
- **Purpose:** Unit test for `ControlInfo` construction/metadata access across empty, numeric-range, and boolean controls.
- **Important symbols/config:** `ControlInfo`, `ControlType::ControlTypeNone`, `min()/max()/def()/values()`, `Test` base class, `TEST_REGISTER(ControlInfoTest)`.
- **Dependencies:** `libcamera/control_ids.h`, `libcamera/controls.h`, local `test.h`.
- **Integration role:** Guards API expectations for control capability descriptors used by pipeline/camera code (especially default/unset semantics and typed value retrieval).
- **Risks:** Only a narrow set of cases is exercised (no enum-value sets, no invalid typed `get<>` behavior, no copy/move/assignment coverage). Assertions depend on exact “none/default” behavior.
- **Study notes:** Distinguishes “unset/default missing” (`isNone`) from explicit boolean defaults; also checks that plain boolean range controls do not expose discrete `values()` entries.

### `sources/multimedia/libcamera/test/controls/control_info_map.cpp`
- **Purpose:** Validates lookup behavior of `ControlInfoMap` by both `ControlId*` and numeric id, including invalid and empty-map lookups.
- **Important symbols/config:** `camera_->controls()`, `count/find/at`, `controls::Brightness`, numeric id via `controls::Brightness.id()`, default-constructed `ControlInfoMap`.
- **Dependencies:** `CameraTest` fixture (camera named `"platform/vimc.0 Sensor B"`), `libcamera` camera/control headers, internal `camera_controls.h`, `test.h`.
- **Integration role:** Confirms control metadata map query API consistency for clients that access controls via typed ids or raw ids.
- **Risks:** Test depends on fixture camera availability/name and Brightness control presence; `at()` call is made but exception/error-path semantics are not validated.
- **Study notes:** Explicitly covers both positive and negative lookup paths and verifies empty-map stability (`find` should return `end()`).

### `sources/multimedia/libcamera/test/controls/control_list.cpp`
- **Purpose:** Exercises `ControlList` lifecycle and semantics: empty state, set/get/update, iteration/size, validation rejection, and merge behavior with/without overwrite.
- **Important symbols/config:** `CameraControlValidator`, `ControlList(controls::controls, &validator)`, `set/get/clear/merge`, `MergePolicy::OverwriteExisting`, controls `Brightness/Contrast/Saturation/AwbEnable`.
- **Dependencies:** `CameraTest` fixture (`"platform/vimc.0 Sensor B"`), public controls headers, internal `camera_controls.h`, `test.h`.
- **Integration role:** Verifies request/control payload container behavior used when sending camera controls, including policy-sensitive merge composition.
- **Risks:** Strong dependence on fixture capabilities/ranges (e.g., `AwbEnable` expected invalid); no tests for type mismatch writes, large lists, erase semantics, or validator edge cases. Some error strings contain typos only.
- **Study notes:** Merge default policy preserves destination values; overwrite policy replaces overlapping keys. Test asserts source list remains unchanged after merge.

### `sources/multimedia/libcamera/test/controls/control_value.cpp`
- **Purpose:** Comprehensive type matrix test for `ControlValue` scalar and array forms plus string formatting via `toString()`.
- **Important symbols/config:** `ControlValue`, `set/get`, `isNone/isArray/type/numElements`, `Span<T>`, control types (`Bool`, `Byte`, `Unsigned16/32`, `Integer32/64`, `Float`, `String`).
- **Dependencies:** Standard `<algorithm>`, `<iostream>`, `libcamera/controls.h`, local `test.h`.
- **Integration role:** Protects ABI/API behavior of the core dynamically-typed control value container shared across control maps/lists and serialization/debug output.
- **Risks:** `toString()` checks are exact-string and format-sensitive (precision/locale/implementation changes may break tests). Float case intentionally encodes precision loss behavior. No negative tests for wrong `get<>` type access.
- **Study notes:** String is modeled as array-like (`isArray()==true`, `numElements()==size()`), and float output expectation documents representational limits (`299792458.0f` rendered as `299792448.000000`).

### `sources/multimedia/libcamera/test/controls/meson.build`
- **Purpose:** Build/test registration for control-related test executables.
- **Important symbols/config:** `control_tests` table, `executable(...)`, `dependencies: libcamera_public`, `link_with: test_libraries`, `include_directories: test_includes_internal`, `test(..., suite: 'controls', is_parallel: false)`.
- **Dependencies:** Meson test harness and shared test/libcamera build targets defined elsewhere.
- **Integration role:** Ensures these four control tests are compiled and included in the `controls` suite.
- **Risks:** `is_parallel: false` serializes execution (safer for shared fixtures, slower CI). Any rename/addition requires synchronized update in `control_tests`.
- **Study notes:** Centralized looped registration keeps per-test config consistent and reduces boilerplate.

