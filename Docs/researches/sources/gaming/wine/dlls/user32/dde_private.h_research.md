# Research: sources/gaming/wine/dlls/user32/dde_private.h

Source group: `group-019542-c29fad9467b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/dde_client.c`
- Purpose: Implements DDEML client-side conversation setup, transaction queueing, reply matching, and client window proc handling for `WM_DDE_*`.
- Important symbols/config: `DdeConnect`, `DdeReconnect`, `DdeClientTransaction`, `DdeDisconnect`, `DdeAbandonTransaction`, `WDML_ClientProc`, `WDML_SyncWaitTransactionReply`; class names `WDML_szClientConvClassA/W`; status bits like `ST_CONNECTED`, `ST_TERMINATED`, `ST_BLOCKED`; timeout behavior (`TIMEOUT_ASYNC` vs sync wait loop).
- Dependencies: Strongly coupled to `dde_misc.c` utilities (`WDML_GetInstance`, `WDML_AddConv`, queue/link helpers, `PackDDElParam`/`UnpackDDElParam`/`FreeDDElParam`, atom/HSZ conversion); relies on Win32 messaging, global atoms/memory, and callback dispatch.
- Integration role: Client half of Wine’s DDE stack; converts API calls into queued DDE messages and reconciles replies with pending `WDML_XACT` entries.
- Risks: Several stubs (`DdeConnectList`, `DdeQueryNextServer`, `DdeDisconnectList`); noted leak risk (`FIXME` in advise memory ownership); subtle message/param handling paths can mis-free or mismatch (`WM_DDE_DATA`/`WM_DDE_ACK` handling); race-sensitive state updates if conversation disappears mid-wait.
- Study notes: Trace one full request lifecycle (`DdeClientTransaction` -> queue helper -> `WDML_ClientHandle` -> `WDML_HandleReply` -> unqueue/free); compare async completion callback path (`XTYP_XACT_COMPLETE`) with sync return path.

## `sources/gaming/wine/dlls/user32/dde_misc.c`
- Purpose: Shared DDEML infrastructure: instance lifecycle, string/atom management, DDE lParam packing, data handle conversion, conversation/link/transaction registries, callback enable/disable.
- Important symbols/config: `WDML_InstanceList`, `WDML_CritSect`, `DdeInitialize*`/`DdeUninitialize`, `DdeGetLastError`, `DdeCreateStringHandle*`/`DdeFreeStringHandle`, `DdeCreateDataHandle`/`DdeAccessData`, `WDML_DataHandle2Global`/`WDML_Global2DataHandle`, `WDML_AddConv`/`WDML_RemoveConv`, `WDML_AddLink`/`WDML_RemoveLink`, `DdeEnableCallback`.
- Dependencies: Central dependency hub for both `dde_client.c` and `dde_server.c`; uses atom APIs, global memory, window class/event windows, and callback into app-provided DDE proc.
- Integration role: Core state manager for WDML internal objects (`WDML_INSTANCE`, `WDML_CONV`, `WDML_XACT`, `WDML_LINK`, `WDML_SERVER`) and protocol plumbing for payload conversion.
- Risks: Multiple `FIXME`/stubbed behaviors (`ImpersonateDdeClientWindow`, QoS, reinit edge details); lock/thread affinity constraints (`WDML_GetInstance` rejects wrong thread) can surface as hard-to-debug failures; format support in data conversion is partial (mostly text/bitmap).
- Study notes: Map ownership/refcount rules carefully (HSZ nodes, transaction `hMem`, app-owned data handles) before modifying; review callback blocking semantics (`CBR_BLOCK`, queue replay in `WDML_EnableCallback`).

## `sources/gaming/wine/dlls/user32/dde_private.h`
- Purpose: Internal DDEML contract defining WDML data structures, constants, message IDs, window extra offsets, and cross-module function prototypes.
- Important symbols/config: Core structs `WDML_INSTANCE`, `WDML_CONV`, `WDML_XACT`, `WDML_LINK`, `WDML_SERVER`, `WINE_DDEHEAD`, `DDE_DATAHANDLE_HEAD`; enums `WDML_SIDE`, `WDML_QUEUE_STATE`; magic `WDML_CONV_MAGIC`; custom msgs `WM_WDML_REGISTER/UNREGISTER/CONNECT_CONFIRM`; GWL offsets `GWL_WDML_INSTANCE/CONVERSATION/SERVER`.
- Dependencies: Included by client/server/misc modules; interfaces with Win32 DDE types (`dde.h`, `ddeml.h`).
- Integration role: Single source of truth for WDML object model and module boundaries.
- Risks: ABI/layout sensitivity (bitfields, handle casting, window-long offsets); incorrect changes here can corrupt all DDE message flow.
- Study notes: Treat as protocol header; verify every struct field usage before refactors.

## `sources/gaming/wine/dlls/user32/dde_server.c`
- Purpose: Implements DDEML server-side registration, initiate/connect acceptance, incoming `WM_DDE_*` queueing, callback invocation, and server-side reply/ack generation.
- Important symbols/config: `DdeNameService`, `DdePostAdvise`, `WDML_ServerNameProc`, `WDML_ServerConvProc`, `WDML_ServerHandle`; per-message queue/handler pairs (`Request`, `Advise`, `Unadvise`, `Execute`, `Poke`, `Terminate`); class names `WDML_szServerConvClassA/W`.
- Dependencies: Uses misc-layer registries and conversions (`WDML_AddServer`, `WDML_AddConv`, `WDML_PostAck`, data handle/global conversion, link tables); message protocol helpers (`PackDDElParam` reuse).
- Integration role: Server half of WDML; consumes client DDE messages and transforms app callback return values into DDE wire responses and link state updates.
- Risks: Many message cases in `WDML_ServerNameProc` still `FIXME`; execute path does heuristic ANSI/Unicode mapping (`data_looks_unicode`) that may misclassify payloads; ACK/data posting failures directly drop connection state.
- Study notes: Validate callback contract handling (`DDE_FACK`, `DDE_FBUSY`, `CBR_BLOCK`) per transaction type; trace server queue + blocked replay interaction with `DdeEnableCallback`.

## `sources/gaming/wine/dlls/user32/defdlg.c`
- Purpose: Default dialog procedure support: focus/default-button management, standard dialog message fallback behavior, and `DIALOGINFO` allocation lifecycle.
- Important symbols/config: `DEFDLG_SetFocus`, `DEFDLG_SaveFocus`, `DEFDLG_RestoreFocus`, `DEFDLG_SetDefId`, `DEFDLG_SetDefButton`, `DEFDLG_Proc`, `USER_DefDlgProcA/W`, `DialogWndProcA/W`, `DIALOG_get_info`.
- Dependencies: Uses dialog internals (`DIALOGINFO`, `NtUserGet/SetDialogInfo`) and control messaging (`WM_GETDLGCODE`, `BM_SETSTYLE`, `DM_SETDEFID`/`DM_GETDEFID`).
- Integration role: Shared fallback path when app dialog proc returns unhandled; ensures Windows-compatible focus/default button semantics.
- Risks: Behavior depends on subtle message ordering (`WM_ACTIVATE`, `WM_SETFOCUS`, `WM_NCDESTROY`); default-button transitions across nested control parents can regress UX if altered.
- Study notes: Cross-read with `dialog.c` keyboard navigation logic for end-to-end default-button/focus behavior.

## `sources/gaming/wine/dlls/user32/defwnd.c`
- Purpose: ANSI/Unicode `DefWindowProc` implementations with special handling for system commands and IME composition/key translation.
- Important symbols/config: `DefWindowProcA/W`, `default_ime_compositionA/W`, `WM_IME_*` handling, `NC_HandleSysCommand`, `NtUserMessageCall(...NtUserDefWindowProc...)`.
- Dependencies: IME APIs (`ImmGetContext`, `ImmGetCompositionString*`), user server calls, spy/debug hooks.
- Integration role: Core fallback for unhandled window messages in user32; bridges IME composition results into `WM_CHAR`/`WM_IME_CHAR`.
- Risks: IME multi-byte/lead-byte handling in ANSI path is delicate; wrong forwarding can duplicate/drop characters; rejects foreign-process windows with error logging.
- Study notes: If investigating text input bugs, compare A/W composition paths and default IME window presence condition.

## `sources/gaming/wine/dlls/user32/desktop.c`
- Purpose: Desktop window procedures plus wallpaper/pattern painting and wallpaper update plumbing.
- Important symbols/config: globals `hbrushPattern`, `hbitmapWallPaper`, `bitmapSize`, `fTileWallPaper`; `PaintDesktop`, `update_wallpaper`, `SetDeskWallpaper`, `DESKTOP_LoadBitmap`, `init_wallpaper`.
- Dependencies: GDI bitmap/brush APIs, profile/system parameters (`GetProfileIntA`, `SystemParametersInfoA`), desktop window/server message call.
- Integration role: Provides visual desktop background behavior and desktop wndproc dispatch split between kernel-side desktop proc and default proc.
- Risks: Global mutable state (pattern/bitmap) with no explicit synchronization; file loading fallback to Windows directory may mask path issues; painting assumes bitmap format compatibility.
- Study notes: For rendering issues, inspect tiling/centering branch and when pattern paint is suppressed by wallpaper coverage.

## `sources/gaming/wine/dlls/user32/dialog.c`
- Purpose: Dialog creation/parsing/event-loop and classic dialog helper APIs (`IsDialogMessage`, `GetDlgItem*`, `DlgDirList*`, etc.).
- Important symbols/config: template parsers `DIALOG_ParseTemplate32`/`DIALOG_GetControl32`; builder `DIALOG_CreateIndirect`; modal loop `DIALOG_DoDialogBox`; termination `EndDialog`; navigation helpers `GetNextDlgTabItem`, `GetNextDlgGroupItem`, accelerator handling; directory-list helpers.
- Dependencies: Relies on `defdlg.c` (`DIALOG_get_info`), Win32 window/control creation APIs, font/monitor metrics, message dispatch/filtering, NtUser helpers.
- Integration role: Main dialog subsystem implementation for both modeless and modal dialogs; maps resources/templates into runtime window/control trees and Win32-compatible keyboard behavior.
- Risks: Complex template parsing and ANSI/Wide conversions are error-prone; modal owner disable/restore path can deadlock UX if broken; navigation logic has many Windows-compat edge cases and undocumented behaviors.
- Study notes: Best entry points for debugging are `DIALOG_CreateIndirect` (creation/layout), `IsDialogMessageW` (keyboard routing), and `EndDialog` (teardown/owner re-enable).

