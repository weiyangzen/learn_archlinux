# Research: sources/gaming/wine/dlls/oleaut32/oleaut32_oaidl.idl

Source group: `group-019299-f3576ef7bb21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/oleaut32/Makefile.in`
- Purpose: build recipe for `oleaut32.dll` in Wine, including core automation, variant, type library, marshaling, font/picture/property frame code.
- Important config:
  - `MODULE = oleaut32.dll`, `IMPORTLIB = oleaut32`
  - `IMPORTS = uuid ole32 rpcrt4 user32 gdi32 advapi32`
  - `DELAYIMPORTS = comctl32 urlmon windowscodecs`
  - `VER_OLESELFREGISTER = 1` (self-registration behavior enabled)
  - `dlldata_EXTRADEFS` configures proxy/stub generation (`ENTRY_PREFIX=OLEAUTPS_`, `PROXY_CLSID=CLSID_PSFactoryBuffer`)
- Dependencies: COM/OLE core (`ole32`, `rpcrt4`), UI/GDI for font/picture/property UI, registry/resource metadata.
- Integration role: ties IDL-generated proxy/stub pipeline to runtime implementation (`oleaut.c`, `dispatch.c`, `olefont.c`, etc.).
- Risks/study notes: delay-imported modules may shift failures to runtime; proxy build flags are critical for COM remoting compatibility.

### FILE: `sources/gaming/wine/dlls/oleaut32/connpt.c`
- Purpose: generic internal `IConnectionPoint` + `IEnumConnections` implementation used by components like `StdFont`.
- Important symbols:
  - `ConnectionPointImpl`, `EnumConnectionsImpl`
  - `CreateConnectionPoint(...)` exported internal constructor
  - `MAXSINKS` growth policy (+10 slots via `realloc`)
- Dependencies: COM interfaces from `ole2/olectl`, Wine debug, local header `connpt.h`.
- Integration role: event subscription backbone for property notifications and dispinterface events (`IFont` uses this for `IPropertyNotifySink` and `IFontEventsDisp`).
- Risks:
  - No synchronization around sink array; multi-threaded advise/unadvise/enumeration can race.
  - `Advise` doesn’t validate null `pdwCookie`/`lpUnk` defensively.
  - `EnumConnectionsImpl_AddRef/Release` also touch parent `pUnk` refcount each call; lifecycle is subtle and easy to misuse.
- Study notes: cookie is `index+1`; `EnumConnections` snapshots live sinks into `CONNECTDATA[]` and AddRefs each sink.

### FILE: `sources/gaming/wine/dlls/oleaut32/connpt.h`
- Purpose: tiny internal API surface for connection points.
- Important symbols: `HRESULT CreateConnectionPoint(IUnknown *pUnk, REFIID riid, IConnectionPoint **pCP);`
- Dependencies: COM types (`IUnknown`, `REFIID`, `IConnectionPoint`).
- Integration role: consumed by object implementations needing event sinks (`olefont.c`).
- Risks/study notes: only constructor is exposed; no explicit thread-safety contract documented.

### FILE: `sources/gaming/wine/dlls/oleaut32/dispatch.c`
- Purpose: implements Automation dispatch helper APIs and a standard `IDispatch` object (`CreateStdDispatch`).
- Important symbols:
  - Thin wrappers: `DispInvoke`, `DispGetIDsOfNames`
  - Argument helper: `DispGetParam` (reverse positional indexing, named-arg fallback)
  - `StdDispatch` object + vtable (`StdDispatch_*`)
  - `CreateStdDispatch(...)`
- Dependencies: `ITypeInfo`-based invocation (`ITypeInfo_Invoke`, `ITypeInfo_GetIDsOfNames`), COM memory (`CoTaskMemAlloc`).
- Integration role: reusable late-binding adapter for objects that have type info and raw instance pointer.
- Risks:
  - `DispGetParam` comment notes named-arg handling uncertainty.
  - Error path writes `*puArgErr` without checking null when coercion fails.
  - `punkOuter` ignored (aggregation behavior intentionally limited).
- Study notes: `StdDispatch_Invoke/GetIDsOfNames` enforce `riid == IID_NULL`, matching COM dispatch conventions.

### FILE: `sources/gaming/wine/dlls/oleaut32/hash.c`
- Purpose: locale/system-sensitive name hashing for type/dispatch name lookup (`LHashValOfNameSys[A]`).
- Important symbols:
  - Large language-specific lookup tables (`Lookup_16`, `Lookup_32`, ... `Lookup_224`)
  - `LHashValOfNameSysA(SYSKIND, LCID, LPCSTR)`
  - `LHashValOfNameSys(...)` wide-char wrapper
- Dependencies: NLS locale macros/functions (`ConvertDefaultLocale`, `PRIMARYLANGID`, `WideCharToMultiByte`), `SYSKIND`.
- Integration role: emulates Windows hash behavior used in OLE Automation/type library name resolution paths.
- Risks:
  - Behavior is table-driven legacy-encoding logic; hard to verify and easy to regress.
  - ANSI conversion uses `CP_ACP`; results vary by active code page.
- Study notes: hash high word encodes locale bucket + `SYS_MAC` mask; low word uses rolling multiply-add (`37*x + mapped_char`) then `%65599`.

### FILE: `sources/gaming/wine/dlls/oleaut32/oleaut.c`
- Purpose: central OLEAUT runtime: BSTR allocator/cache, active object registration helpers, build/version/query helpers, color translation, class factory routing, proxy/stub dispatch logic.
- Important symbols/config:
  - BSTR internals: `bstr_t`, cache buckets (`BUCKET_SIZE=16`, `BUCKET_BUFFER_SIZE=6`), `SetOaNoCache`, env var `oanocache`
  - Core BSTR APIs: `SysAllocString*`, `SysReAllocString*`, `SysFreeString`, `SysStringLen/ByteLen`
  - ROT APIs: `RegisterActiveObject`, `RevokeActiveObject`, `GetActiveObject`
  - COM proxy/stub plumbing: custom `IPSFactoryBuffer` (`dispatch_typelib_ps_*`), `get_typeinfo_for_iid`, `dispinterface_create_stub`
  - DLL exports: `DllGetClassObject`, `DllMain`, register/unregister forwarding
- Dependencies: `ole32`, `rpcrt4`, type libraries, activation context + registry lookup, GDI (`OleTranslateColor`).
- Integration role: glue layer between automation runtime services and proxy/stub infrastructure (`oleaut32_oaidl/ocidl` generated artifacts and `OLEAUTPS_*`).
- Risks:
  - BSTR cache intentionally may “leak by design” when disabling cache after population.
  - Manual dispinterface stub construction relies on rpcrt4 implementation details.
  - Type library resolution depends on registry/actctx correctness and WOW64 key fallbacks.
- Study notes: distinguishes dual/interface vs dispinterface when creating proxy/stub; falls back to IDispatch-based paths when needed.

### FILE: `sources/gaming/wine/dlls/oleaut32/oleaut32.rc`
- Purpose: resources for `oleaut32.dll`.
- Important symbols:
  - English string table (`IDS_TRUE/FALSE/YES/NO/ON/OFF`)
  - `WINE_REGISTRY` resource embedding `oleaut32.rgs`
- Dependencies: `resource.h`, Wine resource registration pipeline.
- Integration role: provides localized-ish common automation strings and packaged self-registration data.
- Risks/study notes: string resources currently only explicit English block; registration correctness depends on embedded `.rgs`.

### FILE: `sources/gaming/wine/dlls/oleaut32/oleaut32.rgs`
- Purpose: registry script for COM class/interface proxy-stub registrations.
- Important config:
  - `HKCR\CLSID\{...}` entries for PS classes (`PSDispatch`, `PSTypeInfo`, etc.) and `PSSupportErrorInfo`.
  - `HKCR\Interface\{...}\ProxyStubClsid[32]` mappings for automation interfaces.
- Dependencies: consumed by self-registration resource flow.
- Integration role: ensures COM marshaling can locate the correct proxy/stub class IDs.
- Risks:
  - Mismatch between IDL/spec/runtime CLSIDs can break cross-process COM calls.
  - Legacy `ole2disp.dll` inproc targets are compatibility-critical.

### FILE: `sources/gaming/wine/dlls/oleaut32/oleaut32.spec`
- Purpose: export table contract for `oleaut32` (ordinals, signatures, stubs/import-forward markers).
- Important symbols: massive API surface for BSTR/VARIANT/SAFEARRAY/type library/OLE controls, plus private DLL entrypoints.
- Dependencies: must match implementation signatures and ABI calling conventions (`stdcall`, arg types).
- Integration role: primary ABI boundary for Windows app compatibility under Wine.
- Risks:
  - Ordinal/signature drift causes severe runtime breakage.
  - Several entries are `stub`; callers may encounter `E_NOTIMPL`-class behavior.
- Study notes: includes both named exports and ordinal-only historical compatibility expectations.

### FILE: `sources/gaming/wine/dlls/oleaut32/oleaut32_oaidl.idl`
- Purpose: IDL input for proxy/stub generation around OAIDL with a hack to avoid recursive/include conflicts.
- Important symbols/config:
  - `#pragma makedep proxy`, `#pragma makedep register`
  - `cpp_quote("#if 0 ...")` wrapper around `#include "oaidl.idl"` hack
  - `coclass PSFactoryBuffer { interface IPSFactoryBuffer; }`
- Dependencies: MIDL/WIDL toolchain, `oaidl`.
- Integration role: generates proxy/stub registration artifacts used by `OLEAUTPS_*`.
- Risks/study notes: include hack is fragile/toolchain-sensitive but intentional to avoid duplicate definitions.

### FILE: `sources/gaming/wine/dlls/oleaut32/oleaut32_ocidl.idl`
- Purpose: IDL for OCIDL-related coclasses and PS classes (`StdFont`, `StdPicture`, automation proxy classes).
- Important symbols:
  - Coclasses: `StdFont`, `OldFont`, `StdPicture`
  - PS coclasses: `PSDispatch`, `PSEnumVariant`, `PSTypeInfo`, `PSTypeLib`, `PSOAInterface`, `PSTypeComp`, `PSSupportErrorInfo`
  - `CLSID_RecordInfo`
- Dependencies: `ocidl.idl`, COM registration/proxy codegen.
- Integration role: defines COM identities and threading models consumed by registration and class-object dispatch in runtime.
- Risks: threading model mismatches can create apartment/marshaling issues; UUID consistency is mandatory across all artifacts.

### FILE: `sources/gaming/wine/dlls/oleaut32/olefont.c`
- Purpose: full `IFont` implementation (`StdFont`) with `IDispatch`, persistence, connection points, and class factory.
- Important symbols:
  - `OLEFontImpl` multi-interface object (`IFont`, `IDispatch`, `IPersistStream`, `IConnectionPointContainer`, `IPersistPropertyBag`)
  - Font handle cache/list (`HFONTItem`, `OLEFontImpl_hFontList`, `ifont_cnt`, CS lock)
  - Notification path: `OLEFont_SendNotify` via connection points
  - Public API: `OleCreateFontIndirect`
  - Class factory singleton: `STDFONT_CF` (`_get_STDFONT_CF`)
- Dependencies: GDI (`HFONT`, `CreateFontIndirectW`, metrics), COM automation/type info (`stdole2.tlb`), internal `CreateConnectionPoint`.
- Integration role: implements ActiveX/Automation standard font object behavior expected by VB/VBA/OCX ecosystems.
- Risks:
  - Several methods are stub/partial (`EnumConnectionPoints`, `SetHdc`, parts of `IPersistPropertyBag`).
  - Complex refcount interplay for shared `HFONT` external/internal refs; mistakes can leak or prematurely delete GDI fonts.
  - Serialization format assumptions are fixed and legacy.
- Study notes: `realize_font()` normalizes name/charset to actual selected GDI font and caches realized pixel height for `get_Size()`.

