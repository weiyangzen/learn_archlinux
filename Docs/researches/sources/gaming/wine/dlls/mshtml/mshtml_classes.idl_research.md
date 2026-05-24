# Research: sources/gaming/wine/dlls/mshtml/mshtml_classes.idl

Source group: `group-019082-59b91d44a867`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mshtml/htmlwindow.c`
- Purpose: Core `window` implementation for Wine mshtml, spanning `IHTMLWindow2` through `IHTMLWindow7` plus private/internal interfaces; manages window lifecycle, script/global dispatch, events, timers, navigation, and Gecko window bridging.
- Important symbols/configuration: `HTMLOuterWindow` vs `HTMLInnerWindow`; `window_map` (RB-tree mapping `mozIDOMWindowProxy` to outer window); `Window_dispex` and dynamic property plumbing (`search_window_props`, `HTMLWindow_find_dispid`, `HTMLWindow_invoke`); compat gates via `dispex_compat_mode`; cycle-collection hooks (`outer_window_ccp`, traverse/unlink callbacks).
- Dependencies: Gecko DOM/XPCOM (`nsIDOMWindow*`, `mozIDOMWindowProxy`), COM/IDispatchEx, Wine dispex/event framework, navigation/binding/script subsystems (`binding.h`, `htmlscript.h`, `htmlevent.h`, etc.), Win32 UI for dialogs (`MessageBoxW`, `DialogBoxParamW`).
- Integration role: This is the behavioral center of browser scripting semantics in Wine mshtml; it connects document objects, event dispatch, frame lookup, global JS names, navigation flows, storage/performance/crypto exposure, and host/container services.
- Risks: Many API surfaces are partial (`E_NOTIMPL`/semi-stub); compatibility-mode branching can diverge subtly from native IE; complex refcount/cycle-collection + detach paths are high-risk for leaks/UAF; `postMessage` behavior differs between direct method and dispatch hook; security-sensitive origin checks depend on URI parsing and mode-specific rules.
- Study notes: Track call flow `create_outer_window -> create_pending_window -> update_window_doc`; map event/property behavior through dispex hooks; focus debugging on lifecycle transitions (`detach_inner_window`, `outer_window_unlink`) and compat-mode-specific hooks (`setTimeout`, `postMessage`, constructor exposure).

## FILE: `sources/gaming/wine/dlls/mshtml/ifacewrap.c`
- Purpose: Low-level interface wrapper vtable that forwards methods to an underlying COM interface pointer layout used by mshtml wrapper objects.
- Important symbols/configuration: `DEFINE_WRAPPER_FUNC` emits arch-specific trampolines; wrapper coverage is methods `3..99`; `iface_wrapper_vtbl` is fixed-size dispatch table.
- Dependencies: Wine asm helper (`wine/asm.h`), ABI assumptions for x86/x64 COM vtable layout, wrapper core funcs (`wrapper_QueryInterface/AddRef/Release`) from mshtml internals.
- Integration role: Provides transparent forwarding for many COM methods without per-method handwritten C stubs.
- Risks: Hardcoded “wrap up to 100 functions” heuristic can fail for larger interfaces; unsupported architectures return `E_NOTIMPL`; any wrapper layout mismatch causes hard crashes.
- Study notes: Verify where wrapped object layout is defined (the code assumes indirection at fixed offsets), and audit all interfaces using this wrapper for method-count assumptions.

## FILE: `sources/gaming/wine/dlls/mshtml/loadopts.c`
- Purpose: Implements `IHtmlLoadOptions`/`IOptionArray` as an in-memory option bag for HTML load parameters.
- Important symbols/configuration: `HTMLLoadOptions` object with linked-list `load_opt` nodes; `QueryOption`/`SetOption` read/write raw binary buffers by option ID.
- Dependencies: COM lifetime conventions, `optary.h` interface contracts, basic heap management.
- Integration role: Factory-created via `CLSID_HTMLLoadOptions` and used by callers expecting IE-style load option storage semantics.
- Risks: Minimal validation (`pcbBuf`, `pBuffer`, allocation failures) makes edge-case robustness weak; raw buffer copy semantics require caller correctness; linear linked-list lookup scales poorly with many options.
- Study notes: Good candidate for defensive checks and allocation-failure handling; behavior currently favors compatibility simplicity over strict robustness.

## FILE: `sources/gaming/wine/dlls/mshtml/main.c`
- Purpose: DLL entrypoint and COM class-factory hub for mshtml; also handles registration, compat-mode config loading, shared helpers (charset/security/status text), and teardown.
- Important symbols/configuration: `DllGetClassObject`, `ClassFactory_*`, `register_server`, `DllRegisterServer/DllUnregisterServer`; compat settings under `HKCU\Software\Wine\MSHTML\CompatMode`; globals `global_max_compat_mode`, `mlang`, `security_manager`.
- Dependencies: Win32 registry/APIs, `advpack!RegInstall`, `mlang` COM, URL/security manager APIs, Gecko loader hooks, Wine resource registration.
- Integration role: Central composition root for exposing mshtml COM classes/protocol handlers and bootstrapping per-process/per-thread runtime services.
- Risks: Several exported functions are stubs/partial; dynamic loading paths (`advpack`, `shdoclc`) assume availability; compat-mode host-match path has subtle resource-management concerns; registry-driven behavior can differ from native defaults.
- Study notes: Trace startup path `DllMain` + `DllGetClassObject`; inspect `register_server` with `mshtml.inf` for deployment behavior; audit compat-mode parsing/matching for correctness and leak safety.

## FILE: `sources/gaming/wine/dlls/mshtml/mshtml.inf`
- Purpose: INF script used for COM/registry registration and MIME/protocol/file-association setup.
- Important symbols/configuration: Sections `RegisterDll/UnregisterDll`, `Classes.Reg`, `Protocols.Reg`, `IE.Reg`, `FileAssoc.Reg`; binds many CLSIDs/progids and protocol handlers (`javascript`, `about`, `res`, etc.).
- Dependencies: Consumed by `advpack!RegInstall` from `main.c`; CLSID symbols must match IDL/spec/resource definitions.
- Integration role: Defines installation-time system integration footprint for mshtml emulation (class registration, MIME DB, file types, IE keys).
- Risks: Broad file-association writes are invasive; legacy IE-oriented keys/values may conflict with modern host expectations; misaligned CLSID entries can break activation/protocol routing.
- Study notes: Treat as authoritative registration contract; when debugging activation failures, cross-check this file first against `mshtml_classes.idl` and `DllGetClassObject` coverage.

## FILE: `sources/gaming/wine/dlls/mshtml/mshtml.rc`
- Purpose: Resource script for strings, dialogs, and embedded assets/registration data.
- Important symbols/configuration: Status strings (`IDS_STATUS_*`), prompt/hyperlink dialog templates, embedded `REGINST mshtml.inf`, embedded `blank.htm`.
- Dependencies: `resource.h`, runtime loading via functions like `LoadStringW` and dialog invocations in window code.
- Integration role: Supplies UI text/dialog resources and links runtime registration data into the binary.
- Risks: English-only defaults and fixed-size dialog layouts; prompt/dialog UX can differ from native IE.
- Study notes: If UI behavior/text differs, verify corresponding IDs here and usage in `htmlwindow.c`/document UI code.

## FILE: `sources/gaming/wine/dlls/mshtml/mshtml.spec`
- Purpose: Export map for `mshtml.dll` (Wine spec), defining callable entry points and calling conventions.
- Important symbols/configuration: Private exports (`DllGetClassObject`, `DllRegisterServer`, etc.), callable helpers (`PrintHTML`, `RunHTMLApplication`), and marked `stub` APIs.
- Dependencies: Must match implemented symbols in C files and expected consumers.
- Integration role: ABI boundary for loader/COM clients and compatibility with applications invoking mshtml exports directly.
- Risks: Stubbed exports can cause runtime feature gaps for apps expecting native behavior.
- Study notes: Use this file to quickly identify implemented-vs-stub API surface during triage.

## FILE: `sources/gaming/wine/dlls/mshtml/mshtml_classes.idl`
- Purpose: Declares mshtml coclasses, UUIDs, threading model, helpstrings, and progids for registration/type generation.
- Important symbols/configuration: Class list covering documents, protocols, scriptlet-related classes, filters, popup/server docs, `HTMLLoadOptions`, etc.; `#pragma makedep register`.
- Dependencies: Registration pipeline (`register_server`/INF), generated type info, COM activation paths.
- Integration role: Source of truth for class identities consumed by registration and class-factory dispatch logic.
- Risks: UUID/progid mismatches with code/INF break activation; multiple filter coclasses sharing one UUID are compatibility-sensitive and easy to mis-handle.
- Study notes: Cross-validate this IDL against `mshtml.inf` and `DllGetClassObject`; missing implementation for declared coclasses indicates intentional delegation or unimplemented surface.

