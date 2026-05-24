# Research: sources/multimedia/libcamera/src/ipa/simple/soft_simple.cpp

Source group: `group-025426-aa1b40d4349e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/simple/ipa_context.cpp`
- **Purpose**: Doxygen-only documentation unit for shared IPA context types; no runtime logic.
- **Important symbols/config**: Documents `IPASessionConfiguration`, `IPAActiveState`, and `IPAContext` semantics (session-constant config, per-frame active state, shared global context).
- **Dependencies**: Only includes local [`ipa_context.h`](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/simple/ipa_context.h); no external runtime deps in this file.
- **Integration role**: Serves as canonical narrative for how algorithms exchange state through context objects.
- **Risks**: Documentation appears partially out of sync with current header fields (docs mention `gamma/black/gains` layouts that differ from current structs). This can mislead maintainers.
- **Study notes**: Treat this file as intent documentation, but verify all field names/types against the header and algorithm call sites.

## `sources/multimedia/libcamera/src/ipa/simple/ipa_context.h`
- **Purpose**: Defines the core data model shared across the “simple” software IPA pipeline.
- **Important symbols/config**:
  - `IPASessionConfiguration`: mostly immutable session limits and sensor-derived AGC/black-level bounds.
  - `IPAActiveState`: latest algorithm outputs (`agc`, `blc`, `awb`, `combinedMatrix`, user knobs).
  - `IPAFrameContext`: per-frame state (`ccm`, sensor exposure/gain, gains, tone knobs), derived from `FrameContext`.
  - `IPAContext`: top-level container with `sensorInfo`, session config, active state, `FCQueue<IPAFrameContext>`, control map, `ccmEnabled`.
- **Dependencies**: `libcamera` controls/types, internal matrix/vector, `libipa/fc_queue.h`, and `core_ipa_interface.h`.
- **Integration role**: Shared contract between `IPASoftSimple` and all algorithms (`queueRequest/prepare/process/configure`) via `Module` template types.
- **Risks**:
  - Mixed units/scales (sensor gain code vs real gain, black-level bit-depth conversion) require careful handling.
  - Optional fields (`black.level`, knobs) need defensive algorithm behavior.
  - Frame queue sizing/clearing behavior affects temporal algorithm stability.
- **Study notes**: Map each field to where it is written/read in `soft_simple.cpp` and algorithm implementations to understand state flow.

## `sources/multimedia/libcamera/src/ipa/simple/meson.build`
- **Purpose**: Build/packaging definition for the `ipa_soft_simple` shared IPA module.
- **Important symbols/config**:
  - `ipa_name = 'ipa_soft_simple'`
  - Sources: `ipa_context.cpp`, `soft_simple.cpp`, plus `soft_simple_ipa_algorithms`.
  - `shared_module(...)` with `libcamera_private` and `libipa_dep`.
  - Optional signing target when `ipa_sign_module` is enabled.
- **Dependencies**: Pulls subdirs `algorithms` and `data`; depends on IPA include dirs and libcamera/libipa internals.
- **Integration role**: Produces installable IPA plugin and optional `.so.sign` artifact; registers name in `ipa_names`.
- **Risks**:
  - Module signing path introduces deployment variance across build configs.
  - Algorithm source aggregation depends on subdir-generated variable correctness.
- **Study notes**: For runtime load/debug issues, confirm module name/signature and install directory alignment with IPA loader expectations.

## `sources/multimedia/libcamera/src/ipa/simple/module.h`
- **Purpose**: Defines the `Module` alias binding this IPA’s context and I/O types to libipa’s generic module framework.
- **Important symbols/config**:
  - `using Module = ipa::Module<IPAContext, IPAFrameContext, IPAConfigInfo, DebayerParams, SwIspStats>;`
- **Dependencies**: Soft IPA interface, debayer/stat structs, `libipa/module.h`, and local context header.
- **Integration role**: Central type contract enabling `IPASoftSimple` to expose standardized algorithm lifecycle hooks with concrete context/param/stat types.
- **Risks**: Template parameter mismatch with actual algorithm expectations would break compile/runtime behavior; this alias is a critical coupling point.
- **Study notes**: Use this as the first place to understand what data enters/leaves algorithm `prepare/process` paths.

## `sources/multimedia/libcamera/src/ipa/simple/soft_simple.cpp`
- **Purpose**: Main implementation of the “simple” software ISP IPA module (`IPASoftSimple`), including init/configure/request/compute/process flow and exported module entrypoints.
- **Important symbols/config**:
  - `kMaxFrameContexts = 16` ring depth.
  - `IPASoftSimple` implements `IPASoftInterface` + `Module`.
  - `init()`: sensor helper creation, YAML tuning parse, algorithm creation, shared memory mmap for `DebayerParams`/`SwIspStats`, required control checks.
  - `configure()`: resets context, derives AGC bounds and line duration, optional black-level conversion, runs per-algorithm configure.
  - `queueRequest()/computeParams()/processStats()`: frame context allocation, algorithm phases, metadata emission, sensor control feedback emission.
  - C exports: `ipaModuleInfo` and `ipaCreate()`.
- **Dependencies**: V4L2 controls, libcamera IPA/control/log/file/YAML infra, sensor helper factory, algorithm registry (`createAlgorithms`, `algorithms()`), shared-memory IPC.
- **Integration role**:
  - Bridges camera pipeline controls/stats with algorithm stack.
  - Maintains frame-indexed state via `FCQueue`.
  - Emits ISP params (`setIspParams`), metadata (`metadataReady`), and next sensor controls (`setSensorControls`).
- **Risks**:
  - `processStats()` reads controls before checking `contains()`, so missing controls could be unsafe depending on `ControlList::get` behavior.
  - mmap lifecycle is manual; failures are handled, but correctness relies on stable buffer ABI/size.
  - Fallback behavior without `CameraSensorHelper` changes gain semantics.
  - Tuning file minimally validated (`version` logged, algorithms required) and marked TODO for richer config use.
- **Study notes**:
  - Trace dataflow by phase: `queueRequest` (request controls) -> `prepare` (params) -> `process` (stats -> metadata + next controls).
  - Pay attention to unit conversions: gain code ↔ real gain, black level 16-bit helper value -> 8-bit ISP domain.
  - Investigate algorithm implementations for how `context_.activeState` and `frameContext` interact over frames.

