# Research: sources/multimedia/libcamera/include/libcamera/ipa/ipa_module_info.h

Source group: `group-025365-723a6d37b57e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/core.mojom`
- Purpose: Canonical shared IPA IPC schema for libcamera. Defines common structs and attribute rules used by all pipeline-specific `.mojom` interfaces.
- Important symbols/configuration: `[skipHeader]`, `[skipSerdes]`, `[hasFd]`, `[scopedEnum]`, `[flags]` govern C++ generation and serialization behavior; core shared types include `IPACameraSensorInfo`, `IPABuffer`, `IPASettings`, `IPAStream`, plus skip-defined libcamera-native types (`ControlInfoMap`, `ControlList`, `SharedFD`, geometry structs).
- Dependencies: Relies on libcamera C++ type definitions and manual serializers for skip types; explicitly references nested `FrameBuffer.Plane` as array member with `[hasFd]`.
- Integration role: Acts as the type contract imported by pipeline modules (`ipu3`, `rkisp1`, `raspberrypi`, etc.), ensuring all IPA IPC endpoints speak compatible base types.
- Risks: Drift between `.mojom` skip declarations and actual C++/serializer implementations; FD-carrying fields must be correctly annotated; nested type limitations can cause subtle schema misuse.
- Study notes: Treat comments here as normative rules for IPA IPC schema authoring. Pay special attention to when serializers are generated vs manually provided.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/ipa_controls.h`
- Purpose: Defines binary layout for IPA control transport/mapping metadata.
- Important symbols/configuration: `IPA_CONTROLS_FORMAT_VERSION` (2), `ipa_controls_id_map_type`, and packed-style C structs for header and entries (`ipa_controls_header`, `ipa_control_value_entry`, `ipa_control_list_entry`, `ipa_control_info_entry`).
- Dependencies: Uses fixed-width integer ABI (`stdint.h`), C linkage compatibility (`extern "C"`), consumed by both C and C++ code.
- Integration role: Stable interchange format for control IDs/values between pipeline side and IPA side.
- Risks: ABI fragility if struct layout/size changes without version bump; `reserved` fields imply forward-compat expectations that must be preserved.
- Study notes: Verify any producer/consumer code checks `version` and `id_map_type` before parsing payloads.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/ipa_interface.h`
- Purpose: Minimal base interface contract for IPA modules and creation entrypoint.
- Important symbols/configuration: `class IPAInterface` with virtual destructor; C-exported factory `ipaCreate()`.
- Dependencies: Depends on generated/include discipline noted in comments (skipHeader types must be included here via generated headers in practice).
- Integration role: Common runtime hook used to instantiate IPA implementations from shared modules.
- Risks: Very thin API surface here means correctness shifts to generated per-pipeline interfaces and loader conventions.
- Study notes: This is the root polymorphic type; concrete behavior lives in generated `{pipeline}_ipa_interface.h` artifacts.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/ipa_module_info.h`
- Purpose: Declares module metadata ABI exported by IPA shared objects.
- Important symbols/configuration: `IPA_MODULE_API_VERSION` (1), packed `IPAModuleInfo` (`moduleAPIVersion`, `pipelineVersion`, `pipelineName`, `name`), exported `ipaModuleInfo`.
- Dependencies: `stdint.h`, C linkage export for runtime discovery.
- Integration role: Loader compatibility gate and identification metadata for matching IPA modules to pipeline handlers.
- Risks: `__attribute__((packed))` and fixed-size char arrays require careful initialization and bounds discipline; version mismatch can block loading.
- Study notes: Validate `moduleAPIVersion` and `pipelineVersion` handling in loader path when researching module load failures.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/ipu3.mojom`
- Purpose: IPC contract for Intel IPU3 IPA.
- Important symbols/configuration: `IPAConfigInfo`; main interface methods (`init/start/stop/configure/mapBuffers/unmapBuffers`); async frame flow (`queueRequest`, `computeParams`, `processStats`); event callbacks (`setSensorControls`, `paramsComputed`, `metadataReady`).
- Dependencies: Imports `core.mojom`; heavy use of `ControlInfoMap`, `ControlList`, `IPABuffer`, `IPACameraSensorInfo`.
- Integration role: Defines request/response and event sequencing between IPU3 pipeline handler and IPA algorithm process.
- Risks: Async ordering and frame ID consistency are critical; mismatched buffer IDs/control lifetimes can corrupt per-frame behavior.
- Study notes: Track frame number through request→compute/process→event paths to understand latency and control application timing.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/mali-c55.mojom`
- Purpose: IPC contract for Mali-C55 IPA.
- Important symbols/configuration: `IPAConfigInfo`; configure includes `bayerOrder`; map/unmap differ (`mapBuffers(..., bool readOnly)` and unmap by buffer structs); async methods (`queueRequest`, `fillParams`, `processStats`); events include `paramsComputed(request, bytesused)` and `statsProcessed`.
- Dependencies: Imports `core.mojom`, uses shared control/buffer/sensor structs.
- Integration role: Encodes Mali-C55-specific runtime handshake and parameter/stats handling semantics.
- Risks: Read-only mapping semantics and unmap signature differ from other pipelines, increasing cross-pipeline assumption bugs.
- Study notes: Compare this schema against rkisp1/ipu3 to avoid over-generalizing buffer lifecycle handling.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/meson.build`
- Purpose: Build orchestration for installing IPA headers and generating IPC headers/serializers/proxies from `.mojom`.
- Important symbols/configuration: `pipeline_ipa_mojom_mapping`; custom targets for `core_ipa_interface.h`, `core_ipa_serializer.h`, per-pipeline `{name}_ipa_interface.h`, `{name}_ipa_serializer.h`, `{name}_ipa_proxy.h`; duplicate interface dedupe via `mojoms_built`; pipeline filter via `if pipeline not in pipelines`.
- Dependencies: `mojom_parser`, `mojom_generator`, template bytecode path/env, Meson project roots/options.
- Integration role: Central codegen bridge from schema files to compile-time C++ IPC artifacts and installed public headers.
- Risks: Mapping mistakes or pipeline list mismatches silently skip generation; duplicate mapping logic requires consistent naming; generator/template changes can affect ABI.
- Study notes: When interface headers are “missing,” inspect this file first for pipeline enablement and mapping dedupe behavior.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/raspberrypi.mojom`
- Purpose: Rich IPC contract for Raspberry Pi IPA variants (VC4 and PISP paths).
- Important symbols/configuration: `MaxLsGridSize`; multiple structs (`InitParams`, `ConfigParams`, `PrepareParams`, `ProcessParams`, result structs); platform-specific fields (`SharedFD fe/be`, `lsTableHandle`); extensive async event surface (`prepareIspComplete`, `processStatsComplete`, `metadataReady`, `setIspControls`, `setDelayedControls`, `setLensControls`, `setCameraTimeout`).
- Dependencies: Imports `core.mojom`; uses shared control/buffer/sensor primitives plus RPi-specific control flow.
- Integration role: Defines full algorithm coordination lifecycle around ISP prepare/stats phases and delayed control application.
- Risks: Highest protocol complexity among listed schemas; context indexing (`ipaContext`, `delayContext`) and multi-buffer synchronization can regress easily.
- Study notes: Use this as reference for advanced IPA event-driven designs; Doxygen comments are especially informative here.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/rkisp1.mojom`
- Purpose: IPC contract for Rockchip rkisp1 IPA.
- Important symbols/configuration: `IPAConfigInfo` includes `paramFormat`; init carries `hwRevision` and `supportedBlocks`; configure takes stream map; async flow mirrors common pattern (`queueRequest`, `computeParams`, `processStats`) with events (`paramsComputed`, `setSensorControls`, `metadataReady`).
- Dependencies: Imports `core.mojom`; uses `map<uint32, IPAStream>` for per-stream config.
- Integration role: Encodes rkisp1 hardware capability negotiation and per-frame algorithm/control interactions.
- Risks: Hardware capability fields and param format must align with kernel/userspace expectations; map key consistency matters.
- Study notes: Good intermediate complexity example between IPU3 and RPi contracts.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/soft.mojom`
- Purpose: IPC contract for software pipeline IPA.
- Important symbols/configuration: init takes shared FDs for stats/params (`fdStats`, `fdParams`) and returns `ccmEnabled`; configure is minimal; async methods include `computeParams(frame)` without buffer ID.
- Dependencies: Imports `core.mojom`; relies on `SharedFD`, controls, and sensor info types.
- Integration role: Lightweight IPA protocol for non-hardware ISP path, still following common init/start/stop/request model.
- Risks: FD lifecycle correctness remains critical despite simpler schema; differences from hardware pipelines (no params buffer ID in compute) can break generic code assumptions.
- Study notes: Useful baseline for understanding minimum viable IPA IPC flow.

## FILE: `sources/multimedia/libcamera/include/libcamera/ipa/vimc.mojom`
- Purpose: Test-oriented IPC contract for VIMC pipeline, with explicit enum/flags coverage.
- Important symbols/configuration: `IPAOperationCode`, `[scopedEnum] TestFlag`, `[flags]` usage on parameters/returns/events; includes “mock-like” `computeParams` despite driver not using params buffers.
- Dependencies: Imports `core.mojom`; exercises generator features (scoped enum + flags transformations).
- Integration role: Functional IPA interface plus validation surface for IPC/codegen behavior in unit/integration testing contexts.
- Risks: Test-only semantics may diverge from production assumptions; incorrect flags handling can expose generator/runtime type mapping bugs.
- Study notes: Primary file to study for enum/flags codegen behavior and compatibility checks in generated C++ APIs.

