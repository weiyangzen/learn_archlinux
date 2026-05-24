# Research: sources/gaming/wine/dlls/user32/message.c

Source group: `group-019544-537a4ffdad11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/listbox.c`
- **Purpose:** Full USER32 listbox control implementation (storage, painting, scrolling, selection, keyboard/mouse input, combo-listbox behavior, message dispatch).
- **Important symbols/configuration:** `LB_DESCR`, `LB_ITEMDATA`, style helpers (`IS_OWNERDRAW`, `IS_MULTISELECT`, `HAS_STRINGS`), storage tuning (`LB_ARRAY_GRANULARITY`), redraw/timer flags (`LBS_DISPLAYCHANGED`, `LB_TIMER_ID`, `LB_SCROLL_TIMEOUT`), global `LISTBOX_Timer`.
- **Dependencies:** Heavy Win32 USER/GDI messaging (`SendMessageW`, `NtUser*`, `WM_*`, `LB_*`), owner-draw contracts (`WM_DRAWITEM`, `WM_MEASUREITEM`, `WM_COMPAREITEM`, `WM_DELETEITEM`), combo internals via `HEADCOMBO`.
- **Integration role:** Serves as the backend for standard listbox and combo dropdown list UI behavior, including accessibility events (`NtUserNotifyWinEvent`) and app notifications (`LBN_*`).
- **Risks:** Global static `LISTBOX_Timer` is process-wide, so timer direction state is not per-control; complex style combinations (`LBS_NODATA`, multi-select, owner-draw) make edge-case regressions likely; many paths rely on owner callbacks and can re-enter; legacy compatibility branches (`ISWIN31`) can diverge behavior.
- **Study notes:** Focus on message entrypoint `ListBoxWndProc_common`, then selection/caret flow (`LISTBOX_MoveCaret`, `LISTBOX_SetSelection`), geometry/scroll (`LISTBOX_GetItemRect`, `LISTBOX_SetTopItem`), and storage (`resize_storage`, `insert/remove_item_data`) to understand invariants.

## `sources/gaming/wine/dlls/user32/lstr.c`
- **Purpose:** USER32 ANSI/OEM string conversion helpers and legacy char-navigation exports.
- **Important symbols/configuration:** `CharToOem*`, `OemToChar*`; `CharNextExW`/`CharPrevExW` currently return `NULL`.
- **Dependencies:** NLS conversion APIs (`MultiByteToWideChar`, `WideCharToMultiByte`) and heap allocation.
- **Integration role:** Compatibility shim for older USER string APIs used by apps expecting ACP/OEM conversions.
- **Risks:** `CharToOemBuffA` / `OemToCharBuffA` return `TRUE` even if internal allocation fails (silent partial failure risk); unimplemented `CharNextExW`/`CharPrevExW` may break callers expecting behavior.
- **Study notes:** Verify callsites that depend on strict success/failure semantics; these wrappers are thin and mostly pass-through.

## `sources/gaming/wine/dlls/user32/mdi.c`
- **Purpose:** MDI client/frame/child behavior (activation, tiling/cascading, child tracking, frame menu augmentation, “More Windows...” dialog, accelerator routing).
- **Important symbols/configuration:** `MDICLIENTINFO`, `MDI_MOREWINDOWSLIMIT`, `MDIF_NEEDUPDATE`, key helpers (`MDI_ChildActivate`, `MDI_RefreshMenu`, `MDI_AugmentFrameMenu`, `DefFrameProc*`, `DefMDIChildProc*`).
- **Dependencies:** Core window/menu APIs, resource loading for dialog/menu strings, DPI-aware scroll handling (`CalcChildScroll`, `ScrollChildren`), internal USER helpers (`WIN_ListChildren`, `NtUserGetMDIClientInfo`).
- **Integration role:** Implements Win32 MDI semantics that higher-level frameworks/apps rely on for document window management and frame menu synchronization.
- **Risks:** Manual child-array realloc/copy is sensitive to lifetime/reentrancy; behavior depends on style/state coherence assumptions; notable suspicious loop in `MDI_GetChildByID` (`for (i = 0; ci->nActiveChildren; i++)`) appears missing `i < ...` bound.
- **Study notes:** Track the active/maximized split carefully (`hwndActiveChild` vs `hwndChildMaximized`); many bugs in MDI come from menu state and activation ordering.

## `sources/gaming/wine/dlls/user32/menu.c`
- **Purpose:** USER32 menu API layer: resource parsing, insert/modify/query helpers, ANSI/Wide thunking, popup menu window procs, accelerator translation hook.
- **Important symbols/configuration:** `MENU_ParseResource`, `MENUEX_ParseResource`, `MENU_mnu2mnuii`, `MENU_NormalizeMenuItemInfoStruct`, type/state masks (`MENUITEMINFO_TYPE_MASK`, `STATE_MASK`).
- **Dependencies:** `NtUserThunkedMenuItemInfo`/`NtUser*` menu syscalls, resource formats (`RT_MENU`), Win32 `MENUITEMINFO` contracts.
- **Integration role:** Front-door API compatibility layer between app-facing USER32 exports and kernel-side menu objects.
- **Risks:** Resource parsing trusts template layout/alignment; subtle old/new `MENUITEMINFO` normalization rules can break app compatibility; many APIs forward to lower layer so behavioral mismatches are hard to localize.
- **Study notes:** Good entry path is `InsertMenu*` → `MENU_mnu2mnuii` → `NtUserThunkedMenuItemInfo`; for loading issues, inspect `LoadMenuIndirectW` parse branches (version 0 vs 1).

## `sources/gaming/wine/dlls/user32/message.c`
- **Purpose:** Core messaging plumbing: send/post/dispatch wrappers, ANSI↔Unicode `wParam` mapping (especially `WM_CHAR`/DBCS), DDE message marshalling, broadcast messaging, timer/message queue utilities.
- **Important symbols/configuration:** `map_wparam_AtoW`, `map_wparam_WtoA`, per-thread `wm_char_mapping_data`, DDE pair table (`dde_pairs` + `dde_crst`), `dispatch_send_message`, `dispatch_message`.
- **Dependencies:** `NtUserMessageCall` family, thread info (`NtUserGetThreadInfo`), NLS conversion, global memory APIs for DDE payloads.
- **Integration role:** Critical compatibility layer enforcing Win32 message semantics across ANSI/Unicode boundaries and inter-thread/inter-process delivery.
- **Risks:** WM_CHAR lead/trail byte state machine is delicate; DDE pair bookkeeping can leak/mis-pair on edge failures; several security-related APIs (`ChangeWindowMessageFilter*`) are stubs returning success, which may mislead apps.
- **Study notes:** For input bugs, trace `Post/Send/Get/PeekMessageA` mapping path; for cross-proc DDE issues, follow `post_dde_message` + `unpack_dde_message` handle lifecycle.

## `sources/gaming/wine/dlls/user32/misc.c`
- **Purpose:** Grab-bag USER32 exports, mostly compatibility placeholders/stubs plus IME entry-table hookup and IME window proc forwarding.
- **Important symbols/configuration:** `IMM_INIT_MAGIC`, `imm_ime_wnd_proc`, `User32InitializeImmEntryTable`, `ImeWndProcA/W`, many stubbed exports (`RegisterShellHookWindow`, pointer/touch/power notifications, etc.).
- **Dependencies:** `imm32.dll` dynamic lookup (`__wine_ime_wnd_proc`), standard USER/GDI headers, `SetLastError`.
- **Integration role:** Keeps legacy/rare APIs exported so apps can link/run, while deferring real behavior where unimplemented.
- **Risks:** Numerous stubs return success-ish defaults (`TRUE`, dummy handles like `0xdeadbeef`) that can hide missing functionality; behavior may satisfy startup checks but fail at runtime feature use.
- **Study notes:** Treat this file as capability map: identify which exports are real vs stubbed before debugging higher-level feature failures (IME, touch, shell hooks, power notifications).

