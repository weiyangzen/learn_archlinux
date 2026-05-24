# Research: sources/multimedia/libcamera/src/ipa/rkisp1/ipa_context.cpp

Source group: `group-025400-1c59811fee86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/libcamera/src/ipa/rkisp1/ipa_context.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rkisp1/ipa_context.cpp)
- **Purpose:** Documentation-only translation unit for RKISP1 IPA context/state model; it centralizes Doxygen semantics for session, active, and per-frame data contracts.
- **Important symbols/configuration:** Documents `IPAHwSettings`, `IPASessionConfiguration`, `IPAActiveState`, `IPAFrameContext`, `IPAContext` ownership and lifecycle rules (session-constant vs mutable active state vs frame ring-buffer state).
- **Dependencies:** Only includes `ipa_context.h`; no runtime logic.
- **Integration role:** Serves as canonical design notes for algorithms using `queueRequest()`, `prepare()`, `process()` data flow.
- **Risks:** Comment drift is visible versus header evolution (e.g., newer fields like WDR/lux and some doc naming mismatches), so this file may mislead if treated as strictly authoritative.
- **Study notes:** Use this as intent/spec, then verify actual struct members in `ipa_context.h` and call-sites in `rkisp1.cpp`.

## [sources/multimedia/libcamera/src/ipa/rkisp1/ipa_context.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rkisp1/ipa_context.h)
- **Purpose:** Defines all shared RKISP1 IPA state objects and fixed-point/control data types used across algorithms.
- **Important symbols/configuration:**  
  - `IPAHwSettings`: ISP capability counts, `supportedBlocks`, `compand`.  
  - `IPASessionConfiguration`: session-constant sensor limits/timing, AGC/AWB windows, raw mode, params buffer format.  
  - `IPAActiveState`: cross-frame consolidated controls + auto outputs (AGC/AWB/CCM/CPROC/DPF/filter/GOC/lux/WDR/LSC).  
  - `IPAFrameContext`: per-frame resolved parameters and update flags, extends `FrameContext`.  
  - `IPAContext`: top-level container with `FCQueue<IPAFrameContext>`, control map, debug metadata, sensor helper.
- **Dependencies:** Linux RKISP1 ABI structs, libcamera controls/types, internal matrix/vector/debug metadata, libipa queue/fixed-point/sensor-helper.
- **Integration role:** Core contract between module orchestration (`rkisp1.cpp`) and per-feature algorithms; all prepare/process stages read/write through this context.
- **Risks:** Ownership conventions are comment-level, not type-enforced; mutable shared state can regress under algorithm changes. Sensor/gain units mix integer line/gain-code and floating gain multipliers, requiring careful conversion discipline.
- **Study notes:** Track fields by lifecycle: `configuration` set in `configure()`, `activeState` mutated by algorithms, `frameContexts` allocated per frame id.

## [sources/multimedia/libcamera/src/ipa/rkisp1/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rkisp1/meson.build)
- **Purpose:** Build definition for the `ipa_rkisp1` shared IPA module.
- **Important symbols/configuration:** `ipa_name`, `rkisp1_ipa_sources` (`ipa_context.cpp`, `params.cpp`, `rkisp1.cpp` + algorithm sources), optional signing target when `ipa_sign_module` is enabled.
- **Dependencies:** `libcamera_private`, `libipa_dep`, and `ipa_includes`; also subdirs `algorithms` and `data`.
- **Integration role:** Produces installable IPA plugin and optional `.so.sign` artifact used by secure IPA loading flows.
- **Risks:** Build-time feature flags (`ipa_sign_module`) affect runtime deployability; missing signing setup can break environments expecting signed modules.
- **Study notes:** Follow `rkisp1_ipa_algorithms` origin in `algorithms/meson.build` to map enabled algorithm set.

## [sources/multimedia/libcamera/src/ipa/rkisp1/module.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rkisp1/module.h)
- **Purpose:** Defines RKISP1’s `Module` type alias for libipa’s generic module template.
- **Important symbols/configuration:** `using Module = ipa::Module<IPAContext, IPAFrameContext, IPACameraSensorInfo, RkISP1Params, rkisp1_stat_buffer>;`
- **Dependencies:** IPA interface types, `ipa_context.h`, `params.h`, Linux RKISP1 stats type, libipa module template.
- **Integration role:** Binds context/frame/sensor-info/params/stats types into a reusable base for `IPARkISP1`.
- **Risks:** Template coupling means any struct signature/ABI change propagates widely; compile errors are likely first signal.
- **Study notes:** Good anchor to understand generic IPA pipeline type parameters before reading algorithm implementations.

## [sources/multimedia/libcamera/src/ipa/rkisp1/params.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rkisp1/params.cpp)
- **Purpose:** Implements RKISP1 parameter block access and enable/disable behavior for both legacy fixed and extended V4L2 params formats.
- **Important symbols/configuration:**  
  - `BlockTypeInfo` map (`kBlockTypeInfo`) maps logical `BlockType` to ext type id, block size, legacy offset, module enable bit.  
  - `setBlockEnabled()` toggles `rkisp1_params_cfg::module_ens` bits.  
  - `block()` validates type, handles legacy fixed layout (`module_cfg_update`/`module_en_update`), otherwise delegates to `V4L2ParamsBase::block(...)`.
- **Dependencies:** Linux RKISP1/V4L2 headers, `RkISP1Params` from `params.h`, logging, `utils::to_underlying`.
- **Integration role:** Critical translation layer between algorithms’ typed block usage and actual metadata buffer layout/version.
- **Risks:** Heavy `reinterpret_cast`/offset arithmetic assumes ABI/layout correctness; wrong format or size assumptions can corrupt params. Legacy path uses `offset == 0` sentinel for “unsupported in fixed format”, so map correctness is safety-critical.
- **Study notes:** Validate format path first (`V4L2_META_FMT_RK_ISP1_PARAMS` vs ext) when debugging missing ISP updates.

## [sources/multimedia/libcamera/src/ipa/rkisp1/params.h](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rkisp1/params.h)
- **Purpose:** Declares typed RKISP1 params API on top of generic `V4L2Params`.
- **Important symbols/configuration:**  
  - `enum class BlockType` lists all supported ISP/meas/compand/WDR blocks.  
  - `details::block_type<>` specializations map each `BlockType` to C struct type + ext block id.  
  - `RkISP1Params` owns format-aware behavior and `kVersion = RKISP1_EXT_PARAM_BUFFER_V1`.  
  - `RkISP1ParamsBlock<T>` overrides dereference and `setEnabled()` to normalize legacy vs extended header layouts.
- **Dependencies:** Linux RKISP1/V4L2 ABI, libipa `v4l2_params.h`.
- **Integration role:** Gives algorithms compile-time typed access (`params.block<BlockType::...>()`) while hiding wire-format details.
- **Risks:** Type safety is compile-time only; runtime span validity depends on caller-provided buffer. Header-skipping logic in `RkISP1ParamsBlock` is format-sensitive and easy to misuse if format metadata is wrong.
- **Study notes:** Start from `block<Id>()` call sites in algorithms to trace which ISP blocks are actively programmed.

## [sources/multimedia/libcamera/src/ipa/rkisp1/rkisp1.cpp](/home/sansha/Github/learn_archlinux/sources/multimedia/libcamera/src/ipa/rkisp1/rkisp1.cpp)
- **Purpose:** Main RKISP1 IPA module implementation: lifecycle, tuning load, control exposure, request/params/stats processing, and sensor control emission.
- **Important symbols/configuration:**  
  - `IPARkISP1` implements `IPARkISP1Interface` + `Module`.  
  - HW presets: `ipaHwSettingsV10`, `ipaHwSettingsIMX8MP` (`compand=true`), `ipaHwSettingsV12`.  
  - `kMaxFrameContexts=16`, `rkisp1Controls` base control map.  
  - Core methods: `init()`, `configure()`, `queueRequest()`, `computeParams()`, `processStats()`, `updateControls()`, `setControls()`.
- **Dependencies:** libcamera IPA APIs, YAML parser/tuning file, mapped buffers, algorithm plugin list (`createAlgorithms()`), sensor helper, RKISP1 stats/params ABI.
- **Integration role:** Runtime orchestrator linking app controls, per-frame contexts, algorithm outputs, ISP params buffers, and downstream sensor controls/metadata signals.
- **Risks:**  
  - Assumes mandatory sensor controls exist (`find(...)->second` with no end-check).  
  - Uses `mappedBuffers_.at()` and may throw on bad buffer ids.  
  - Known timing TODO: control application frame may be misaligned with real sensor delays.  
  - Raw mode bypasses stats; algorithm behavior depends on correct `supportsRaw_` gating.
- **Study notes:** For behavior tracing, follow frame path in order: `queueRequest()` -> `computeParams()` -> `processStats()` -> `setControls()`.

