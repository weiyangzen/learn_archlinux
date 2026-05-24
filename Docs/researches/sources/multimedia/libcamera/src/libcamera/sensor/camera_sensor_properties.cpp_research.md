# Research: sources/multimedia/libcamera/src/libcamera/sensor/camera_sensor_properties.cpp

Source group: `group-025456-0a97f0f08e26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/sensor/camera_sensor.cpp`
- **Purpose:** Defines the `CameraSensor` abstraction contract (mostly via documented virtual APIs) and implements common defaults plus factory registration/selection plumbing.
- **Important symbols/config:** `CameraSensor::imageStream()` default `{0,0}`; embedded-data defaults (`embeddedDataStream()` empty, `embeddedDataFormat()` default format, `setEmbeddedDataEnabled()` returns `-ENOSTR` when enabling unsupported stream). Factory core: `CameraSensorFactoryBase::{create,factories,registerFactory}` and `REGISTER_CAMERA_SENSOR` contract.
- **Dependencies:** `camera_sensor.h`, `media_object.h`, `libcamera/base/log.h`, STL (`vector`, `memory`, `variant` usage in factory flow).
- **Integration role:** Central polymorphic interface used by pipeline handlers; concrete implementations (legacy/raw) register themselves and are chosen by priority.
- **Risks:** Equal-priority factory matches are explicitly nondeterministic; first matching factory that returns non-zero error aborts selection; factory registry is global static state (ordering is handled, but concurrency behavior is not described here).
- **Study notes:** Read with header to see which methods are pure/optional; behavior of many APIs is documented here even when implemented elsewhere.

## `sources/multimedia/libcamera/src/libcamera/sensor/camera_sensor_legacy.cpp`
- **Purpose:** Legacy V4L2-subdevice-backed sensor implementation for simpler/older sensor topologies (single source pad assumptions), with lenient compatibility behavior.
- **Important symbols/config:** `CameraSensorLegacy::init()` pipeline (open subdev, enumerate formats, validate driver, init properties, discover lens, set min `HBLANK`, set test-pattern off); `validateSensorDriver()` optional/recommended/mandatory control checks; `generateId()` firmware-node first then platform-path fallback; `REGISTER_CAMERA_SENSOR(CameraSensorLegacy, -100)` gives low-priority fallback.
- **Dependencies:** `V4L2Subdevice`, `BayerFormat`, `CameraLens`, `CameraSensorProperties`, `MediaEntity/MediaDevice`, `sysfs`, control/property/orientation/transform APIs.
- **Integration role:** Backstop sensor backend when newer raw-streams backend does not match or is unavailable; exposes sensor properties, controls, format selection, IPA-facing `sensorInfo()`.
- **Risks:** Known TODO gaps (crop/subsampling/scaling handling incomplete in `applyConfiguration()`); some driver non-compliance is tolerated with defaults/warnings (possible degraded correctness); flip-reset `setControls()` return in init is ignored; source-pad error message conflates missing/multi-pad cases.
- **Study notes:** Compare side-by-side with `camera_sensor_raw.cpp` to track migration from permissive legacy behavior to stricter streams API behavior.

## `sources/multimedia/libcamera/src/libcamera/sensor/camera_sensor_properties.cpp`
- **Purpose:** Static database keyed by sensor model for properties not reliably discoverable at runtime.
- **Important symbols/config:** `CameraSensorProperties::get(sensor)` returns model entry or `nullptr`; entries carry `unitCellSize`, `testPatternModes` mapping (libcamera enum -> V4L2 index), and `SensorDelays` (frame-latency values for exposure/gain/vblank/hblank).
- **Dependencies:** `camera_sensor_properties.h`, `libcamera/control_ids.h`, logging, `std::map`.
- **Integration role:** Consumed by legacy/raw sensors during property init (`UnitCellSize`, test-pattern translation) and delay reporting (`sensorDelays()` fallback logic depends on whether DB values are present).
- **Risks:** Manual/statically curated data can be stale or incomplete; missing model produces warnings and forces runtime fallbacks; several delay entries are explicitly unverified/empty.
- **Study notes:** This file is effectively policy/data; behavior changes for many sensors can happen by DB edits without touching sensor class logic.

## `sources/multimedia/libcamera/src/libcamera/sensor/camera_sensor_raw.cpp`
- **Purpose:** New raw-sensor implementation using V4L2 streams/routing API, supporting one image stream and optional embedded-data stream.
- **Important symbols/config:** `match()` performs strict entity/pad-shape prefiltering; `init()` resolves sink/source streams from routing and format types, validates required selections/controls, discovers lens, initializes properties/controls; embedded-data APIs (`embeddedDataStream`, `embeddedDataFormat`, `setEmbeddedDataEnabled`) manage route activation; `REGISTER_CAMERA_SENSOR(CameraSensorRaw, 0)` gives higher priority than legacy.
- **Dependencies:** Same sensor stack as legacy plus stream-routing (`V4L2Subdevice::Routing`, `Route`, per-stream formats), `std::optional`.
- **Integration role:** Preferred backend for compliant raw sensors; surfaces stream-aware format/control/property handling and embedded-data toggling needed by modern pipelines.
- **Risks:** Strict requirements can reject partially compliant drivers; some failures return `0` from `init()` (treated as “no match”, silently falling back to other factories); `applyConfiguration()` still has TODO limitations like legacy; embedded-data enable verification assumes routing state reflects requested activation cleanly.
- **Study notes:** Key architectural shift is from pad-only assumptions to explicit route/stream semantics; this is the class to study for future multi-stream sensor support patterns.

## `sources/multimedia/libcamera/src/libcamera/sensor/meson.build`
- **Purpose:** Build manifest wiring sensor module sources into `libcamera_internal_sources`.
- **Important symbols/config:** Includes `camera_sensor.cpp`, `camera_sensor_legacy.cpp`, `camera_sensor_properties.cpp`, `camera_sensor_raw.cpp`.
- **Dependencies:** Meson build system; this list controls compilation/link inclusion.
- **Integration role:** Ensures both factory implementations and shared property DB are built, allowing runtime factory selection.
- **Risks:** Omitting or reordering files here can break registration availability or produce link-time/runtime behavior changes.
- **Study notes:** Useful checkpoint when adding a new sensor backend or splitting shared logic into additional translation units.

