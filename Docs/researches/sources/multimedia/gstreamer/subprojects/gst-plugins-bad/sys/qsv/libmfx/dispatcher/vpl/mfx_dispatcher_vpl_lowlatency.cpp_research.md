# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl_lowlatency.cpp

Source group: `group-024594-99c88b29e213`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl.cpp`

- **Purpose**: C API entrypoints for oneVPL dispatcher (`MFXLoad`, `MFXUnload`, config creation/filtering, implementation enumeration, session creation, release of impl descriptors).
- **Important symbols/config**: `LoaderCtxVPL`, `ConfigCtxVPL`, state flags (`m_bNeedFullQuery`, `m_bNeedUpdateValidImpls`, `m_bLowLatency`, `m_bNeedLowLatencyQuery`), log hooks (`DISP_LOG_FUNCTION`, `DISP_LOG_MESSAGE`).
- **Dependencies**: Relies on loader/config classes declared in `mfx_dispatcher_vpl.h`; uses logger object from loader.
- **Integration role**: Public bridge from app-facing dispatcher API to internal runtime discovery/filtering/session logic.
- **Risks**: Broad `catch (...)` hides root causes; many load/query failures are collapsed to `MFX_ERR_NOT_FOUND`; behavior strongly depends on internal flag transitions.
- **Study notes**: Read first to understand control flow sequence: filter set => mark `need update` => optional low-latency path => query/create.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl.h`

- **Purpose**: Core declarations/constants/types for VPL dispatcher, including loader/config classes and runtime metadata structures.
- **Important symbols/config**:  
  - Platform macros/types (`STRING_TYPE`, `CHAR_TYPE`, `MAKE_STRING`, `MSDK_LIB_NAME`).  
  - Search/env constants (`ONEVPL_PRIORITY_PATH_VAR`, `MAX_VPL_SEARCH_PATH`, `MAX_ENV_VAR_LEN`).  
  - Function index enums (`VPLFunctionIdx`, `MSDKCompatFunctionIdx`).  
  - Priority/filter enums (`LibPriority`, `CfgPropState`, `PropRanges`).  
  - Key structs/classes: `SpecialConfig`, `LibInfo`, `ImplInfo`, `ConfigCtxVPL`, `LoaderCtxVPL`, `LoaderCtxMSDK`.
- **Dependencies**: oneVPL headers (`mfxdispatcher.h`, `mfxvideo.h`), OS APIs (`windows.h` vs `dirent/dlfcn/unistd`), local logger header.
- **Integration role**: Shared contract used across all `.cpp` units in this dispatcher folder.
- **Risks**: High coupling via shared mutable class state; correctness depends on enum/table alignment (`NUM_TOTAL_FILTER_PROPS` static assertions).
- **Study notes**: Treat this as the dispatcher’s architecture map before diving into per-file implementations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl_config.cpp`

- **Purpose**: Implements config property parsing/storage/validation and compatibility checks against runtime capabilities.
- **Important symbols/config**:  
  - Property index system (`PropIdx`, `PropIdxTab`, `ValidateAndSetProp`).  
  - Property parsers (`SetFilterProperty*` for Dec/Enc/VPP).  
  - Capability flatteners (`GetFlatDescriptionsDec/Enc/VPP`).  
  - Matchers (`CheckPropsGeneral/Dec/Enc/VPP`, optional `CheckPropsExtDevID`).  
  - Low-latency predicate (`CheckLowLatencyConfig`).  
  - Device-ID parser (`ParseDeviceIDx86`) using GLib regex path.
- **Dependencies**: oneVPL descriptors (`mfxImplDescription`, `mfxImplementedFunctions`), optional `ONEVPL_EXPERIMENTAL`, `<gst/gst.h>` for regex helper.
- **Integration role**: Decides which implementations remain valid for enumeration/session creation and populates `SpecialConfig` side-channel fields.
- **Risks**: Manual string-path parsing is brittle; many compatibility checks are “all-or-nothing”; behavior changes under compile flags; pointer properties require careful lifetime handling (mostly mitigated via copying).
- **Study notes**: Focus on `ValidateConfig` + `CheckLowLatencyConfig`; these are the policy engines for filtering and fast-init eligibility.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl_loader.cpp`

- **Purpose**: Main runtime discovery/loading/querying/prioritization/session-creation engine.
- **Important symbols/config**:  
  - Export tables (`FunctionDesc2`, `MSDKCompatFunctions`).  
  - Search pipeline (`BuildListOfCandidateLibs`, env/system/current dir/legacy paths).  
  - Validation/load (`CheckValidLibraries`, `LoadAPIExports`, `ValidateAPIExports`).  
  - Capability lifecycle (`QueryLibraryCaps`, `QueryImpl`, `ReleaseImpl`, unload helpers).  
  - Filtering/sorting (`UpdateValidImplList`, `PrioritizeImplList`).  
  - Session bootstrap (`CreateSession`, handling `SpecialConfig` ext buffers/handles/threads).
- **Dependencies**: OS dynamic loading (`dlopen/dlsym` or Windows wrappers), `LoaderCtxMSDK` compatibility path, config validator, logger.
- **Integration role**: Central orchestration used by top-level C API wrappers.
- **Risks**: Complex state machine across multiple boolean flags; ownership/lifetime of descriptor handles must stay consistent; priority/path behavior can be surprising when `ONEVPL_PRIORITY_PATH` is set.
- **Study notes**: Trace this order: build candidates -> validate libs -> query impls -> filter/prioritize -> create session.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl_log.cpp`

- **Purpose**: Concrete logger implementation for dispatcher diagnostics.
- **Important symbols/config**: `DispatcherLogVPL::Init`, `LogMessage`, file-handle lifecycle in ctor/dtor.
- **Dependencies**: C stdio/varargs.
- **Integration role**: Backing for logging macros used broadly in dispatcher code.
- **Risks**: Not thread-synchronized; falls back to `stdout` if file open fails; repeated `Init` is rejected.
- **Study notes**: Logging is opt-in via environment variables handled in loader, not here.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl_log.h`

- **Purpose**: Logging API and convenience macros/RAII function-scope tracer.
- **Important symbols/config**: `DispatcherLogVPL`, `DispatcherLogVPLFunction`, `DISP_LOG_FUNCTION`, `DISP_LOG_MESSAGE`, `__FUNC_NAME__` portability macro.
- **Dependencies**: oneVPL base headers, stdio, stdarg, std::string.
- **Integration role**: Lightweight instrumentation layer across dispatcher entrypoints and internals.
- **Risks**: Macro-based logging can obscure control flow in debugging; log-level field is public and mutable.
- **Study notes**: RAII enter/return tracing is automatic where `DISP_LOG_FUNCTION` is inserted.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl_lowlatency.cpp`

- **Purpose**: Optimized “low-latency” runtime discovery path that avoids full capability enumeration.
- **Important symbols/config**: Fixed runtime names (`libmfx-gen` / `libmfxhw64` variants), required entrypoints (`MFXInitialize`/`MFXInitEx`), loaders (`LoadLibsFromDriverStore/SystemDir/MultipleDirs`), `LoadLibsLowLatency`, `QuerySessionLowLatency`.
- **Dependencies**: platform-specific dynamic loading, Windows driver-store helpers, shared loader/config state.
- **Integration role**: Alternate initialization path triggered when config set satisfies strict low-latency constraints.
- **Risks**: Hardcoded library filenames and directory assumptions; mutates config by forcing `ImplName="mfxhw64"` for MSDK path; partial capability knowledge until later query.
- **Study notes**: Pair this with `CheckLowLatencyConfig` in config file to understand activation criteria and limitations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl_msdk.cpp`

- **Purpose**: Compatibility adapter exposing legacy Media SDK (1.x) runtimes as 2.x-style implementation metadata.
- **Important symbols/config**:  
  - `msdkImplTab` adapter mapping (`HARDWARE`..`HARDWARE4`).  
  - Synthetic caps/function lists (`msdkImplFuncsNames`, `msdkImplFuncs`, `PoolPolicies`).  
  - Session helpers (`OpenSession`, `CloseSession`, `QueryAPIVersion`, `QueryMSDKCaps`).  
  - Platform-specific probing (`GetDefaultAccelType`, `CheckD3D9Support`, Linux DRM sysfs reader).  
  - Optional `ONEVPL_EXPERIMENTAL` extended device ID fill.
- **Dependencies**: oneVPL runtime API calls, Windows helper APIs, Linux pthread/sysfs access.
- **Integration role**: Enables dispatcher to include old `libmfxhw*` runtimes in unified enumeration/session flow.
- **Risks**: Capability data is partly synthesized (not native 2.x descriptors); platform heuristics (D3D9, DRM node indexing) may fail on atypical systems.
- **Study notes**: Key file for understanding how legacy runtimes are normalized and where fidelity differs from native VPL descriptors.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/vpl/mfx_dispatcher_vpl_win.h`

- **Purpose**: Windows-only include shim for legacy dispatcher helper headers.
- **Important symbols/config**: Conditional includes of `windows/mfx_dispatcher*`, DXVA2 device, library iterator, DLL loader wrappers.
- **Dependencies**: Windows build target.
- **Integration role**: Keeps Windows-specific helper declarations isolated from cross-platform units.
- **Risks**: Minimal in this file itself; risk is indirect via platform-specific helper behavior.
- **Study notes**: Small but central to resolving `MFX::` helper symbols on Windows builds.

