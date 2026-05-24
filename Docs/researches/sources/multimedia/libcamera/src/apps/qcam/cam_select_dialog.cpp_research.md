# Research: sources/multimedia/libcamera/src/apps/qcam/cam_select_dialog.cpp

Source group: `group-025388-332861530d22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/apps/qcam/cam_select_dialog.cpp`
- **Purpose:** Implements a `QDialog` to choose camera ID and display camera metadata (location/model).
- **Important symbols/config:** `CameraSelectorDialog::CameraSelectorDialog`, `getCameraId()`, hotplug helpers `addCamera()/removeCamera()`, metadata refresh `updateCameraInfo()`.
- **Dependencies:** Qt Widgets (`QComboBox`, `QLabel`, `QDialogButtonBox`, `QFormLayout`, screen geometry APIs) and libcamera (`CameraManager`, `Camera::properties()`, `properties::Location/Model`).
- **Integration role:** Used by main window camera-selection flow and hotplug updates.
- **Risks/study notes:** If `cm_->get()` fails, labels keep prior values (stale UI state). `removeCamera()` does not guard missing index explicitly. Good small-screen handling via minimum-width clamp.

## `sources/multimedia/libcamera/src/apps/qcam/cam_select_dialog.h`
- **Purpose:** Declares camera selection dialog API and UI state.
- **Important symbols/config:** `cm_` manager pointer, UI members (`cameraIdComboBox_`, `cameraLocation_`, `cameraModel_`), public methods for hotplug + info update.
- **Dependencies:** libcamera camera/property headers and Qt `QDialog`.
- **Integration role:** Thin UI boundary between `MainWindow` and `CameraManager`.
- **Risks/study notes:** Holds non-owning `CameraManager *`; lifetime must outlive dialog.

## `sources/multimedia/libcamera/src/apps/qcam/format_converter.cpp`
- **Purpose:** Software conversion path from many libcamera pixel formats to RGB output for Qt rendering.
- **Important symbols/config:** `configure()` maps `PixelFormat` to internal `FormatFamily` and layout parameters; `convert()` dispatches to `convertRGB`, `convertYUVPacked`, `convertYUVPlanar`, `convertYUVSemiPlanar`; `yuv_to_rgb()` fixed-point conversion.
- **Dependencies:** libcamera format constants, `Image` plane access, `QImage` data loading/writing.
- **Integration role:** Used by `ViewFinderQt` when zero-copy display format is unavailable.
- **Risks/study notes:** YUV loops process 2 pixels per step (`x += 2`), so odd widths are a potential edge case. Assumes stride/subsampling relationships are valid for all input streams.

## `sources/multimedia/libcamera/src/apps/qcam/format_converter.h`
- **Purpose:** Declares converter interface and internal state for per-format conversion.
- **Important symbols/config:** `FormatFamily` enum, per-family parameters (`horzSubSample_`, channel positions, `bpp_`, etc.), `configure()` + `convert()`.
- **Dependencies:** Qt `QSize`, libcamera `PixelFormat`.
- **Integration role:** Shared helper owned by Qt viewfinder implementation.
- **Risks/study notes:** Stateful object; must call `configure()` before `convert()` for correctness.

## `sources/multimedia/libcamera/src/apps/qcam/main.cpp`
- **Purpose:** Application entrypoint: parse CLI options, initialize Qt/libcamera, launch `MainWindow`.
- **Important symbols/config:** `parseOptions()` registers `--camera`, `--renderer`, `--stream`, `--verbose`; `signalHandler()` triggers app quit on `SIGINT`.
- **Dependencies:** Qt app runtime, libcamera `CameraManager`, shared option parsers from `../common`.
- **Integration role:** Bootstraps all runtime services and hands option state to UI controller.
- **Risks/study notes:** Signal handler calls Qt code from POSIX signal context (common but not strictly async-signal-safe). `CameraManager::start()` failures are surfaced cleanly.

## `sources/multimedia/libcamera/src/apps/qcam/main_window.cpp`
- **Purpose:** Core controller for qcam UI, camera lifecycle, request/buffer pipeline, hotplug, saving images/raw.
- **Important symbols/config:** Custom events `CaptureEvent`/`HotplugEvent`; `openCamera()`, `startCapture()/stopCapture()`, `requestComplete()/processCapture()/renderComplete()` capture loop; toolbar actions; raw save path via `DNGWriter` (when TIFF enabled).
- **Dependencies:** libcamera camera/config/request/buffer APIs, Qt UI/event/thread primitives, `ViewFinder` backends, `Image` mappings.
- **Integration role:** Central orchestrator between camera manager thread callbacks and GUI rendering thread.
- **Risks/study notes:** Event-driven handoff avoids heavy work in libcamera callback thread, but per-frame event posting can backlog under load. RAW save uses modal file dialog during capture path, which can temporarily affect buffer availability. Queue/request error paths are mostly handled, but some requeue failures are only logged.

## `sources/multimedia/libcamera/src/apps/qcam/main_window.h`
- **Purpose:** Declares `MainWindow` state machine and UI/capture interfaces.
- **Important symbols/config:** Option enum (`OptCamera`, `OptRenderer`, etc.), slots for capture/render/save, buffer queues (`freeBuffers_`, `doneQueue_`, `freeQueue_`), mutex guarding queue structures.
- **Dependencies:** Qt main window/timer/mutex/queue types and libcamera camera pipeline types.
- **Integration role:** Contract surface for qcam’s primary runtime behavior.
- **Risks/study notes:** Large mutable state; correctness depends on queue discipline and stop/start ordering.

## `sources/multimedia/libcamera/src/apps/qcam/meson.build`
- **Purpose:** Build definition for qcam executable and Qt preprocessing (MOC/resources).
- **Important symbols/config:** `qt6_dep` with modules (`Core`, `Gui`, `OpenGL`, `OpenGLWidgets`, `Widgets`), source/header/resource lists, compiler-flag adjustments for known GCC/Qt warnings, executable linkage.
- **Dependencies:** Meson Qt6 module, `apps_lib`, `libcamera_public`, optional `libtiff`, `libatomic`.
- **Integration role:** Enables/disables qcam feature based on Qt availability and wires generated Qt artifacts.
- **Risks/study notes:** Resource dependency rebuild caveat is explicitly documented (`qt6.preprocess` chain not fully tracked).

## `sources/multimedia/libcamera/src/apps/qcam/message_handler.cpp`
- **Purpose:** Installs a Qt message handler that suppresses `QtDebugMsg` unless verbose mode is enabled.
- **Important symbols/config:** Static `handler_` (previous handler) and `verbose_`; constructor installs callback; `handleMessage()` filters debug logs.
- **Dependencies:** Qt global message handling APIs.
- **Integration role:** Runtime logging policy configured early in `main`.
- **Risks/study notes:** Assumes prior handler exists and is callable; global static policy affects whole process logging behavior.

## `sources/multimedia/libcamera/src/apps/qcam/message_handler.h`
- **Purpose:** Declares minimal wrapper around Qt message-handler override.
- **Important symbols/config:** `MessageHandler(bool verbose)` and static callback/state.
- **Dependencies:** `QtGlobal` for message types.
- **Integration role:** Cleanly exposes log filtering without scattering conditionals.
- **Risks/study notes:** Singleton-like global behavior; multiple instantiations change shared static state.

## `sources/multimedia/libcamera/src/apps/qcam/viewfinder.h`
- **Purpose:** Abstract interface for viewfinder backends (Qt painter vs OpenGL).
- **Important symbols/config:** `nativeFormats()`, `setFormat()`, `render()`, `stop()`, `getCurrentImage()`.
- **Dependencies:** Qt image/size containers, libcamera pixel/frames/color-space.
- **Integration role:** Allows `MainWindow` to run backend-agnostic capture/render loop.
- **Risks/study notes:** Contract requires backend to manage buffer return timing correctly (`renderComplete` signal on concrete classes).

## `sources/multimedia/libcamera/src/apps/qcam/viewfinder_gl.cpp`
- **Purpose:** OpenGL shader-based renderer supporting YUV/RGB and several raw Bayer formats.
- **Important symbols/config:** `supportedFormats`, dynamic shader selection (`selectFormat`), colorspace conversion macro generation (`selectColorSpace`), GL texture upload per format (`doRender`), shader lifecycle (`create*Shader`, `removeShader`).
- **Dependencies:** Qt OpenGL stack (`QOpenGLWidget`, shaders, textures), libcamera formats/colorspace, shader assets in qrc.
- **Integration role:** Optional high-performance renderer when `--renderer gles` is selected.
- **Risks/study notes:** Uses legacy GL texture formats/constants (`GL_LUMINANCE`, `GL_TEXTURE_2D`) that may be fragile on strict modern contexts. Correctness depends on per-format stride/subsampling math and shader defines; this file is a key place to study if display colors/layout look wrong.

## `sources/multimedia/libcamera/src/apps/qcam/viewfinder_gl.h`
- **Purpose:** Declares OpenGL backend implementation and rendering state.
- **Important symbols/config:** Shader members, texture array, uniform handles, format/subsampling fields, mutex and current frame pointers.
- **Dependencies:** Qt OpenGL objects and libcamera framebuffer/format types.
- **Integration role:** Concrete `ViewFinder` used by `MainWindow`.
- **Risks/study notes:** Many format-specific fields must stay coherent with `selectFormat()/doRender()` logic.

## `sources/multimedia/libcamera/src/apps/qcam/viewfinder_qt.cpp`
- **Purpose:** QWidget/QPainter viewfinder with zero-copy for native Qt pixel formats and software conversion fallback.
- **Important symbols/config:** `nativeFormats` map, `setFormat()` choosing zero-copy vs converter, `render()` buffer retention/release logic, `paintEvent()` letterboxing + idle icon rendering.
- **Dependencies:** Qt painting/image APIs, libcamera format constants, `FormatConverter`, mapped `Image`.
- **Integration role:** Default renderer (`--renderer qt`) and compatibility path for non-GL environments.
- **Risks/study notes:** Zero-copy path derives stride heuristically (`bytesused / height`) with explicit TODO; unusual plane layout could misrender. Buffer ownership is carefully swapped to ensure returned buffers are signaled once replaced.

## `sources/multimedia/libcamera/src/apps/qcam/viewfinder_qt.h`
- **Purpose:** Declares Qt painter backend and its rendering/buffer state.
- **Important symbols/config:** `FormatConverter converter_`, current format/placement fields, stop icon cache, `buffer_` + `image_` with mutex.
- **Dependencies:** Qt widget/image classes and libcamera framebuffer/pixel format headers.
- **Integration role:** Concrete `ViewFinder` implementation paired with software conversion support.
- **Risks/study notes:** Rendering correctness and throughput hinge on converter configuration and buffer-release timing through `renderComplete`.

