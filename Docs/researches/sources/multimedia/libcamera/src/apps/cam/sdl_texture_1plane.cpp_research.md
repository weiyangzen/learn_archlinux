# Research: sources/multimedia/libcamera/src/apps/cam/sdl_texture_1plane.cpp

Source group: `group-025382-87c89190617b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/apps/cam/camera_session.cpp`
- **Purpose:** Implements per-camera capture lifecycle: camera lookup/acquire, stream config generation/validation, sink selection, buffer/request setup, capture loop, and shutdown.
- **Important symbols/config:** `CameraSession::start/startCapture/stop`, `queueRequest()`, `requestComplete()/processRequest()`, `sinkRelease()`, options gates (`OptStream`, `OptDisplay`, `OptFile`, `OptSDL`, `OptCaptureScript`, `OptStrictFormats`, `OptMetadata`, `OptOrientation`, `OptCapture`).
- **Dependencies/integration:** Uses libcamera core (`Camera`, `CameraConfiguration`, `Request`, `FrameBufferAllocator`, controls/properties IDs), app `EventLoop` for deferred request processing, and pluggable `FrameSink` implementations (`FileSink`, `KMSSink`, `SDLSink`).
- **Risks/study notes:** Multiple compile-time feature paths (`HAVE_KMS`, `HAVE_SDL`); async sink path relies on `requestProcessed` signal correctness; capture limit logic uses separate `queueCount_` vs `captureCount_` (important when analyzing frame pacing/termination); metadata printing traverses all request metadata per frame (potentially noisy/slow).

## FILE: `sources/multimedia/libcamera/src/apps/cam/camera_session.h`
- **Purpose:** Declares `CameraSession` API and state for one camera capture session.
- **Important symbols/config:** `captureDone` signal, `isValid()`, `start()/stop()`, private request/sink callbacks, state counters (`queueCount_`, `captureCount_`, `captureLimit_`), `streamNames_`, `allocator_`, `requests_`.
- **Dependencies/integration:** Bridges options parser output to libcamera camera/config/request objects and sink abstraction.
- **Risks/study notes:** Lifetime/ownership split across `shared_ptr<Camera>` and `unique_ptr` members; understanding callback ordering is key before changing request reuse or sink behavior.

## FILE: `sources/multimedia/libcamera/src/apps/cam/capture-script.yaml`
- **Purpose:** Example capture script schema usage for frame-indexed control changes.
- **Important symbols/config:** Top-level `properties` (example `loop: 460`) and `frames` list mapping frame number -> controls (`Brightness` ramp up/down).
- **Dependencies/integration:** Consumed by `CaptureScript` parser and applied via `CameraSession::queueRequest()` per frame.
- **Risks/study notes:** File comments describe constraints (monotonic frame ids, loop bound rules) but no formal schema enforcement beyond parser checks.

## FILE: `sources/multimedia/libcamera/src/apps/cam/capture_script.cpp`
- **Purpose:** YAML parser + control value decoder converting script file into `frameId -> ControlList`.
- **Important symbols/config:** `parseScript()/parseProperties()/parseFrames()/parseFrame()/parseControl()`, `unpackControl()` with scalar/array/rectangle branches, `loop_`, `frameControls_`, `controls_` name map from active camera capabilities.
- **Dependencies/integration:** Uses `libyaml` event API and libcamera control typing (`ControlId`, `ControlValue`, `Rectangle`); `frameControls()` is called at request queue time.
- **Risks/study notes:** Error handling is strict and fails unsupported controls/properties; numeric parsing uses `atoi/strtol/strtoll/strtof` with limited range/format validation; complex type support is partial (`Size` TODO); parser logic is event-order sensitive and worth tracing with malformed YAML tests.

## FILE: `sources/multimedia/libcamera/src/apps/cam/capture_script.h`
- **Purpose:** Declares script parser, event helpers, and control unpacking methods.
- **Important symbols/config:** `EventPtr` RAII for `yaml_event_t`, `valid()`, `frameControls()`, parser stages and unpack helpers.
- **Dependencies/integration:** Exposes minimal runtime surface to `CameraSession` while encapsulating YAML parse internals.
- **Risks/study notes:** Parser state (`yaml_parser_t parser_`) is instance-owned; changes to parse flow must preserve event consumption invariants.

## FILE: `sources/multimedia/libcamera/src/apps/cam/drm.cpp`
- **Purpose:** Implements DRM/KMS object model wrappers and atomic commit plumbing for display output.
- **Important symbols/config:** `Object/Property/Blob/Mode/Crtc/Encoder/Connector/Plane/FrameBuffer/AtomicRequest/Device`; `Device::init/openCard/getResources/createFrameBuffer`; async event hook `pageFlipComplete`.
- **Dependencies/integration:** Uses libdrm (`drmMode*`, atomic APIs, GEM close, PRIME fd import) and app `EventLoop`; backing layer for `KMSSink`.
- **Risks/study notes:** Runtime selection of `/dev/dri/card*` may pick unexpected device on multi-GPU systems; property discovery/setup failures can abort pipeline bring-up; framebuffer import/add failures are common integration fault points (format/stride mismatch).

## FILE: `sources/multimedia/libcamera/src/apps/cam/drm.h`
- **Purpose:** Public helper interface for DRM/KMS abstractions used by sink code.
- **Important symbols/config:** Object type enums, plane/connector/encoder topology accessors, `AtomicRequest::Flags` (`AllowModeset`, `Async`, `TestOnly`), `Device::requestComplete` signal.
- **Dependencies/integration:** Wraps low-level libdrm handles behind C++ ownership/signals; consumed primarily by `KMSSink`.
- **Risks/study notes:** `objects_` stores raw pointers to list elements; safe only while owning lists remain stable and object lifetimes unchanged.

## FILE: `sources/multimedia/libcamera/src/apps/cam/file_sink.cpp`
- **Purpose:** Sink that writes captured frames to disk as raw binary, PPM, or DNG (if enabled).
- **Important symbols/config:** `setFilePattern()` suffix-based file type detection, `mapBuffer()` memory mapping, `processRequest()` iterates all stream buffers, `writeBuffer()` performs format-specific writes and `#` pattern expansion.
- **Dependencies/integration:** Extends `FrameSink`; uses `Image` mapper and optional `DNGWriter`/`PPMWriter`; selected by `--file`.
- **Risks/study notes:** Synchronous disk I/O can throttle capture; append-vs-truncate behavior depends on whether filename contains `#`; payload size guards log but continue with truncated write length.

## FILE: `sources/multimedia/libcamera/src/apps/cam/file_sink.h`
- **Purpose:** Declares file-output sink and per-buffer mapping cache.
- **Important symbols/config:** `kDefaultFilePattern`, `FileType` enum, `mappedBuffers_`, `streamNames_`.
- **Dependencies/integration:** Inherits `FrameSink`; optional camera pointer only for TIFF/DNG path.
- **Risks/study notes:** Buffer-to-image map assumes stable buffer identity across request reuse.

## FILE: `sources/multimedia/libcamera/src/apps/cam/frame_sink.cpp`
- **Purpose:** Default no-op implementations for optional sink lifecycle hooks.
- **Important symbols/config:** `configure/mapBuffer/start/stop` return success by default; main behavioral contract documented around `processRequest()`.
- **Dependencies/integration:** Base class used by file/KMS/SDL sinks.
- **Risks/study notes:** Contract requires async sinks to emit `requestProcessed`; violating this stalls request recycling upstream.

## FILE: `sources/multimedia/libcamera/src/apps/cam/frame_sink.h`
- **Purpose:** Abstract interface for post-capture frame consumers.
- **Important symbols/config:** Pure virtual `processRequest(Request *)`, optional lifecycle hooks, `requestProcessed` signal for async completion.
- **Dependencies/integration:** Central extension seam for output backends in `CameraSession`.
- **Risks/study notes:** API shape assumes sink sees whole request (multi-stream coordination responsibility is sink-local).

## FILE: `sources/multimedia/libcamera/src/apps/cam/kms_sink.cpp`
- **Purpose:** DRM/KMS display sink implementing async page-flip pipeline with simple composition selection.
- **Important symbols/config:** Connector discovery, `configure()/selectPipeline()/configurePipeline()`, `setupComposition()/testModeSet()`, request queue state (`pending_`, `queued_`, `active_`), optional `COLOR_ENCODING`/`COLOR_RANGE`.
- **Dependencies/integration:** Built on `DRM::Device` wrappers; integrates with `CameraSession` async requeue via `requestProcessed`.
- **Risks/study notes:** Intentionally drops frames when queue full (rate adaptation); several TODO-level error paths are weak (commit failures logged, minimal recovery); stride heuristics for multi-plane formats are approximate and should be audited against driver expectations.

## FILE: `sources/multimedia/libcamera/src/apps/cam/kms_sink.h`
- **Purpose:** Declares KMS sink state machine and DRM resource bindings.
- **Important symbols/config:** Nested `Request` pairing DRM atomic request with camera request; composition rectangles `src_/dst_`; mutex-protected pending/queued/active pointers.
- **Dependencies/integration:** Couples libcamera frames to DRM atomic commits.
- **Risks/study notes:** Concurrency correctness hinges on lock scope in `processRequest()` and `requestComplete()`; pointer members to DRM topology require stable `Device` lifetime.

## FILE: `sources/multimedia/libcamera/src/apps/cam/main.cpp`
- **Purpose:** CLI entrypoint (`cam`) handling option parsing, camera manager lifecycle, sessions, capture run loop, and signal/hotplug handling.
- **Important symbols/config:** `CamApp`, `parseOptions()` option tree (`--camera` with child options), `run()` phased flow (list, create sessions, info, start capture, monitor, stop), `cameraName()` property-based labeling.
- **Dependencies/integration:** Uses `OptionsParser`, `EventLoop`, `CameraManager`, and `CameraSession`; `signalfd` + blocked `SIGINT` for controlled shutdown.
- **Risks/study notes:** Multiple session support depends on per-camera option children; capture only starts for sessions with `OptCapture`; monitor and capture both increment `loopUsers_`, so termination reasoning should include both signal and captureDone paths.

## FILE: `sources/multimedia/libcamera/src/apps/cam/main.h`
- **Purpose:** Central enum of CLI option IDs.
- **Important symbols/config:** Option chars and extended IDs (`OptStrictFormats`, `OptMetadata`, `OptCaptureScript`).
- **Dependencies/integration:** Shared by parser and session logic.
- **Risks/study notes:** Any option ID change impacts parser wiring and downstream `options_.isSet(...)` checks.

## FILE: `sources/multimedia/libcamera/src/apps/cam/meson.build`
- **Purpose:** Build definition for `cam` binary with optional KMS/SDL/JPEG feature gates.
- **Important symbols/config:** `cam_sources`, `cam_deps`, feature toggles adding `-DHAVE_KMS`, `-DHAVE_SDL`, `-DHAVE_LIBJPEG`, and conditional source lists.
- **Dependencies/integration:** Hard requirements include `libevent`; optional dependencies controlled by Meson options (`cam-output-kms`, `cam-output-sdl2`, `cam-jpeg`).
- **Risks/study notes:** Runtime behavior diverges significantly by compile flags; research and bug triage should always note built feature set.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_sink.cpp`
- **Purpose:** SDL-based preview sink for single-stream display with per-format texture backends.
- **Important symbols/config:** `singlePlaneFormatToSDL()`, `configure()` texture selection (`SDLTexture1Plane`, `SDLTextureNV`, optional `SDLTextureMJPG`), `start()/stop()` SDL lifecycle, periodic `processSDLEvents()`, `renderBuffer()`.
- **Dependencies/integration:** Uses SDL2, `EventLoop` timer polling, `Image` buffer mapping; selected by `--sdl`.
- **Risks/study notes:** Currently processes only first buffer/request stream; event timer comment notes stop/start cancellation gap; rendering path is synchronous and can affect throughput.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_sink.h`
- **Purpose:** Declares SDL sink resources and buffer mapping cache.
- **Important symbols/config:** `mappedBuffers_`, `texture_`, raw SDL window/renderer handles, `init_` guard.
- **Dependencies/integration:** Inherits `FrameSink`; delegates pixel-format-specific upload to `SDLTexture` subclasses.
- **Risks/study notes:** Correct teardown order is important to avoid SDL resource leaks.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_texture.cpp`
- **Purpose:** Base texture resource creation/destruction wrapper.
- **Important symbols/config:** `SDLTexture::create()` with `SDL_TEXTUREACCESS_STREAMING`, destructor calling `SDL_DestroyTexture`.
- **Dependencies/integration:** Used by all SDL texture subclasses.
- **Risks/study notes:** Returns `-ENOMEM` on texture creation failure; callers must propagate and stop sink init.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_texture.h`
- **Purpose:** Abstract interface for updating SDL textures from libcamera plane spans.
- **Important symbols/config:** `update(...)` pure virtual, stored geometry/format/stride metadata, `get()` accessor.
- **Dependencies/integration:** Shared polymorphic backend for sink format handling.
- **Risks/study notes:** `update()` contracts rely on caller providing correct plane count/layout.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_texture_1plane.cpp`
- **Purpose:** Upload path for packed single-plane pixel formats.
- **Important symbols/config:** Asserts one plane and exact `height*stride` byte size, then `SDL_UpdateTexture`.
- **Dependencies/integration:** Chosen for RGB/BGR/RGBA-like and packed YUV formats mapped by `singlePlaneFormatToSDL`.
- **Risks/study notes:** Hard asserts mean debug builds catch mismatches early; release builds may skip validation.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_texture_1plane.h`
- **Purpose:** Declares final single-plane texture updater.
- **Important symbols/config:** Inherits constructors and overrides `update`.
- **Dependencies/integration:** Thin specialization used by `SDLSink`.
- **Risks/study notes:** No extra state, so behavior is entirely in update-time assumptions.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_texture_mjpg.cpp`
- **Purpose:** MJPEG decode backend converting compressed input to RGB for SDL upload.
- **Important symbols/config:** `JpegErrorManager` with `setjmp/longjmp` error escape, `decompress()`, RGB scratch buffer `rgb_`, `update()` pipeline.
- **Dependencies/integration:** Requires libjpeg and `HAVE_LIBJPEG`; selected when stream format is `MJPEG`.
- **Risks/study notes:** Decode errors are logged and texture still updated with previous/partial buffer unless caller gates on return; CPU decode cost can dominate at high FPS/resolution.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_texture_mjpg.h`
- **Purpose:** Declares MJPEG SDL texture subclass.
- **Important symbols/config:** `decompress()` helper and owned RGB buffer.
- **Dependencies/integration:** Optional backend in SDL sink feature matrix.
- **Risks/study notes:** Buffer sizing tied to configured `rect` and `stride`; format/size mismatch would surface at decode/upload time.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_texture_yuv.cpp`
- **Purpose:** NV12/NV21 two-plane uploader for SDL versions supporting `SDL_UpdateNVTexture`.
- **Important symbols/config:** `SDLTextureNV` ctor format assert, `update()` asserts plane sizes and uploads Y + UV planes.
- **Dependencies/integration:** Compiled only under `SDL_VERSION_ATLEAST(2, 0, 16)`.
- **Risks/study notes:** Strict size assumptions (`Y = h*stride`, `UV = h*stride/2`) must match libcamera buffer layout.

## FILE: `sources/multimedia/libcamera/src/apps/cam/sdl_texture_yuv.h`
- **Purpose:** Declares NV texture subclass under SDL version guard.
- **Important symbols/config:** `SDLTextureNV` constructor and `update` override.
- **Dependencies/integration:** Conditional API surface based on SDL compile-time version.
- **Risks/study notes:** Feature availability differs by SDL version, affecting runtime format support matrix.

