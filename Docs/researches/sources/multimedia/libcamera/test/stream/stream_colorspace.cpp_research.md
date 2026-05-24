# Research: sources/multimedia/libcamera/test/stream/stream_colorspace.cpp

Source group: `group-025482-f54decad7e6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/test/stream/meson.build`

**Purpose**
- Defines and registers the `stream` test suite binaries in libcamera’s Meson test tree.

**Important symbols / configuration**
- `stream_tests`: declarative list of test targets:
  - `stream_colorspace` from `stream_colorspace.cpp`
  - `stream_formats` from `stream_formats.cpp`
- `executable(...)` uses:
  - `dependencies : libcamera_public`
  - `link_with : test_libraries`
  - `include_directories : test_includes_internal`
- `test(..., suite : 'stream')`: groups both tests under the `stream` suite label.

**Dependencies**
- Build-system variables come from higher-level test Meson files (`libcamera_public`, `test_libraries`, `test_includes_internal`).
- Source-level dependency linkage is implicit via those shared test libs/includes.

**Integration role**
- Connects per-file test implementations to CI/runtime discovery via Meson `test()` entries.
- Keeps stream test additions scalable through list-driven iteration.

**Risks**
- Misconfigured shared variables upstream can fail link/include for all stream tests.
- New stream tests require manual list entry; omission means test silently not built/run.

**Study notes**
- Follow this pattern when adding stream tests: append dict entry, keep suite name consistent for filtered runs (`meson test -C build --suite stream`).


### `sources/multimedia/libcamera/test/stream/stream_colorspace.cpp`

**Purpose**
- Validates `CameraConfiguration::validateColorSpaces()` behavior across YUV/RGB/RAW stream formats.

**Important symbols / configuration**
- `TestCameraConfiguration : CameraConfiguration`
  - Overrides `validate()` to call `validateColorSpaces()` directly, isolating colorspace logic.
- `StreamColorSpaceTest : Test`
  - `run()` constructs one `StreamConfiguration`, mutates it across scenarios, and re-validates.
- Tested invariants:
  1. YUV format + `ColorSpace::Srgb` must gain non-`None` `ycbcrEncoding`.
  2. YUV + primaries/transfer (`Rec2020` + `Rec709`) with `YcbcrEncoding::None` should resolve to `Rec2020`.
  3. RGB format + `ColorSpace::Sycc` should normalize to `ColorSpace::Srgb`.
  4. RAW format (`SBGGR8`) should force `ColorSpace::Raw`.
- `TEST_REGISTER(StreamColorSpaceTest)` hooks into test framework.

**Dependencies**
- libcamera API: `camera.h`, `formats.h`, `stream.h`.
- Internal test harness: `test.h` (`Test`, `TestPass`, `TestFail`, registration macro).

**Integration role**
- Regression guard for color pipeline normalization rules in stream validation.
- Acts as spec-like test for format→colorspace coercion behavior in libcamera core config logic.

**Risks**
- Assumes exact enum-mapping policy (e.g., Rec2020 outcome); policy changes will break test even if behavior is intentionally revised.
- Reuses one `StreamConfiguration`; future stateful side-effects in validation could make ordering matter.
- Limited coverage: single resolution and subset of formats/colorspaces only.

**Study notes**
- Good reference for expected automatic colorspace adjustments by pixel format class.
- If validation rules evolve, update assertions with explicit rationale to avoid accidental semantic drift.


### `sources/multimedia/libcamera/test/stream/stream_formats.cpp`

**Purpose**
- Tests `StreamFormats::sizes()` output for both discrete and ranged `SizeRange` definitions.

**Important symbols / configuration**
- `StreamFormatsTest : Test`.
- Helper `testSizes(name, test, valid)`:
  - Verifies every returned size is within expected list.
  - On failure, prints both tested and valid sets.
- Test datasets:
  - **Discrete case**: exact sizes for `PixelFormat(1)`/`(2)`.
  - **Range case**: multiple `SizeRange` definitions with different min/max and step granularity.
- Assertions check specific returned candidate sets for `PixelFormat(1..4)`.

**Dependencies**
- libcamera types: `geometry.h` (`Size`, `SizeRange`), `stream.h` (`StreamFormats`, `PixelFormat`).
- Internal test harness `test.h`.

**Integration role**
- Locks down size enumeration behavior used by stream capability negotiation and client-side format selection.
- Ensures range discretization produces expected practical sizes, not just boundary values.

**Risks**
- `testSizes()` checks inclusion of returned sizes in expected set, but not strict equality/cardinality; missing expected sizes may go undetected.
- Uses synthetic `PixelFormat(1..4)` values; avoids real-format coupling but may miss format-specific constraints.
- Hardcoded expected lists can become stale if `sizes()` selection heuristics intentionally change.

**Study notes**
- Useful for understanding how `SizeRange` step constraints translate into concrete advertised sizes.
- Potential hardening: add bidirectional set comparison (returned == expected) and deterministic ordering checks if API contract requires it.

