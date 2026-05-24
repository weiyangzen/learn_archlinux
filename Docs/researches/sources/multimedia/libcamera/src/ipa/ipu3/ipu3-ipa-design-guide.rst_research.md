# Research: sources/multimedia/libcamera/src/ipa/ipu3/ipu3-ipa-design-guide.rst

Source group: `group-025393-e37c41413682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/ipa/ipu3/ipa_context.cpp`
- Purpose: Documentation-only translation unit describing the shared IPA context model (`IPASessionConfiguration`, `IPAActiveState`, `IPAFrameContext`, `IPAContext`) for IPU3.
- Important symbols/config: No executable logic; all content is Doxygen comments explaining grid, AF/AGC/AWB/tone-mapping state, sensor/session constants, and per-frame applied sensor values.
- Dependencies: Includes [`ipa_context.h`](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/ipu3/ipa_context.h) and relies on kernel/IPU3 types indirectly via that header.
- Integration role: Serves as architectural contract/documentation so algorithm modules and core IPA code share consistent semantics for context fields.
- Risks: Comment drift risk; if structs evolve in headers without matching docs, algorithm assumptions and maintainer understanding can diverge.
- Study notes: Treat this file as authoritative intent, while the header/callers define real behavior.

### `sources/multimedia/libcamera/src/ipa/ipu3/ipa_context.h`
- Purpose: Defines the core shared data structures for IPU3 IPA runtime state and configuration.
- Important symbols/config:
  - `IPASessionConfiguration`: immutable-per-session configuration (grid, AF grid, AGC min/max ranges, sensor timing/size).
  - `IPAActiveState`: latest algorithm outputs (AF focus/stability, AGC exposure/gain/modes, AWB gains/temp, tone-mapping gamma/LUT).
  - `IPAFrameContext`: per-frame state (`FrameContext` extension) storing effective sensor exposure/gain.
  - `IPAContext`: aggregate container with `configuration`, `activeState`, `FCQueue<IPAFrameContext> frameContexts`, and algorithm-populated `ctrlMap`.
- Dependencies: `linux/intel-ipu3.h` UAPI structs, libcamera controls/geometry/utils, and `libipa/fc_queue.h`.
- Integration role: Primary state-sharing boundary between IPA core orchestration (`ipu3.cpp`) and modular algorithms (`Module` interface).
- Risks: Mixed units/types (durations vs line counts vs gain multipliers vs gain codes) can cause subtle conversion bugs; concurrent lifecycle assumptions depend on correct frame queue use.
- Study notes: Trace every read/write of `context_.configuration`, `context_.activeState`, and `frameContexts` to understand control loop timing.

### `sources/multimedia/libcamera/src/ipa/ipu3/ipu3-ipa-design-guide.rst`
- Purpose: High-level architecture and lifecycle design document for the IPU3 IPA.
- Important symbols/config: Defines operational phases (`init`, `configure`, `start`, `queueRequest`, `computeParams`, `processStats`, `stop`), buffer mapping model, algorithm ordering, and sensor-control signaling.
- Dependencies: Conceptual dependency on IPU3 pipeline handler, CIO2, ImgU, shared params/stats UAPI structures, and algorithm list ordering.
- Integration role: Explains why `IPAContext` is split into session + frame context and how algorithm prepare/process phases connect to pipeline events.
- Risks: Potential staleness vs implementation (doc mentions single frame context “presently”, while code uses `FCQueue` ring).
- Study notes: Use this as control-flow map before reading [`ipu3.cpp`](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/ipu3/ipu3.cpp); it clarifies signal directions and responsibility boundaries.

### `sources/multimedia/libcamera/src/ipa/ipu3/ipu3.cpp`
- Purpose: Concrete IPU3 IPA module implementation (`IPAIPU3`) that orchestrates algorithms, control translation, buffer mapping, and pipeline signaling.
- Important symbols/config:
  - Constants constrain AWB grid search (`kMin/MaxGridWidth/Height`, `kMin/MaxCellSizeLog2`) and frame-context ring size (`kMaxFrameContexts=16`).
  - Lifecycle methods: `init`, `configure`, `start`, `stop`, `mapBuffers`, `unmapBuffers`, `queueRequest`, `computeParams`, `processStats`.
  - `updateSessionConfiguration()` derives AGC limits from sensor V4L2 controls and line duration.
  - `updateControls()` publishes IPA controls (`ExposureTime`, `FrameDurationLimits`) plus algorithm `ctrlMap`.
  - `calculateBdsGrid()` picks best-fit grid and computes padded stride.
  - `setControls()` emits sensor+lens controls from `activeState` (exposure, analogue gain code, focus absolute).
- Dependencies: Linux IPU3/V4L2 UAPI, libcamera base/control/framebuffer/request APIs, YAML parser/tuning file, camera sensor helper, algorithm factory (`createAlgorithms`), and `Module` interface.
- Integration role: Central bridge between pipeline handler events and algorithm modules; manages timing across request queue, parameter generation, stats processing, and metadata/control emissions.
- Risks:
  - Assumes required sensor controls exist (`find(...)->second`, `get(...)`) without defensive fallback.
  - `computeParams()` only clears `params->use`; correctness depends on algorithms fully initializing any block whose use-flag they set.
  - Documented TODO: AGC max exposure does not account for VBLANK dynamics.
  - Frame/state coupling relies on correct frame numbering and `FCQueue` behavior under pipeline depth.
- Study notes: Read alongside algorithm implementations to see who writes `activeState` fields consumed by `setControls()` and metadata production order in `processStats()`.

### `sources/multimedia/libcamera/src/ipa/ipu3/meson.build`
- Purpose: Build definition for the IPU3 IPA shared module.
- Important symbols/config:
  - Module name: `ipa_ipu3`.
  - Sources: `ipa_context.cpp`, `ipu3.cpp`, plus `ipu3_ipa_algorithms` from subdir.
  - Build target: `shared_module(...)` installed to IPA install dir with `libcamera_private` and `libipa_dep`.
  - Optional signing target when `ipa_sign_module` is enabled.
- Dependencies: `algorithms` and `data` subdirs, meson vars (`ipa_includes`, `ipa_install_dir`, signing tools/keys).
- Integration role: Assembles core orchestration + algorithms into loadable IPA plugin and optionally creates signature artifact.
- Risks: Missing/incorrect algorithm source aggregation or signing configuration can produce runtime load/signature mismatches.
- Study notes: Verify `ipu3_ipa_algorithms` composition in `algorithms/meson.build` when tracing what code enters this module.

### `sources/multimedia/libcamera/src/ipa/ipu3/module.h`
- Purpose: Defines IPU3-specific alias for generic IPA algorithm module framework.
- Important symbols/config: `using Module = ipa::Module<IPAContext, IPAFrameContext, IPAConfigInfo, ipu3_uapi_params, ipu3_uapi_stats_3a>;`
- Dependencies: IPU3 UAPI types, IPU3 IPA interface config type, generic `libipa/module.h`, and local context definitions.
- Integration role: Standardizes algorithm interface signatures (`configure/prepare/process/queueRequest`) used by `IPAIPU3` and algorithm implementations.
- Risks: Template parameter coupling is strict; changes to context or UAPI types propagate widely and can silently break algorithm contracts at compile time.
- Study notes: This alias is the key to understanding algorithm polymorphism in `ipu3.cpp` (`algorithms()` loop calls).

