# Research: sources/gaming/wine/dlls/windows.media/windows.media.spec

Source group: `group-019670-b20ee1869f7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.media/Makefile.in`
- **Purpose:** Build definition for `windows.media.dll` in Wine.
- **Important symbols/configuration:** `MODULE = windows.media.dll`; `IMPORTS = combase`; `SOURCES` includes `captions.c`, `classes.idl`, `main.c`, `transcoder.c`.
- **Dependencies:** COM/WinRT base support via `combase`; generated headers/stubs from IDL input.
- **Integration role:** Declares compilation units that implement WinRT activation and media-related runtime classes.
- **Risks:** Missing source entries or wrong import list would silently drop class support or break linkage.
- **Study notes:** This file is the authoritative map of what functionality is actually compiled into the DLL.

### `sources/gaming/wine/dlls/windows.media/captions.c`
- **Purpose:** Implements WinRT activation and static property surface for `Windows.Media.ClosedCaptioning.ClosedCaptionProperties`.
- **Important symbols/configuration:**  
  - `struct captions_statics` holds both `IActivationFactory` and `IClosedCaptionPropertiesStatics`.  
  - `factory_QueryInterface` exposes `IUnknown`, `IInspectable`, `IActivationFactory`, and `IClosedCaptionPropertiesStatics`.  
  - `DEFINE_IINSPECTABLE(...)` bridges `IClosedCaptionPropertiesStatics` methods to base inspectable behavior.  
  - Exported global: `IActivationFactory *captions_factory`.
- **Dependencies:** `private.h` WinRT interfaces/types; Wine debug macros; COM refcount primitives (`InterlockedIncrement/Decrement`).
- **Integration role:** Serves factory returned by `DllGetActivationFactory` for Closed Caption runtime class.
- **Risks:**  
  - Many `IInspectable` methods are `E_NOTIMPL`.  
  - “Semi-stub” getters always return `*_Default`, ignoring system/user caption preferences.  
  - Computed color getters return `E_NOTIMPL`, so callers needing resolved `Color` will fail.
- **Study notes:** Static singleton object (`ref` starts at 1) is never freed; behavior is intentionally partial and mostly compatibility scaffolding.

### `sources/gaming/wine/dlls/windows.media/classes.idl`
- **Purpose:** Declares WinRT runtime classes exposed by this DLL.
- **Important symbols/configuration:**  
  - `#pragma makedep register` and `#pragma winrt ns_prefix`.  
  - Imports `windows.media.closedcaptioning.idl` and `windows.media.transcoding.idl`.  
  - Declares runtime classes `ClosedCaptionProperties` and `MediaTranscoder`.
- **Dependencies:** External IDL contracts for the namespaces/interfaces.
- **Integration role:** Drives generated metadata/headers and class registration mapping for activation.
- **Risks:** Contract drift if imported IDLs evolve but implementation lags.
- **Study notes:** This file is the API surface declaration counterpart to `DllGetActivationFactory` string matching.

### `sources/gaming/wine/dlls/windows.media/main.c`
- **Purpose:** DLL entrypoints for COM/WinRT class activation dispatch.
- **Important symbols/configuration:**  
  - `DllGetClassObject` currently stubbed (`CLASS_E_CLASSNOTAVAILABLE`).  
  - `DllGetActivationFactory` matches `HSTRING` class names to `captions_factory` and `media_transcoder_factory`.
- **Dependencies:** `private.h` runtime class name constants and factory externs; WinRT string API (`WindowsGetStringRawBuffer`).
- **Integration role:** Central activation router for both runtime classes in this module.
- **Risks:**  
  - No null-check on `factory` output pointer before `*factory = NULL`.  
  - Uses two separate `if` checks (not `else if`); harmless now but can matter if class strings overlap in future refactors.  
  - COM class-object path is unavailable due to stubbed `DllGetClassObject`.
- **Study notes:** Activation success depends entirely on exact runtime class string constants.

### `sources/gaming/wine/dlls/windows.media/private.h`
- **Purpose:** Internal shared header for this DLL’s WinRT/COM implementation.
- **Important symbols/configuration:**  
  - Includes foundational Windows and WinRT headers; sets `WIDL_using_*` feature macros before includes.  
  - Declares `extern IActivationFactory *captions_factory;` and `*media_transcoder_factory;`.  
  - Defines `DEFINE_IINSPECTABLE_` and `DEFINE_IINSPECTABLE` helper macros to generate forwarding vtable methods.
- **Dependencies:** Wine/Windows headers, generated WinRT headers (`windows.media.closedcaptioning.h`, `windows.media.transcoding.h`).
- **Integration role:** Reduces duplicated COM boilerplate and standardizes inspectable forwarding patterns across classes.
- **Risks:** Macro-heavy pattern can hide subtle lifetime/interface mistakes; forwarding assumes correct base-interface layout.
- **Study notes:** Understanding these macros is key to reading method dispatch in `captions.c`.

### `sources/gaming/wine/dlls/windows.media/transcoder.c`
- **Purpose:** Implements `Windows.Media.Transcoding.MediaTranscoder` activation factory and object skeleton.
- **Important symbols/configuration:**  
  - `struct media_transcoder` with `IMediaTranscoder_iface` and `ref`.  
  - `media_transcoder_vtbl` includes full method set but nearly all methods are stubs returning `E_NOTIMPL`.  
  - `factory_ActivateInstance` allocates/initializes a new transcoder object (`calloc`, ref=1).  
  - Exported global: `IActivationFactory *media_transcoder_factory`.
- **Dependencies:** `private.h` for WinRT interface types (storage streams, media properties, async ops); Wine debug/logging.
- **Integration role:** Provides activatable class instance creation so WinRT clients can instantiate `MediaTranscoder`.
- **Risks:**  
  - Functional behavior is mostly absent (`E_NOTIMPL` across transcode/effect/property methods).  
  - `GetIids/GetRuntimeClassName/GetTrustLevel` unimplemented may break consumers expecting full WinRT metadata behavior.  
  - Factory is singleton with refcount changes but no teardown path (acceptable pattern, but worth noting).
- **Study notes:** Compared to `captions.c`, this class supports real `ActivateInstance` allocation, but instance methods are compatibility placeholders.

### `sources/gaming/wine/dlls/windows.media/windows.media.spec`
- **Purpose:** Wine spec exports for private DLL entrypoints.
- **Important symbols/configuration:** Exports `DllGetActivationFactory`, `DllCanUnloadNow`, `DllGetClassObject` as `-private stdcall`.
- **Dependencies:** Corresponding implementations in C objects linked into module.
- **Integration role:** Defines what loader/runtime can call from this DLL.
- **Risks:** `DllCanUnloadNow` is listed but not shown in provided sources; implementation likely elsewhere or unresolved in this slice.
- **Study notes:** `-private` indicates internal/runtime-facing exports rather than general app-facing API surface.

