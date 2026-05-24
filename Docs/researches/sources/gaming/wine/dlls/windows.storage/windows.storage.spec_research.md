# Research: sources/gaming/wine/dlls/windows.storage/windows.storage.spec

Source group: `group-019693-82fefe171ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/windows.storage/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/windows.storage/Makefile.in)
- Purpose: Build definition for `windows.storage.dll` in Wine.
- Important symbols/configuration: `MODULE = windows.storage.dll`, `IMPORTS = shell32 combase`, `SOURCES = classes.idl main.c streams.c`.
- Dependencies: Explicit link-time dependency on `shell32` and `combase`; compile-time dependency on generated code from `classes.idl`.
- Integration role: Wires together WinRT activation logic (`main.c`, `streams.c`) plus IDL-generated runtime class metadata.
- Risks: Very small source set suggests intentionally partial implementation; behavior depends heavily on stubs and imported functionality.
- Study notes: Cross-check how `.spec` exports align with this minimal implementation and imported DLLs.

### [sources/gaming/wine/dlls/windows.storage/classes.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/windows.storage/classes.idl)
- Purpose: Declares WinRT runtime class metadata for this DLL.
- Important symbols/configuration: `#pragma makedep register`, `#pragma winrt ns_prefix`, and `runtimeclass RandomAccessStreamReference` in `Windows.Storage.Streams`.
- Dependencies: Imports WinRT base IDLs (`inspectable`, `windows.foundation`, `windows.storage`, etc.) needed for generated interfaces/constants.
- Integration role: Provides class identity used by activation (`RuntimeClass_Windows_Storage_Streams_RandomAccessStreamReference`).
- Risks: Only one runtime class declared; any missing class declarations will make activation fail with class-not-available.
- Study notes: Verify generated headers define the exact runtime class string consumed in `DllGetActivationFactory`.

### [sources/gaming/wine/dlls/windows.storage/main.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/windows.storage/main.c)
- Purpose: Entry points for COM/WinRT class resolution.
- Important symbols/configuration: `DllGetClassObject` (stub, returns `CLASS_E_CLASSNOTAVAILABLE`), `DllGetActivationFactory` (handles one runtime class).
- Dependencies: Uses `WindowsGetStringRawBuffer`, `IActivationFactory_QueryInterface`, `random_access_stream_reference_factory`, and Wine debug logging.
- Integration role: Central dispatcher from class name to the static factory implemented in `streams.c`.
- Risks: No defensive check for `factory == NULL`; `DllGetClassObject` completely unimplemented; activation supports only one class.
- Study notes: Behavior is intentionally WinRT-first; classic COM class object path is disabled.

### [sources/gaming/wine/dlls/windows.storage/private.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/windows.storage/private.h)
- Purpose: Internal shared header for this DLL’s WinRT/COM plumbing.
- Important symbols/configuration: `extern IActivationFactory *random_access_stream_reference_factory;` and `DEFINE_IINSPECTABLE_`/`DEFINE_IINSPECTABLE` helper macros.
- Dependencies: Win32 base headers, `activation.h`, Wine debug, generated `windows.foundation.h`, `windows.storage.h`, `windows.storage.streams.h`.
- Integration role: Standardizes IInspectable method forwarding for interface wrappers, reducing vtable boilerplate in implementation files.
- Risks: Macro-based forwarding assumes correct `base_iface` wiring; misuse can silently route calls to wrong object layout.
- Study notes: This macro pattern is key to understanding how secondary interfaces forward `QueryInterface/AddRef/Release` to a shared base.

### [sources/gaming/wine/dlls/windows.storage/streams.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/windows.storage/streams.c)
- Purpose: Implements `RandomAccessStreamReference` activation factory/statics skeleton.
- Important symbols/configuration: `struct random_access_stream_reference_statics`, `factory_vtbl`, `random_access_stream_reference_statics_vtbl`, global `random_access_stream_reference_factory`.
- Dependencies: Internal macros from `private.h`; WinRT interfaces `IActivationFactory` and `IRandomAccessStreamReferenceStatics`.
- Integration role: Only concrete factory object currently exposed by `DllGetActivationFactory`.
- Risks: Most methods are stubs (`E_NOTIMPL`); `factory_ActivateInstance` returns `S_OK` despite being stub-like (potentially misleading contract); many methods assume non-NULL out-pointers.
- Study notes: `QueryInterface` supports `IUnknown`, `IInspectable`, `IAgileObject`, `IActivationFactory`, and `IRandomAccessStreamReferenceStatics`; `CreateFromStream` is the only method with minimal argument validation (`E_POINTER` when `stream` is null).

### [sources/gaming/wine/dlls/windows.storage/windows.storage.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/windows.storage/windows.storage.spec)
- Purpose: Export map for `windows.storage.dll`, including ordinals, named exports, and private DLL entry points.
- Important symbols/configuration: Private exports `DllGetActivationFactory`, `DllGetClassObject`, `DllMain`, registration APIs; large surface of `SH*`, `IL*`, `Path*`, `ShellExecute*`, and many `stub` exports.
- Dependencies: Tightly coupled to Shell APIs and expected Windows export compatibility; aligns with `IMPORTS = shell32 combase`.
- Integration role: Preserves ABI compatibility by exposing broad Windows API surface while WinRT support is incrementally implemented.
- Risks: Very high stub count means many call paths will be unimplemented at runtime; ordinal-only stubs make behavior auditing harder.
- Study notes: Treat this file as the compatibility contract; compare non-stub exports against actual implementations to identify high-priority gaps.

