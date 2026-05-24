# Research: sources/multimedia/libcamera/src/libcamera/converter/converter_dw100_vertexmap.cpp

Source group: `group-025436-150f3d8ca3b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/converter/converter_dw100.cpp`

**Purpose**
- Implements `ConverterDW100Module`, a DW100-specific wrapper around `V4L2M2MConverter` that adds libcamera control handling, vertex-map lifecycle, and optional V4L2 request-based atomic control application.

**Important symbols / configuration**
- Factory: `ConverterDW100Module::createModule()` matches media graph entities `"dw100"`, `"dw100-source"`, `"dw100-sink"`.
- Tuning init: `init(const ValueNode &params)` expects:
  - `cm` (`Matrix<double,3,3>`)
  - `coefficients` (`std::vector<double>`)
- Per-stream state: `vertexMaps_[stream]` with `Dw100VertexMap` + `update` dirty flag.
- Control plumbing:
  - Exposes `controls::ScalerCrop`
  - Exposes `controls::LensDewarpEnable` only if dewarp params are loaded
  - Programs kernel control `V4L2_CID_DW100_DEWARPING_16x16_VERTEX_MAP` via `applyControls()`.
- Request lifecycle: `requests_`, `availableRequests_`, `reinitRequest()`.

**Dependencies**
- Internal converter backend: `converter_v4l2_m2m.h` (`converter_` instance).
- DW100 kernel API: `<linux/dw100.h>`.
- libcamera control/stream/geometry types and V4L2 request support.

**Integration role**
- Sits between pipeline handler and generic V4L2 M2M converter.
- Accepts high-level camera controls, computes/updates per-stream vertex maps, and pushes them to hardware at queue time (preferably through requests).
- Handles startup fallback path for older kernels (apply controls once in `start()` when dynamic updates are unavailable).

**Risks**
- Dynamic control updates without request support are logged as unsupported; runtime behavior can diverge from caller expectations.
- `ASSERT(!availableRequests_.empty())` can hard-fail if request bookkeeping desynchronizes.
- `applyControls()` builds `Span` from `&map[0]`; safe only if map is non-empty (depends on vertex generation assumptions).

**Study notes**
- Cross-read with `converter_dw100_vertexmap.cpp` for actual map math and clamping semantics.
- Verify header for `vertexMaps_` value type and `update` initialization defaults.

---

## `sources/multimedia/libcamera/src/libcamera/converter/converter_dw100_vertexmap.cpp`

**Purpose**
- Implements `Dw100VertexMap`: computes hardware DW100 16x16 vertex maps from sensor/input/output geometry, crop/transform/zoom controls, and optional lens dewarp model.

**Important symbols / configuration**
- Core constant: `kDw100BlockSize = 16`; vertex count uses `dw100VerticesForLength()`.
- Transform helpers:
  - `makeTranslate`, `makeRotate`, `makeScale`
  - `makeTransform(Transform,size)` and `makeTransform(Rectangle,Rectangle)`
- Constraint engine: `applyLimits()` computes:
  - `effectiveScalerCrop_`
  - `effectiveScaleX_/effectiveScaleY_`
  - `effectiveOffset_`
- Vertex generation: `getVertexMap()`:
  - Builds output→sensor matrix chain
  - Applies optional `dewarpPoint()`
  - Converts to fixed-point packed `uint32_t` (`y<<16 | x` with 4 fractional bits).
- Lens model setup: `setDewarpParams(cm, coeffs)` accepts coeff lengths `{4,5,8,12}`.

**Dependencies**
- libcamera math primitives: `Vector`, `Matrix`, `Rectangle`, `Transform`.
- Logging for invalid mode/parameter errors.
- OpenCV distortion model semantics are referenced in comments (conceptual alignment, not runtime dependency).

**Integration role**
- Serves as computational engine used by `ConverterDW100Module` to materialize hardware control payloads for each stream/frame configuration change.

**Risks**
- Numerical edge cases: rotation/scale/offset clamping relies on floating-point; near-boundary rounding can affect map precision.
- Fixed-point cast of potentially negative coordinates to `uint32_t` depends on DW100 expectations and earlier clamping path.
- Debug log likely typo: `"scaleY: " << effectiveScaleX_` (should probably print `effectiveScaleY_`).
- Dewarp matrix division assumes non-zero focal terms (`dewarpM_[0][0]`, `dewarpM_[1][1]`); no explicit guard here.

**Study notes**
- Validate expected coordinate conventions (sensor space vs local input space) against pipeline crop definitions.
- Inspect header defaults for `mode_`, `rotation_`, `scale_`, and dewarp enable flag.

---

## `sources/multimedia/libcamera/src/libcamera/converter/converter_v4l2_m2m.cpp`

**Purpose**
- Generic V4L2 memory-to-memory converter implementation (`V4L2M2MConverter`) with per-output-stream worker objects (`V4L2M2MStream`), format negotiation, buffer queueing, optional input crop feature, and optional request/control application.

**Important symbols / configuration**
- Crop capability probe: `getCropBounds()` + `Feature::InputCrop`.
- Per-stream device wrapper: `V4L2M2MStream` owns a `V4L2M2MDevice`, configures output/capture node formats, imports/queues buffers, and emits completion signals.
- Format/size negotiation APIs:
  - `formats()`, `sizes()`, `strideAndFrameSize()`
  - `adjustInputSize()`, `adjustOutputSize()`, `adjustSizes()`
  - `validateOutput()` mutates config when needed.
- Queue semantics:
  - `queueBuffers(input, outputs, request)` queues one input to all configured outputs
  - `queue_` map reference-counts input completion across streams.
- Control path: `applyControls(stream, ctrls, request)` targets capture device.
- Request support passthrough: `allocateRequests()`, `supportsRequests()` via `MediaDevice`.

**Dependencies**
- libcamera media/video/request abstractions (`MediaDevice`, `V4L2M2MDevice`, `V4L2VideoDevice`, `V4L2Request`).
- Stream/framebuffer/control core APIs.
- Registered compatibles: `"mtk-mdp"`, `"pxp"`.

**Integration role**
- Base converter backend used directly for generic hardware and wrapped by DW100 module for dewarper-specific behavior.

**Risks**
- `queueBuffers()` only sanity-checks output buffer uniqueness/count; invalid stream keys can still reach `streams_.at(stream)` and fail hard.
- Partial queue failure handling is minimal (if one stream queue fails after others succeeded, rollback is not shown).
- `allocateRequests()` / `supportsRequests()` include `\todo` around `acquire()` placement, suggesting lifecycle/locking technical debt.

**Study notes**
- Review header for exception/abort policy around `map::at`.
- Trace call-sites of `validateOutput()` and `configure()` to confirm when adjustments propagate back to pipeline config.

---

## `sources/multimedia/libcamera/src/libcamera/converter/meson.build`

**Purpose**
- Build-system registration for converter sources.

**Important symbols / configuration**
- Adds to `libcamera_internal_sources`:
  - `converter_dw100.cpp`
  - `converter_dw100_vertexmap.cpp`
  - `converter_v4l2_m2m.cpp`

**Dependencies**
- Implicitly ties these units into libcamera internal build; no conditional guards shown in this snippet.

**Integration role**
- Ensures DW100 and generic V4L2 M2M converter code are compiled into the internal library target.

**Risks**
- No per-feature gating visible here; portability/availability is likely handled elsewhere (headers, runtime probing, or global meson options).

**Study notes**
- Check parent meson files for platform conditionals and kernel-header availability checks (e.g., `linux/dw100.h`).

