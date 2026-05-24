# Research: sources/multimedia/libcamera/test/v4l2_subdevice/v4l2_subdevice_test.cpp

Source group: `group-025484-793d04bf1c39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/test/v4l2_subdevice/list_formats.cpp`
- **Purpose**: Verifies `V4L2Subdevice::formats(pad)` behavior on VIMC `Scaler` subdevice pads, including valid pads (`0`, `1`) and invalid pad (`2`).
- **Important symbols / behavior**:
  - `ListFormatsTest : V4L2SubdeviceTest` with `run()`.
  - `printFormats(pad, code, sizes)` dumps media bus code and `SizeRange` min/max bounds.
  - Uses `V4L2Subdevice::Formats` map and `utils::map_keys()` iteration.
- **Dependencies**:
  - Internal API: `libcamera/internal/v4l2_subdevice.h`.
  - Geometry/types: `SizeRange` from `libcamera/geometry.h`.
  - Shared fixture from `v4l2_subdevice_test.h` (`scaler_` setup/teardown).
- **Integration role**: Functional regression test for format enumeration path against kernel/media stack via vimc.
- **Risks / edge cases**:
  - Assumes vimc `Scaler` has pads `0` and `1`; topology changes could break expectations.
  - Only checks non-empty/empty semantics, not specific format codes or size ranges.
- **Study notes**:
  - Good entry point for understanding `formats()` API contract on valid vs invalid pads.
  - Output-only checks mean weak validation of content correctness.

### `sources/multimedia/libcamera/test/v4l2_subdevice/meson.build`
- **Purpose**: Build and register V4L2 subdevice tests in Meson.
- **Important symbols / configuration**:
  - `v4l2_subdevice_tests` list defines `list_formats` and `test_formats`.
  - Each executable links test source + shared fixture source `v4l2_subdevice_test.cpp`.
  - `test(..., suite : 'v4l2_subdevice', is_parallel : false)`.
- **Dependencies**:
  - `libcamera_private`, `test_libraries`, `test_includes_internal`.
- **Integration role**: Connects test sources to libcamera test runner and suite grouping.
- **Risks / edge cases**:
  - `is_parallel : false` serializes execution; avoids shared-device contention but increases runtime.
  - Build depends on internal/private interfaces; brittle across refactors.
- **Study notes**:
  - Pattern shows fixture sharing via common compilation unit rather than separate helper library.

### `sources/multimedia/libcamera/test/v4l2_subdevice/test_formats.cpp`
- **Purpose**: Validates `getFormat()`/`setFormat()` behavior and driver-side clamping/normalization on VIMC `Scaler`.
- **Important symbols / behavior**:
  - `FormatHandlingTest : V4L2SubdeviceTest`.
  - Negative test: `getFormat(2, ...)` must fail.
  - Positive test: `getFormat(0, ...)` must succeed.
  - `setFormat(0, ...)` with `{ UINT_MAX, UINT_MAX }` and `{ 0, 0 }` must succeed and mutate to sane non-extreme/non-null values.
- **Dependencies**:
  - `libcamera/internal/v4l2_subdevice.h`.
  - Shared fixture `v4l2_subdevice_test.h`.
- **Integration role**: Guards API contract that invalid format requests are adjusted rather than rejected, matching V4L2 negotiation behavior.
- **Risks / edge cases**:
  - Assertions are coarse: only checks “changed from invalid input,” not exact negotiated result.
  - Behavior may vary with driver semantics outside vimc.
- **Study notes**:
  - Demonstrates in/out parameter style of `setFormat()` where struct is rewritten by negotiated format.

### `sources/multimedia/libcamera/test/v4l2_subdevice/v4l2_subdevice_test.cpp`
- **Purpose**: Test fixture initialization/cleanup for vimc-backed subdevice tests.
- **Important symbols / flow**:
  - `V4L2SubdeviceTest::init()`:
    1. `DeviceEnumerator::create()` and `enumerate()`.
    2. `DeviceMatch("vimc")` + `search()`.
    3. `media_->getEntityByName("Scaler")`.
    4. Construct `V4L2Subdevice` and `open()`.
  - Returns `TestSkip` when vimc missing or subdevice open unavailable; `TestFail` on hard setup errors.
  - `cleanup()` deletes `scaler_`.
- **Dependencies**:
  - Internal discovery/media APIs: `device_enumerator.h`, `media_device.h`, `v4l2_subdevice.h`.
  - Base fixture declaration in `v4l2_subdevice_test.h`.
- **Integration role**: Central harness used by multiple tests; encapsulates environment probing and conditional skip policy.
- **Risks / edge cases**:
  - Manual `new/delete` for `scaler_` (non-RAII) could be fragile if fixture evolves.
  - Hardcoded entity name `"Scaler"` and device match `"vimc"` tightly couple tests to expected topology.
- **Study notes**:
  - Skip-vs-fail policy is intentional: missing test hardware/module should not fail CI as functional regression.

### `sources/multimedia/libcamera/test/v4l2_subdevice/v4l2_subdevice_test.h`
- **Purpose**: Declares reusable base class fixture for V4L2 subdevice tests.
- **Important symbols / configuration**:
  - `class V4L2SubdeviceTest : public Test`.
  - Overrides `init()` / `cleanup()`.
  - Shared members:
    - `std::unique_ptr<libcamera::DeviceEnumerator> enumerator_`
    - `std::shared_ptr<libcamera::MediaDevice> media_`
    - `libcamera::V4L2Subdevice *scaler_` (raw pointer, initialized `nullptr` in ctor).
- **Dependencies**:
  - Internal libcamera headers and `test.h`.
  - Includes `libcamera/framebuffer.h` (not used directly in shown members; possibly legacy/common include).
- **Integration role**: Common contract for all tests under this directory; provides setup state and lifecycle hooks.
- **Risks / edge cases**:
  - Mixed ownership model (smart pointers + raw pointer) increases maintenance risk.
  - Header exposes internal types, binding tests to private API layout.
- **Study notes**:
  - Useful to inspect first when adding new subdevice tests; defines available fixture state and expected initialization path.

