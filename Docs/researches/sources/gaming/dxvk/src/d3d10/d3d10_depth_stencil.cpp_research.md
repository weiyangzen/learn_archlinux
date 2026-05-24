# Research: sources/gaming/dxvk/src/d3d10/d3d10_depth_stencil.cpp

Source group: `group-017795-f1f695cad331`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_blend.cpp`
- **Purpose:** Implements `D3D10BlendState` as a thin D3D10 facade over `D3D11BlendState`.
- **Important symbols/config + deps:** `GetDesc` manually maps `D3D11_BLEND_DESC` to `D3D10_BLEND_DESC`; `GetDesc1` uses `static_assert(sizeof(D3D10_BLEND_DESC1) == sizeof(D3D11_BLEND_DESC))` and reinterpret-cast. Depends on `d3d10_util.h`, `d3d11_blend.h`, `d3d11_device.h`.
- **Integration/risk/study notes:** Integration is straightforward wrapper delegation (`QueryInterface/AddRef/Release/private data`). Risk is ABI-layout dependence in `GetDesc1` and no explicit null-output checks on desc pointers. Study how `IndependentBlendEnable` collapses into D3D10 semantics for per-RT fields.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_blend.h`
- **Purpose:** Declares `D3D10BlendState : ID3D10BlendState1` wrapper class.
- **Important symbols/config + deps:** Stores raw `D3D11BlendState* m_d3d11`; exposes `GetD3D11Iface()` bridge. Depends on `d3d10_util.h`.
- **Integration/risk/study notes:** This header is part of the object-bridge pattern used across all D3D10 wrappers; lifetime and type safety rely on parent D3D11 object ownership discipline.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_buffer.cpp`
- **Purpose:** Implements `ID3D10Buffer` on top of `D3D11Buffer`.
- **Important symbols/config + deps:** `Map/Unmap` fetch immediate context via `GetD3D11Context`; `GetDesc` maps `D3D11_BUFFER_DESC` and converts misc flags with `ConvertD3D11ResourceFlags`.
- **Integration/risk/study notes:** Integrates resource CPU access behavior into D3D10 API surface. Risk: `Map` returns `S_FALSE` when `ppData==nullptr` (non-error but unusual caller pattern), and no explicit null checks before writing outputs in some methods.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_buffer.h`
- **Purpose:** Declares `D3D10Buffer : ID3D10Buffer`.
- **Important symbols/config + deps:** Raw pointer `m_d3d11`, wrapper methods, and `GetD3D11Iface()` accessor. Depends on `d3d10_util.h`.
- **Integration/risk/study notes:** Standard wrapper contract; correctness depends on all callers passing DXVK-owned objects for `static_cast` use elsewhere.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_core.cpp`
- **Purpose:** Exposes `D3D10CORE` entry points (`CreateDevice`, version query, layer registration stub).
- **Important symbols/config + deps:** `D3D10CoreCreateDevice` checks adapter support, calls `D3D11CoreCreateDevice`, configures `ID3D10Multithread`, sets `IDXGIDXVKDevice::SetAPIVersion(10)`, returns `ID3D10Device` via `QueryInterface`.
- **Integration/risk/study notes:** This is the runtime bootstrap from DXGI adapter to D3D10 facade. Risk: no HRESULT checks on intermediate `QueryInterface` calls for multithread and DXVK-private interface before dereference.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_depth_stencil.cpp`
- **Purpose:** Implements `D3D10DepthStencilState` wrapper.
- **Important symbols/config + deps:** `GetDesc` uses layout-equality `static_assert` and reinterpret-cast to `D3D11_DEPTH_STENCIL_DESC`.
- **Integration/risk/study notes:** Minimal overhead bridge; main risk is strict ABI coupling between D3D10/11 desc structs.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_depth_stencil.h`
- **Purpose:** Declares `D3D10DepthStencilState : ID3D10DepthStencilState`.
- **Important symbols/config + deps:** Raw `D3D11DepthStencilState*`, `GetD3D11Iface()` bridge, standard COM passthrough methods.
- **Integration/risk/study notes:** Fits shared wrapper pattern; lifetime is delegated to underlying D3D11 object refcounting.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_device.cpp`
- **Purpose:** Core D3D10 device implementation (`ID3D10Device1`) mapping resource creation, pipeline state, draws, and context ops to D3D11.
- **Important symbols/config + deps:** Uses `m_device` (`D3D11Device`) + `m_context` (`D3D11ImmediateContext`), conversion helpers (`ConvertD3D10ResourceFlags`, `GetD3D11Resource`), and many wrapper classes via `GetD3D10Iface()/GetD3D11Iface()`.
- **Integration role:** Central adapter layer; nearly every D3D10 object/state creation and command path flows through here.
- **Risks:** Several potential robustness issues: `CreateBlendState` leaves `d3d11Desc` uninitialized when `pBlendStateDesc == nullptr`; `CreatePredicate` dereferences `pPredicateDesc` without null check; many `static_cast` assumptions require objects to be DXVK-native; mixed null-check rigor on out-params.
- **Study notes:** Prioritize this file for behavior parity and bug triage; it defines most semantic translation policy between D3D10 and D3D11.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_device.h`
- **Purpose:** Declares full `D3D10Device` interface surface.
- **Important symbols/config + deps:** Inherits `ID3D10Device1`, owns `D3D11Device* m_device` and `D3D11ImmediateContext* m_context`.
- **Integration/risk/study notes:** Header exposes breadth of implemented API and helps quickly spot unsupported paths (`CreateCounter`/counter checks in cpp).

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_include.h`
- **Purpose:** Common include aggregator for D3D10 module.
- **Important symbols/config + deps:** Pulls `dxgi_include.h`, sync primitives (`sync_spinlock.h`, `sync_recursive.h`), and platform SDK headers `d3d10_1.h`, `d3d11_1.h`.
- **Integration/risk/study notes:** Foundation header that standardizes type availability for wrappers and thread-protection classes.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_input_layout.cpp`
- **Purpose:** Implements `D3D10InputLayout` as pure method delegation.
- **Important symbols/config + deps:** Forwards COM and private-data methods to `m_d3d11`; `GetDevice` uses `GetD3D10Device`.
- **Integration/risk/study notes:** No descriptor conversion logic here; behavior entirely inherited from D3D11 object.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_input_layout.h`
- **Purpose:** Declares `D3D10InputLayout : ID3D10InputLayout`.
- **Important symbols/config + deps:** Stores `D3D11InputLayout*`; provides `GetD3D11Iface()` for device/context bridging.
- **Integration/risk/study notes:** Lightweight bridge class used extensively by `D3D10Device` IA set/get methods.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_multithread.cpp`
- **Purpose:** Implements `ID3D10Multithread` lock controller over a recursive spinlock.
- **Important symbols/config + deps:** State flags `m_protected`, `m_enabled`, `m_forced`; `Enter/Leave` lock only when protected; `SetMultithreadProtected` can be overridden by forced mode.
- **Integration/risk/study notes:** Integration point for device thread-safety semantics set during device creation. Risk: callers may read `GetMultithreadProtected` true/false independent of forced protection behavior nuances.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_multithread.h`
- **Purpose:** Declares `D3D10DeviceLock` RAII helper and `D3D10Multithread`.
- **Important symbols/config + deps:** `D3D10DeviceLock` is move-enabled minimal lock guard; `D3D10Multithread::AcquireLock()` returns locked/no-op guard based on `m_protected`.
- **Integration/risk/study notes:** Important for low-overhead critical sections in D3D10/D3D11 shared contexts; correctness hinges on consistent use by call sites.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_query.cpp`
- **Purpose:** Implements query/predicate wrapper over `D3D11Query`.
- **Important symbols/config + deps:** `Begin/End/GetData` fetch immediate context via `GetD3D11Context`; `GetDesc` maps `D3D11_QUERY_DESC` to `D3D10_QUERY_DESC`.
- **Integration/risk/study notes:** Couples D3D10 query API to D3D11 context execution path; performance/ordering behavior follows D3D11 backend semantics.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_query.h`
- **Purpose:** Declares `D3D10Query` inheriting `ID3D10Predicate` (covers query + predicate usage).
- **Important symbols/config + deps:** Holds `D3D11Query* m_d3d11` and exposes `GetD3D11Iface()`.
- **Integration/risk/study notes:** Type choice reflects D3D10 COM hierarchy; conversions in device predication methods depend on this wrapper.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_rasterizer.cpp`
- **Purpose:** Implements rasterizer-state wrapper.
- **Important symbols/config + deps:** All COM/private-data methods delegate; `GetDesc` reinterpret-casts between D3D10/11 rasterizer desc after size `static_assert`.
- **Integration/risk/study notes:** Simple bridge; risk concentrated in ABI-layout assumptions.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_rasterizer.h`
- **Purpose:** Declares `D3D10RasterizerState`.
- **Important symbols/config + deps:** Standard wrapper members/methods with `GetD3D11Iface`.
- **Integration/risk/study notes:** Used by RS set/get paths in `D3D10Device`.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_sampler.cpp`
- **Purpose:** Implements sampler-state wrapper with explicit desc conversion.
- **Important symbols/config + deps:** `GetDesc` maps filter/address/comparison enums and border color array from `D3D11_SAMPLER_DESC` to `D3D10_SAMPLER_DESC`.
- **Integration/risk/study notes:** Conversion logic is explicit (not reinterpret-cast), so safer against layout drift but still requires enum compatibility.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_sampler.h`
- **Purpose:** Declares `D3D10SamplerState`.
- **Important symbols/config + deps:** Raw `D3D11SamplerState*`, standard forwarding API.
- **Integration/risk/study notes:** Necessary bridge for VS/GS/PS sampler bind/get calls in device implementation.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_shader.h`
- **Purpose:** Templated generic wrapper for D3D10 shader interfaces over D3D11 shader objects.
- **Important symbols/config + deps:** `template<class D3D10Interface, class D3D11Interface> class D3D10Shader`; aliases for VS/GS/PS wrappers.
- **Integration/risk/study notes:** Reduces duplicate boilerplate; risk is template indirection making debug traces less direct, plus reliance on concrete `D3D11Shader` template type contract.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_texture.cpp`
- **Purpose:** Implements 1D/2D/3D texture wrappers including map/unmap and descriptor translation.
- **Important symbols/config + deps:** Each class delegates COM/private data, provides `GetType`, eviction priority pass-through, `Map/Unmap` via immediate context, and `GetDesc` with D3D11->D3D10 field conversion and misc-flag mapping.
- **Integration/risk/study notes:** Core resource interop layer for texture access. Risks include sparse argument validation (e.g., output pointer expectations) and behavior dependence on D3D11 mapping rules.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_texture.h`
- **Purpose:** Declares `D3D10Texture1D/2D/3D` wrapper classes.
- **Important symbols/config + deps:** Each stores corresponding `D3D11Texture*` pointer and exposes `GetD3D11Iface`.
- **Integration/risk/study notes:** Defines the per-dimension D3D10 COM surface consumed by creation and pipeline binding methods.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_util.cpp`
- **Purpose:** Utility conversions and cross-API object retrieval helpers.
- **Important symbols/config + deps:** `ConvertD3D10ResourceFlags`/`ConvertD3D11ResourceFlags`; resource/view/device/context bridge helpers using `QueryInterface` and `GetDevice`.
- **Integration/risk/study notes:** Shared glue used across most wrappers and device methods. Risk: helper functions do not report HRESULTs, so failed `QueryInterface` paths rely on COM behavior/out-param state discipline by callers.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_util.h`
- **Purpose:** Declares utility bridge/conversion APIs with inline docs.
- **Important symbols/config + deps:** Function contracts for resource/view/device/context conversion between D3D10 and D3D11.
- **Integration/risk/study notes:** Serves as the translation API boundary; good starting point when tracing object flow between layers.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_view_dsv.cpp`
- **Purpose:** Implements `ID3D10DepthStencilView` wrapper.
- **Important symbols/config + deps:** `GetResource` via `GetD3D10ResourceFromView`; `GetDesc` manually maps `D3D11_DEPTH_STENCIL_VIEW_DESC` union fields while ignoring D3D11-only `Flags`.
- **Integration/risk/study notes:** Handles one of the non-trivial view descriptor translations; verify dimension switch coverage when adding newer view types.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_view_dsv.h`
- **Purpose:** Declares `D3D10DepthStencilView`.
- **Important symbols/config + deps:** Standard wrapper methods plus `GetDesc` and `GetResource`.
- **Integration/risk/study notes:** Used heavily by OM clear/set/get paths.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_view_rtv.cpp`
- **Purpose:** Implements `ID3D10RenderTargetView` wrapper.
- **Important symbols/config + deps:** `GetDesc` uses size `static_assert` and reinterpret-cast to `D3D11_RENDER_TARGET_VIEW_DESC`; `GetResource` uses utility bridge.
- **Integration/risk/study notes:** Very thin adapter; risk is again structure layout coupling.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_view_rtv.h`
- **Purpose:** Declares `D3D10RenderTargetView`.
- **Important symbols/config + deps:** Holds `D3D11RenderTargetView*` and exposes `GetD3D11Iface`.
- **Integration/risk/study notes:** Required for OM render-target binding and clear operations.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_view_srv.cpp`
- **Purpose:** Implements `ID3D10ShaderResourceView1` wrapper, including D3D10 and 10.1 descriptor getters.
- **Important symbols/config + deps:** `GetDesc`/`GetDesc1` reinterpret D3D11 desc then clamp `ViewDimension` to D3D10/D3D10.1 valid ranges.
- **Integration/risk/study notes:** Important compatibility guard: unsupported D3D11 dimensions are normalized to `UNKNOWN` instead of leaking invalid enum values.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10_view_srv.h`
- **Purpose:** Declares `D3D10ShaderResourceView`.
- **Important symbols/config + deps:** Inherits `ID3D10ShaderResourceView1`, includes `GetDesc1`, and exposes `GetD3D11Iface`.
- **Integration/risk/study notes:** Bridges SRV objects for shader-stage bind/get operations throughout device methods.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10core.def`
- **Purpose:** Windows module-definition export list for `D3D10CORE.DLL`.
- **Important symbols/config + deps:** Exports `D3D10CoreCreateDevice`, `D3D10CoreGetVersion`, `D3D10CoreRegisterLayers`.
- **Integration/risk/study notes:** Ensures stable symbol exports on PE builds; must stay aligned with actual implemented entry points.

## FILE: `sources/gaming/dxvk/src/d3d10/d3d10core.sym`
- **Purpose:** ELF/Unix linker version script controlling exported symbols.
- **Important symbols/config + deps:** Marks the same three functions `global`, all others `local`.
- **Integration/risk/study notes:** Non-Windows ABI hygiene; keeps shared library surface minimal and consistent.

## FILE: `sources/gaming/dxvk/src/d3d10/meson.build`
- **Purpose:** Build script for `d3d10core` shared library.
- **Important symbols/config + deps:** Platform split: Windows uses `.def` + `lib_d3d11`; non-Windows uses `d3d10core.sym` version script and `d3d11_dep`; generates pkg-config metadata off Windows.
- **Integration/risk/study notes:** Governs linkage and export behavior across platforms; any symbol or dependency drift must be updated here and in `.def`/`.sym`.

## FILE: `sources/gaming/dxvk/src/d3d10/version10_core.rc`
- **Purpose:** Windows resource file embedding version metadata for `D3D10Core.dll`.
- **Important symbols/config + deps:** `FILEVERSION/PRODUCTVERSION 10.0.17763.1`, strings identifying DXVK and Windows-build-compatible version text.
- **Integration/risk/study notes:** Pure packaging/identity metadata; useful for app compatibility checks expecting Windows-like runtime version info.

