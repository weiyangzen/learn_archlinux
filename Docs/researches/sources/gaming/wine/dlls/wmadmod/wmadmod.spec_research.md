# Research: sources/gaming/wine/dlls/wmadmod/wmadmod.spec

Source group: `group-019815-6db5d5e62752`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wmadmod/Makefile.in`

**Purpose**
Build definition for Wine’s `wmadmod.dll` module (WMA decoder media object shim/registration DLL).

**Important symbols/configuration**
- `MODULE = wmadmod.dll`
- `IMPORTS = combase mfplat msdmo mfuuid dmoguids strmiids wmcodecdspuuid uuid`
- `SOURCES = wmadmod.c wmadmod.idl`

**Dependencies**
- COM base (`combase`, `uuid`)
- Media Foundation (`mfplat`, `mfuuid`)
- DirectX Media Objects stack (`msdmo`, `dmoguids`, `strmiids`)
- WMA codec-related GUID set (`wmcodecdspuuid`)

**Integration role**
Declares link-time dependencies and compilation units so Wine can expose COM class factory + self-registration entry points for the WMA decoder component.

**Risks**
- Tight coupling to GUID/registry ecosystems across MF + DMO; missing import libs would break build or runtime registration.
- Only two source units; behavior relies heavily on external runtime components.

**Study notes**
- Verify where `CLSID_wg_wma_decoder` is implemented to understand end-to-end decode path.
- Compare with other Wine decoder DLL makefiles for consistency in import sets.

---

## FILE: `sources/gaming/wine/dlls/wmadmod/wmadmod.c`

**Purpose**
Implements COM class object retrieval and server registration/unregistration for `CLSID_WMADecMediaObject`, bridging legacy DMO and Media Foundation registration to an underlying decoder class.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(dmo)` for logging.
- `wma_decoder_factory_CreateInstance()`:
  - Calls `CoCreateInstance()` on internal `CLSID_wg_wma_decoder` (`5b4d4e54-0620-4cf9-94ae-7823965c28b6`).
  - Acts as forwarding factory rather than direct decoder implementation.
- `class_factory_*` methods:
  - Minimal/static factory; `AddRef` returns `2`, `Release` returns `1` (non-refcounted singleton pattern).
- `DllGetClassObject()`:
  - Supports only `CLSID_WMADecMediaObject`; otherwise `CLASS_E_CLASSNOTAVAILABLE`.
- `DllRegisterServer()` registers:
  - COM resources via `__wine_register_resources()`
  - MF transform via `MFTRegister(...)` in `MFT_CATEGORY_AUDIO_DECODER`
  - DMO via `DMORegister(...)` in `DMOCATEGORY_AUDIO_DECODER`
- Registered input formats:
  - MF: `MSAUDIO1`, `WMAudioV8`, `WMAudioV9`, `WMAudio_Lossless`
  - DMO: `WMAUDIO2`, `WMAUDIO3`, `WMAUDIO_LOSSLESS`, `MSAUDIO1`
- Registered output formats:
  - MF: PCM + Float
  - DMO: PCM + IEEE float
- `DllUnregisterServer()` mirrors cleanup with `__wine_unregister_resources`, `MFTUnregister`, `DMOUnregister`.

**Dependencies**
- COM: `CoCreateInstance`, `IClassFactory`
- Media Foundation: `MFTRegister`, `MFTUnregister`, media type GUIDs
- DMO: `DMORegister`, `DMOUnregister`, partial media types
- Wine resource registration helpers (`__wine_register_resources`)

**Integration role**
This DLL is a compatibility registration/activation layer: clients request `CLSID_WMADecMediaObject`, and Wine routes instantiation to an internal WG decoder while advertising support through both MF and DMO discovery paths.

**Risks**
- Hardcoded forwarding CLSID must stay aligned with underlying decoder provider; mismatch causes activation failure.
- Partial registration failure path returns early and may leave partial state (depends on caller/install flow handling retries/cleanup).
- No custom `DllCanUnloadNow` logic here; unload behavior depends on broader module conventions.

**Study notes**
- Trace where `CLSID_wg_wma_decoder` is registered and implemented to assess codec backend and licensing boundaries.
- Confirm whether MF/DMO subtype lists match native Windows behavior for app compatibility edge cases.

---

## FILE: `sources/gaming/wine/dlls/wmadmod/wmadmod.idl`

**Purpose**
Declares the COM coclass metadata used for registration/build generation.

**Important symbols/configuration**
- `#pragma makedep register` indicates registration metadata generation in Wine build flow.
- Coclass:
  - Name: `CWMADecMediaObject`
  - UUID: `2eeb4adf-4578-4d10-bca7-bb955f56320a`
  - `threading(both)`

**Dependencies**
- MIDL/IDL toolchain and Wine registration generation flow.
- UUID expected to correspond to `CLSID_WMADecMediaObject` used in C code.

**Integration role**
Provides authoritative COM identity and threading model so registration resources can be emitted and consumed by `DllRegisterServer`.

**Risks**
- UUID/threading mismatch with runtime expectations would break activation or threading safety assumptions.
- Empty coclass body means interface surface is implicit/external; requires other headers/libraries to define behavior.

**Study notes**
- Cross-check generated registry entries from this IDL against native class registration values.
- Verify that `threading(both)` aligns with actual decoder object threading guarantees.

---

## FILE: `sources/gaming/wine/dlls/wmadmod/wmadmod.spec`

**Purpose**
Defines exported DLL entry points and visibility for Wine module loader.

**Important symbols/configuration**
- Private stdcall exports:
  - `DllCanUnloadNow()`
  - `DllGetClassObject(ptr ptr ptr)`
  - `DllRegisterServer()`
  - `DllUnregisterServer()`

**Dependencies**
- Wine spec/loader mechanism and COM server conventions.

**Integration role**
Ensures required COM self-registration/class-factory entry points are available to system/runtime while keeping them private (not public Win32 API surface).

**Risks**
- Export signature mismatch would break COM activation/registration tooling.
- `DllCanUnloadNow` is exported here but not shown in provided C file; likely resolved elsewhere/generated, worth verification.

**Study notes**
- Inspect final built export table to confirm symbol resolution for `DllCanUnloadNow`.
- Compare with other Wine codec modules’ `.spec` files for consistency.

