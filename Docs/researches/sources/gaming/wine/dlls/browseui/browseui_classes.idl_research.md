# Research: sources/gaming/wine/dlls/browseui/browseui_classes.idl

Source group: `group-018502-df360519a26f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/browseui/Makefile.in`
- **Purpose**: Build recipe for `browseui.dll` within Wine.
- **Important symbols/config**: `MODULE=browseui.dll`, `IMPORTS=uuid ole32 comctl32 user32 advapi32`, `EXTRADLLFLAGS=-Wb,--prefer-native`, version metadata (`6,0,2900,2180`), self-registration flag.
- **Dependencies**: Links core COM/Win32/UI libs and compiles `aclmulti.c`, `aclsource.c`, `browseui_main.c`, `compcatcachedaemon.c`, `progressdlg.c`, plus resources/IDL.
- **Integration role**: Declares the unit boundary for all browseui COM classes and exported DLL entrypoints.
- **Risks**: `--prefer-native` can change runtime behavior if native DLL present; versioning may affect app compatibility heuristics.
- **Study notes**: Use this file to enumerate implementation surface quickly before deep code tracing.

### FILE: `sources/gaming/wine/dlls/browseui/aclmulti.c`
- **Purpose**: Implements `CLSID_ACLMulti` as a multi-source autocomplete aggregator.
- **Important symbols/config**: `ACLMulti` struct exposing `IEnumString`, `IACList`, `IObjMgr`; `ACLMultiSublist` cache (`punk`, `pEnum`, `pACL`); `ACLMulti_Append/Remove`, `ACLMulti_Next`, `ACLMulti_Expand`.
- **Dependencies**: COM interfaces from shell (`IEnumString`, `IACList`, `IObjMgr`), Wine debug/logging, global `BROWSEUI_refCount`.
- **Integration role**: Lets callers combine multiple autocomplete providers and enumerate across them sequentially.
- **Risks**: `realloc` results not null-checked in append/remove paths; behavior intentionally mimics native quirks (`Skip`=`E_NOTIMPL`, `Clone`=`E_OUTOFMEMORY`) that may surprise generic callers.
- **Study notes**: Key behavior detail is `Next()` always requesting one element from current child enumerator and moving forward on `S_FALSE`.

### FILE: `sources/gaming/wine/dlls/browseui/aclsource.c`
- **Purpose**: Skeleton for shell-folder autocomplete source (`CLSID_ACListISF`).
- **Important symbols/config**: `ACLShellSource` with `IEnumString` + `IACList2`, option state `dwOptions`; working `GetOptions/SetOptions`; constructor.
- **Dependencies**: Shell COM interfaces; Wine debug; `browseui.h`.
- **Integration role**: Registered COM class exists and can be instantiated/QI’d, but core enumeration/expand logic is not implemented.
- **Risks**: Major functionality is stubbed (`Next/Skip/Reset/Clone/Expand` return `E_NOTIMPL`), so autocomplete behavior relying on ACListISF is incomplete.
- **Study notes**: Treat as compatibility scaffold; useful to map expected interface contract before implementing real ISF-backed enumeration.

### FILE: `sources/gaming/wine/dlls/browseui/browseui.h`
- **Purpose**: Internal header tying browseui modules together.
- **Important symbols/config**: globals `BROWSEUI_refCount`, `BROWSEUI_hinstance`; constructors for all classes; external `CLSID_CompCatCacheDaemon`.
- **Dependencies**: Shared include point for all implementation C files.
- **Integration role**: Defines module-local ABI between class factory (`browseui_main.c`) and concrete class implementations.
- **Risks**: Manual global lifetime accounting (`BROWSEUI_refCount`) requires strict balance across modules.
- **Study notes**: Start here to identify all class constructors and global ownership model.

### FILE: `sources/gaming/wine/dlls/browseui/browseui.rc`
- **Purpose**: Resource script for progress dialog UI and localized strings.
- **Important symbols/config**: String table IDs (`IDS_CANCELLING`, `IDS_REMAINING*`, time units); dialog template `IDD_PROGRESS_DLG` with animation control, three text lines, progress bar, cancel button.
- **Dependencies**: `resids.h`, common controls classes (`ANIMATE_CLASSA`, `PROGRESS_CLASSA`).
- **Integration role**: Runtime UI assets consumed by `progressdlg.c`.
- **Risks**: English-only resource in this file; formatting strings drive remaining-time messaging correctness.
- **Study notes**: Cross-check control IDs with `progressdlg.c` message/update code.

### FILE: `sources/gaming/wine/dlls/browseui/browseui.spec`
- **Purpose**: Declares exported DLL entrypoints for Wine loader.
- **Important symbols/config**: Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllGetVersion`, `DllInstall`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies**: Exported implementations mostly in `browseui_main.c` and Wine registration machinery.
- **Integration role**: COM activation/registration boundary for external consumers.
- **Risks**: Missing or stubbed implementations behind declared exports can produce runtime registration/activation gaps.
- **Study notes**: Use with `browseui_main.c` to confirm each exported function’s implementation status.

### FILE: `sources/gaming/wine/dlls/browseui/browseui_classes.idl`
- **Purpose**: COM class registration metadata for browseui coclasses.
- **Important symbols/config**: COCALSS declarations and UUIDs for `ACLMulti`, `ProgressDialog`, `CompCatCacheDaemon`, `ACListISF`; threading models (`apartment`/`both`).
- **Dependencies**: `#pragma makedep register` for generated registration artifacts.
- **Integration role**: Defines COM identity and default interface exposure used by `DllGetClassObject` mapping.
- **Risks**: Threading model declarations must remain consistent with implementation behavior.
- **Study notes**: Fastest source for CLSID/interface intent and expected COM contract surface.

### FILE: `sources/gaming/wine/dlls/browseui/browseui_main.c`
- **Purpose**: Core DLL/COM plumbing: class table, class factory, `DllMain`, `DllCanUnloadNow`, `DllGetClassObject`, `DllInstall`.
- **Important symbols/config**: `ClassesTable` mapping CLSIDs to constructors; `ClassFactory` impl; globals `BROWSEUI_refCount` and `BROWSEUI_hinstance`; locally defined `CLSID_CompCatCacheDaemon`.
- **Dependencies**: Constructors from other modules, shell GUIDs, COM base interfaces.
- **Integration role**: Central activation hub connecting external COM requests to concrete objects.
- **Risks**: `ClassFactory_Constructor` does not check `malloc` failure; `DllInstall` is stub-only (`S_OK`), so installation semantics are minimal.
- **Study notes**: Reference-count policy is split: class factories and some objects increment module refcount for unload gating.

### FILE: `sources/gaming/wine/dlls/browseui/compcatcachedaemon.c`
- **Purpose**: Implements `CompCatCacheDaemon` as `IRunnableTask` object.
- **Important symbols/config**: `CompCatCacheDaemon` struct with `IRunnableTask`, `refCount`, `CRITICAL_SECTION`; all task methods (`Run/Kill/Suspend/Resume/IsRunning`) stubbed.
- **Dependencies**: COM task interface, synchronization primitives, `BROWSEUI_refCount`.
- **Integration role**: Provides class instantiation and interface compatibility for callers expecting this COM object.
- **Risks**: Functional behavior absent despite successful object creation; potential false-positive success paths (`Run` returns `S_OK` but does nothing).
- **Study notes**: Useful mainly for compatibility scaffolding and lifetime/synchronization pattern reference.

### FILE: `sources/gaming/wine/dlls/browseui/progressdlg.c`
- **Purpose**: Substantial implementation of `IProgressDialog` + `IOleWindow`, including UI thread/dialog lifecycle.
- **Important symbols/config**: `ProgressDialog` state struct; update flags (`UPDATE_*`), custom messages (`WM_DLG_UPDATE`, `WM_DLG_DESTROY`); methods for start/stop/title/lines/progress/cancel; auto-time estimation logic.
- **Dependencies**: Common controls, Win32 dialog/message APIs, resource IDs/strings from `resids.h`/`browseui.rc`, `BROWSEUI_hinstance`.
- **Integration role**: Primary user-visible feature in this DLL; offers Explorer-like progress window behavior.
- **Risks**: Cross-thread UI signaling complexity; some API parts stubbed (`Timer`, `IOleWindow::ContextSensitiveHelp`); `SetAnimation` assumes valid dialog handle.
- **Study notes**: Pay attention to lock discipline: state updated under critical section, UI updates signaled after lock release to avoid deadlock.

### FILE: `sources/gaming/wine/dlls/browseui/resids.h`
- **Purpose**: Shared resource ID definitions for dialog controls and strings.
- **Important symbols/config**: IDs for status strings (`16`-`21`), controls (`IDC_ANIMATION`, `IDC_PROGRESS_BAR`, `IDC_TEXT_LINE`), and `IDD_PROGRESS_DLG`.
- **Dependencies**: Included by both resource script and C sources.
- **Integration role**: Keeps runtime code and `.rc` template aligned on identifiers.
- **Risks**: ID drift would silently break UI text/control updates.
- **Study notes**: Keep synchronized whenever dialog layout/resource strings change.

