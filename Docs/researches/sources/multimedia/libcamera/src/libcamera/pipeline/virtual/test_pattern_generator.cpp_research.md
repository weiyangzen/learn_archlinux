# Research: sources/multimedia/libcamera/src/libcamera/pipeline/virtual/test_pattern_generator.cpp

Source group: `group-025452-5171bf827277`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/README.md`
- **Purpose**: Documents the virtual pipeline handler and YAML schema used to emulate external cameras for testing.
- **Important symbols/config**: `supported_formats` (`width`, `height`, `frame_rates`), `test_pattern` (`bars|lines`), `frames.path` (single `.jpg` or directory), `location`, `model`.
- **Dependencies**: Conceptual dependency on `Parser`, `YamlParser::parse()`, and `VirtualCameraData`.
- **Integration role**: Serves as the contract between config authors and `config_parser.cpp`; describes parse flow (`parseConfigFile` → per-camera parse helpers).
- **Risks**: Doc says camera IDs map to properties and defaults apply, but runtime behavior around invalid/empty lists and file filtering is stricter/implementation-specific.
- **Study notes**: Use this as schema baseline, then verify exact edge-case behavior in parser code.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/config_parser.cpp`
- **Purpose**: Parses virtual camera YAML into `VirtualCameraData` instances and sets camera controls/properties.
- **Important symbols/config**:
  - `ConfigParser::parseConfigFile()`, `parseCameraConfigData()`
  - Parsers: `parseSupportedFormats`, `parseFrameGenerator`, `parseLocation`, `parseModel`
  - Populates `config_.id`, `config_.resolutions`, `config_.frame`, `properties_`, `controlInfo_`
  - Sets `FrameDurationLimits` from first resolution’s min/max FPS and enables `draft::FaceDetectModeOff` only.
- **Dependencies**: `YamlParser`, `ValueNode`, `PipelineHandler`, libcamera control/property IDs, `std::filesystem`, `strverscmp`.
- **Integration role**: Entry point from pipeline `match()`; failures skip per-camera entries; successful configs feed camera creation.
- **Risks**:
  - If `supported_formats` key exists but list is empty, later `resolutions[0]` access can be unsafe.
  - No explicit check that frame rates are positive; zero/negative could break frame-duration math.
  - Directory mode accepts any regular files (not strictly `.jpg`), decode failure deferred to generator creation.
- **Study notes**: Trace defaulting behavior carefully (`frames` missing => `ColorBars`; invalid location/pattern hard-fail per camera).

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/config_parser.h`
- **Purpose**: Declares parser API for virtual camera config ingestion.
- **Important symbols/config**: Public `parseConfigFile(File&, PipelineHandler*)`; private helper parse methods for formats/frame/location/model.
- **Dependencies**: `File`, `PipelineHandler`, `ValueNode`, `VirtualCameraData`.
- **Integration role**: Used by `PipelineHandlerVirtual::match()` to transform YAML into camera-private data objects.
- **Risks**: Interface uses integer error returns for helpers; caller must consistently treat nonzero as fatal for per-camera parse.
- **Study notes**: Good map for parser responsibilities before reading implementation details.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/frame_generator.h`
- **Purpose**: Defines abstract frame generation interface used by virtual streams.
- **Important symbols/config**: `FrameGenerator::configure(Size)`, `generateFrame(Size, FrameBuffer*)`.
- **Dependencies**: `FrameBuffer`, `Size`.
- **Integration role**: Common polymorphic contract for test-pattern and image-backed generators.
- **Risks**: No explicit thread-safety or lifecycle constraints in interface; correctness depends on pipeline call ordering.
- **Study notes**: Central seam for extending new synthetic frame sources.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/image_frame_generator.cpp`
- **Purpose**: Implements image-sequence-backed frame generation in NV12.
- **Important symbols/config**:
  - Factory `ImageFrameGenerator::create(ImageFrames&)`
  - Uses `libyuv::MJPGSize`, `MJPGToNV12`, `NV12Scale`, `NV12Copy`
  - `configure()` pre-scales all source frames to stream size
  - `generateFrame()` cycles frames, advancing every `frameRepeat` (4) outputs.
- **Dependencies**: `File`, logging, `MappedFrameBuffer`, libyuv, filesystem paths prepared upstream.
- **Integration role**: Selected when config chooses `frames`; supplies per-request pixel data into mapped output planes.
- **Risks**:
  - MJPG conversion error logs but still stores buffer; may propagate bad frame data.
  - Memory scales with number/size of source images (stores original + scaled copies).
  - Assumes NV12 two-plane layout/stride equals width.
- **Study notes**: Performance tradeoff is front-loaded decode/scale for predictable per-frame copy cost.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/image_frame_generator.h`
- **Purpose**: Declares image frame config struct and generator class.
- **Important symbols/config**: `ImageFrames{ std::vector<std::filesystem::path> files }`, `ImageFrameGenerator::create`, private `frameRepeat=4`, `ImageFrameData` (Y/UV + size).
- **Dependencies**: `FrameGenerator`, filesystem, buffer geometry types.
- **Integration role**: Carries parsed file list from config parser into runtime frame production.
- **Risks**: Holds raw pointer `ImageFrames *imageFrames_`; lifetime must remain valid via owning `VirtualCameraData`.
- **Study notes**: Header reveals frame advancement behavior is fixed compile-time constant.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/meson.build`
- **Purpose**: Build wiring for virtual pipeline sources and dependencies.
- **Important symbols/config**:
  - Sources: `config_parser.cpp`, `image_frame_generator.cpp`, `test_pattern_generator.cpp`, `virtual.cpp`
  - `dependency('libjpeg', required : true)`
  - Adds `libyuv_dep` and `libjpeg` to `libcamera_deps`
  - Includes `subdir('data')` for config install/sample assets.
- **Dependencies**: Meson project context where `libcamera_internal_sources` and `libyuv_dep` are defined.
- **Integration role**: Ensures virtual pipeline compiles and links with JPEG/libyuv conversion support.
- **Risks**: Hard required `libjpeg` can disable build portability where unavailable.
- **Study notes**: Confirms JPEG decode path is build-time mandatory for this handler.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/test_pattern_generator.cpp`
- **Purpose**: Implements synthetic test-pattern generation (color bars/diagonal lines) and ARGB→NV12 conversion.
- **Important symbols/config**:
  - `rotateLeft1Column<SampleSize>()` shifts template horizontally each frame for motion
  - `TestPatternGenerator::generateFrame()` maps buffer and calls `libyuv::ARGBToNV12`
  - `ColorBarsGenerator::configure()` creates 8-color vertical bars
  - `DiagonalLinesGenerator::configure()` creates alternating diagonal stripes.
- **Dependencies**: `MappedFrameBuffer`, `libyuv/convert_from_argb.h`, logging, C memory ops.
- **Integration role**: Default/fallback frame source when no image frames configured, or explicit `test_pattern`.
- **Risks**:
  - `lineWidth = size.width / 10` can be zero for very small widths, causing division by zero in diagonal pattern index math.
  - Color-bar width can be zero for very small widths; similar divide-by-zero risk.
- **Study notes**: Motion effect is generated by mutating template each frame, not by recomputing pattern.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/test_pattern_generator.h`
- **Purpose**: Declares test-pattern enum and generator classes.
- **Important symbols/config**: `enum class TestPattern { ColorBars, DiagonalLines }`, base `TestPatternGenerator` with `template_`, concrete `ColorBarsGenerator`/`DiagonalLinesGenerator`.
- **Dependencies**: `FrameGenerator`, framebuffer/geometry headers.
- **Integration role**: Type selected via config parser and instantiated in pipeline initialization.
- **Risks**: Only two patterns supported; unsupported strings fail camera config.
- **Study notes**: Clean extension point for adding additional synthetic patterns.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/virtual.cpp`
- **Purpose**: Full virtual pipeline handler implementation: camera registration, configuration, buffer export, request processing, start/stop lifecycle.
- **Important symbols/config**:
  - `VirtualCameraConfiguration::validate()` enforces max one stream, NV12, Rec709, supported sizes, buffer count=4
  - `PipelineHandlerVirtual::match()` loads `virtual.yaml`, parses configs, registers cameras
  - `initFrameGenerator()` chooses `ColorBarsGenerator`, `DiagonalLinesGenerator`, or `ImageFrameGenerator`
  - `queueRequestDevice()` stamps `SensorTimestamp`, dispatches async processing thread
  - `VirtualCameraData::processRequest()` fills metadata and generates frames.
- **Dependencies**: Core libcamera internals (`Camera`, `PipelineHandler`, `Request`, allocators), `DmaBufAllocator`, parser module, format/control/property IDs.
- **Integration role**: Bridges static YAML config into runtime camera devices and request completion flow.
- **Risks**:
  - `created_` singleton gate allows only one handler instance; mismanagement could block re-init scenarios.
  - Runtime assumes frame generators are initialized before configure/start.
  - Validation fallback to max resolution may hide unsupported requested sizes rather than failing.
- **Study notes**: Key control flow: `match()` (discover/register) → `generateConfiguration/configure` → `start` → `queueRequestDevice/processRequest` → `bufferCompleted`.

## `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/virtual.h`
- **Purpose**: Declares virtual camera private data model and shared types.
- **Important symbols/config**:
  - `using VirtualFrame = std::variant<TestPattern, ImageFrames>`
  - `VirtualCameraData::Configuration` with `id`, `resolutions`, `frame`, min/max size
  - `StreamConfig` holds `Stream`, `std::unique_ptr<FrameGenerator>`, sequence counter
  - `kMaxStream = 3`, `bufferCompleted` signal.
- **Dependencies**: libcamera object/thread/signal infrastructure; frame generator headers.
- **Integration role**: Central state carrier between parser output and pipeline runtime operations.
- **Risks**: Multi-stream structure exists but runtime comments indicate limited support; potential mismatch between declared capacity and tested behavior.
- **Study notes**: Understand this header first to map how parser-populated config fields drive runtime generation.

