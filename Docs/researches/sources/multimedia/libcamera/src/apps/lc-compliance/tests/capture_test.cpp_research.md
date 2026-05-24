# Research: sources/multimedia/libcamera/src/apps/lc-compliance/tests/capture_test.cpp

Source group: `group-025387-a81f2019d0e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/apps/lc-compliance/tests/capture_test.cpp`

**Purpose**
- Defines parameterized compliance tests for camera capture behavior in `lc-compliance`.
- Verifies request completion counts, repeated start/stop robustness, and stop-with-queued-requests behavior across multiple stream-role combinations and request counts.

**Important symbols / configuration**
- `class SimpleCapture : testing::TestWithParam<std::tuple<std::vector<StreamRole>, int>>, CameraHolder`
  - Parameter tuple: `(roles, numRequests)`.
  - Uses `CameraHolder` lifecycle helpers via `SetUp()`/`TearDown()`:
    - `acquireCamera()`
    - `releaseCamera()`
- `SimpleCapture::nameParameters(...)`
  - Builds test names from stream roles and request count.
- Test cases:
  - `TEST_P(SimpleCapture, Capture)`: `capture.run(numRequests, numRequests)` (expects exact completion count).
  - `TEST_P(SimpleCapture, CaptureStartStop)`: repeats run 3 times to test start/stop cycling.
  - `TEST_P(SimpleCapture, UnbalancedStop)`: `capture.run(numRequests)` to test stop with queued requests.
- Parameter sets:
  - `NUMREQUESTS`: Fibonacci-like sizes from `1` to `89`.
  - `SINGLEROLES`: `Raw`, `StillCapture`, `VideoRecording`, `Viewfinder`.
  - `MULTIROLES`: selected 2-stream combinations (including duplicated `VideoRecording` role).
- Suite instantiation:
  - `INSTANTIATE_TEST_SUITE_P(SingleStream, ...)`
  - `INSTANTIATE_TEST_SUITE_P(MultiStream, ...)`

**Dependencies**
- Internal:
  - `"capture.h"`: provides `Capture` helper (`configure()`, `run()`).
  - `"test_base.h"`: provides `CameraHolder` and camera fixture infrastructure.
- External:
  - GoogleTest (`<gtest/gtest.h>`) for parameterized test framework.
  - `libcamera` types (`StreamRole`, camera object via `CameraHolder`).

**Integration role**
- Acts as a core behavior/regression test in the `lc-compliance` app test suite.
- Exercises camera pipeline reliability under varying request depths and stream topologies.
- Helps detect driver/pipeline issues that only appear during repeated start/stop or cancellation paths.

**Risks / gaps**
- Coverage is broad in request counts and role combinations, but only for predefined role tuples; unsupported/edge role mixes are not explored here.
- Fixed `numRepeats = 3` may miss very long-run lifecycle leaks.
- Behavior assertions are delegated to `Capture::run()` semantics; failures depend on correctness/specificity of that helper.
- Potential hardware/backend variability may affect reproducibility if underlying timing/cancellation handling is unstable.

**Study notes**
- Good file to pair with `capture.h` implementation to understand what `run(expectedQueued, expectedCompleted?)` guarantees.
- Naming function output depends on `StreamRole` stream insertion (`operator<<`); useful when mapping CI failures to role sets.
- The multi-role case with duplicate `VideoRecording` is a deliberate stress pattern worth tracking in backend compatibility reviews.

