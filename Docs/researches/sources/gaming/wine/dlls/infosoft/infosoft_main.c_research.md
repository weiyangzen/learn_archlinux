# Research: sources/gaming/wine/dlls/infosoft/infosoft_main.c

Source group: `group-018916-98ccbc1b4e07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/infosoft/Makefile.in`
- **Purpose:** Build definition for `infosoft.dll`, a Wine DLL implementing Infosoft word-breaker COM pieces.
- **Important symbols/configuration:**  
`MODULE = infosoft.dll`; `IMPORTS = uuid advapi32`; `EXTRADLLFLAGS = -Wb,--prefer-native`; sources are `infosoft.idl`, `infosoft_main.c`, `wordbreaker.c`.
- **Dependencies:** Wine build system, COM/UUID support, Advapi32 (typically for registry/registration paths).
- **Integration role:** Connects IDL + COM factory + implementation into one DLL and marks native-preferred behavior.
- **Risks:** `--prefer-native` can shift runtime behavior if a native Windows `infosoft.dll` is present; behavior may differ from Wine builtin.
- **Study notes:** Track where `advapi32` calls are actually used (likely registration paths, possibly generated glue).

## `sources/gaming/wine/dlls/infosoft/infosoft.idl`
- **Purpose:** Declares COM class metadata for this DLL.
- **Important symbols/configuration:**  
Coclass `wb_Neutral`; CLSID `369647e0-17b0-11ce-9950-00aa004bbb1f`; interface `IWordBreaker`; `threading(both)`; `#pragma makedep register`.
- **Dependencies:** `IWordBreaker` definition (from indexing/search headers), Wine IDL toolchain.
- **Integration role:** Provides type library/registration identity used by `DllGetClassObject` and COM activation.
- **Risks:** Registration/CLSID mismatch would break activation; only one coclass declared here.
- **Study notes:** Verify CLSID constant mapping (`CLSID_wb_Neutral`) in generated headers and runtime registration output.

## `sources/gaming/wine/dlls/infosoft/infosoft.spec`
- **Purpose:** Export table for DLL entry points.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** COM server contract expected by loaders/registration tooling.
- **Integration role:** Makes the DLL consumable as a COM in-proc server.
- **Risks:** If export signatures drift from implementation, COM activation/registration fails; implementations for some exports are not shown in provided snippets.
- **Study notes:** Cross-check actual symbol providers during final link for all four exports.

## `sources/gaming/wine/dlls/infosoft/infosoft_main.c`
- **Purpose:** Implements COM class-factory layer and `DllGetClassObject`.
- **Important symbols/configuration:**  
`CFImpl` class-factory wrapper; `wb_cf` static factory bound to `wb_Constructor`; `DllGetClassObject` routes only `CLSID_wb_Neutral`.
- **Dependencies:** COM (`IClassFactory`, `IUnknown`), GUIDs from `infosoft.idl` output, implementation constructor from `wordbreaker.c`.
- **Integration role:** Central activation bridge from CLSID request to concrete `IWordBreaker` instance.
- **Risks:**  
`IClassFactory::QueryInterface` returns interface pointer without `AddRef` (COM lifetime contract risk).  
`LockServer` is `E_NOTIMPL`.  
Factory `AddRef/Release` are constant no-op style (singleton assumption).
- **Study notes:** Compare with other Wine COM factories to confirm expected reference-counting pattern and aggregation handling.

## `sources/gaming/wine/dlls/infosoft/wordbreaker.c`
- **Purpose:** Concrete `IWordBreaker` implementation and object constructor.
- **Important symbols/configuration:**  
`wordbreaker_impl` with `ref`; vtbl methods `wb_Init`, `wb_BreakText`, `wb_ComposePhrase`, `wb_GetLicenseToUse`; helper `call_sink`; exported constructor `wb_Constructor`.
- **Dependencies:** `indexsrv.h` interfaces (`IWordBreaker`, `IWordSink`, `IPhraseSink`, `TEXT_SOURCE`), Wine heap/debug APIs.
- **Integration role:** Performs tokenization and emits words via `IWordSink_PutWord`; used by class factory in `infosoft_main.c`.
- **Risks:**  
`wb_QueryInterface` also returns interface without `AddRef` (lifetime correctness issue).  
`wb_Init` does not validate `pfLicense` before dereference (null-pointer crash risk).  
`wb_BreakText` is minimal tokenization (punctuation/whitespace split only), no phrase sink behavior (`FIXME`).  
`wb_Constructor` ignores COM aggregation constraints (`pUnkOuter` not enforced).
- **Study notes:** Validate expected `TEXT_SOURCE` refill semantics and whether `ulMaxTokenSize` should be enforced/truncation-aware in `BreakText`.

