# Research: sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/rzg2l-cru.cpp

Source group: `group-025441-2c37450af987`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/mali-c55.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/mali-c55.cpp)
- **Purpose:** Implements the full libcamera pipeline handler for ARM Mali-C55 ISP, including camera discovery, stream configuration, buffer lifecycle, IPA interaction, and request completion for three input modes: TPG, inline sensor, and memory-to-memory via CRU/IVC.
- **Important symbols/configuration:** `kMaliC55BufferCount=8`, format map `maliC55FmtToCode`, size limits (`kMaliC55MinInputSize`, `kMaliC55MinSize`, `kMaliC55MaxSize`), fixed internal ISP code `kMaliC55ISPInternalFormat`; core classes `MaliC55CameraData`, `MaliC55CameraConfiguration`, `PipelineHandlerMaliC55`, and per-request tracking `MaliC55FrameInfo`.
- **Dependencies:** Heavy use of libcamera internals (`PipelineHandler`, `CameraSensor`, `DelayedControls`, V4L2 subdev/video wrappers), Linux media/V4L2 entities/routes/selections, and Mali C55 IPA proxy (`ipa::mali_c55::IPAProxyMaliC55`).
- **Integration role:** Bridges media graph topology to libcamera camera objects; negotiates sensor/resizer/video-node formats; routes FR/DS pipelines; maps/unmaps params/stats buffers to IPA; orchestrates async callbacks (`bufferReady`, IPA `paramsComputed`/`statsProcessed`) into request completion.
- **Risks/issues spotted:** `adjustRawSizes()` has a likely bug in nearest-size selection (`dist = distance` instead of `distance = dist`), which can pick wrong RAW size; several topology assumptions use fixed link/pad indices (`links()[0]`, pad numbers), fragile for non-reference graphs; many flows rely on `ASSERT()` after potentially nullable operations (underrun paths), so robustness differs between debug/release behavior.
- **Study notes:** Good file for understanding libcamera pipeline patterns: stream-role to pipe assignment, dual-path (RAW vs processed) routing setup, delayed sensor control application on frame-start, and request-state synchronization across capture + IPA metadata pipelines.

## [sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/meson.build)
- **Purpose:** Registers Mali-C55 pipeline sources in libcamera internal build.
- **Important symbols/configuration:** Adds exactly `mali-c55.cpp` and `rzg2l-cru.cpp` to `libcamera_internal_sources`.
- **Dependencies:** Meson build system and libcamera internal source aggregation.
- **Integration role:** Ensures both the main handler and CRU helper compile into the pipeline subsystem.
- **Risks:** No conditional guards here; feature gating must occur elsewhere (runtime `match()` logic, Kconfig/kernel presence).
- **Study notes:** Minimal but confirms CRU helper is a first-class part of this pipeline target.

## [sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/rzg2l-cru.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/rzg2l-cru.cpp)
- **Purpose:** Implements CRU-side capture helper used by Mali-C55 memory-input mode (sensor -> CSI2 -> CRU output -> IVC -> ISP).
- **Important symbols/configuration:** `bitDepthToFmt` maps Bayer bit depth to CRU raw fourcc (`RAW_CRU10/12/14`); key methods `init()`, `configure()`, `start()/stop()`, `queueBuffer()/returnBuffer()`, `initCRUSizes()`.
- **Dependencies:** `CameraSensor`, `V4L2Subdevice`, `V4L2VideoDevice`, media graph regex discovery, `BayerFormat` decoding from mbus code, request/buffer internals.
- **Integration role:** Provides buffer pool and format propagation for m2m path; gives Mali pipeline sensor/capability abstraction (`sizes()`, `resolution()`, `sensor()`).
- **Risks/issues spotted:** `bitDepthToFmt.at(...)` throws on unsupported depths (e.g., RAW8/16) after only `isValid()` check; `initCRUSizes()` assigns `csi2Resolution_ = csi2Sizes_.back()` without guarding empty filtered list; `init()` assumes first sink link is the sensor source.
- **Study notes:** This file encapsulates CRU differences cleanly, letting `mali-c55.cpp` treat memory input similarly to inline mode via variant dispatch.

## [sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/rzg2l-cru.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/libcamera/pipeline/mali-c55/rzg2l-cru.h)
- **Purpose:** Declares `RZG2LCRU` helper class API consumed by the Mali-C55 pipeline handler.
- **Important symbols/configuration:** Public capability/query methods (`sizes()`, `resolution()`, `sensor()/csi2()/cru()/output()`), control path (`init()`, `configure()`), and streaming/buffer lifecycle (`start()`, `stop()`, `queueBuffer()`, `returnBuffer()`, `freeBuffers()`).
- **Dependencies:** Forward declarations of `CameraSensor`, `FrameBuffer`, `MediaDevice`, `Request`, plus V4L2 wrapper headers.
- **Integration role:** Provides abstraction boundary so pipeline handler can switch between inline and CRU memory-input cameras through one variant branch.
- **Risks:** Exposes raw pointers to owned internals; caller ordering/lifetime discipline is required.
- **Study notes:** Header shows CRU helper is stateful (cached sizes/resolution + owned exported buffers), not just a stateless format utility.

