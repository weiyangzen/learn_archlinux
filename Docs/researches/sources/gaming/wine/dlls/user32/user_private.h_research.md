# Research: sources/gaming/wine/dlls/user32/user_private.h

Source group: `group-019546-fdd094860db1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/user32/user32.spec`
- **Purpose:** Export map/ABI contract for `user32.dll` (names, ordinals, calling conventions, forwards/imports, and stubs).
- **Important symbols/config:** Heavy use of `stdcall ... NtUser...` mappings; many `stub`/`-noname` entries (notably modern pointer/touch/DPI/shell APIs in high ordinals); mixed named and ordinal-only exports; `-import` markers for imported helpers; varargs exports (`wsprintfA/W`).
- **Dependencies:** `NtUser*` syscall-facing entrypoints (via Wine’s user/win32u boundary), `NTDLL` forwards for default wndproc/dialog proc, and internal USER32 implementations.
- **Integration role:** Defines what apps/loaders can resolve, and which implementation function each export binds to.
- **Risks:** Large stub surface can break apps expecting newer USER32 behavior; ordinal compatibility mistakes are high impact; commented-out entries indicate intentionally unimplemented/reserved APIs.
- **Study notes:** Treat this file as ABI truth first, implementation truth second; cross-check unresolved app calls against stubbed ordinals here.

### `sources/gaming/wine/dlls/user32/user_main.c`
- **Purpose:** USER32 initialization/teardown plus kernel-callback handlers called from the NTUSER side.
- **Important symbols/config:** `kernel_callback_table[NtUserCallCount]` populated by `ALL_USER32_CALLBACKS`; `process_attach()` installs callback table into `PEB->KernelCallbackTable`; `DllMain` loads `imm32.dll`; `thread_detach()` notifies NTUSER and frees per-thread WM_CHAR mapping data.
- **Dependencies:** `NtCallbackReturn`, `NtUser*` no-param/message calls, IME (`ImmProcessKey`, `ImmTranslateMessage`), drag-drop/DDE/clipboard helpers from other USER32 modules, `user_api` hook vtable, `wineboot.exe` launch in `ExitWindowsEx`.
- **Integration role:** Main bridge for kernel->user callback execution and process/thread lifecycle glue.
- **Risks:** Multiple exported APIs still stubs (`LockWorkStation`, shutdown block reason APIs, `RegisterServicesProcess`); callback handlers depend on strict packed struct layouts/sizes.
- **Study notes:** Good entrypoint for understanding callback flow and where USER32 delegates to other subsystems.

### `sources/gaming/wine/dlls/user32/user_private.h`
- **Purpose:** Internal shared header for USER32 modules (cross-file contracts, helper macros, internal structs/prototypes).
- **Important symbols/config:** `wm_char_mapping_data`; private helper prototypes for DDE, clipboard synthesis, drag-drop, winproc translation, class-name/version handling, builtin control draw hooks; packed cursor/icon directory structs; `user_api` hook pointer.
- **Dependencies:** Core Win32 headers plus `ntuser.h`; consumed across `user_main.c`, `win.c`, `winproc.c`, `winstation.c`, etc.
- **Integration role:** Defines internal API surface and data contracts between USER32 translation, window, clipboard, and callback layers.
- **Risks:** Header/API drift can silently break module interactions; packed binary structs are layout-sensitive.
- **Study notes:** Read this first when tracing cross-module calls; it maps where “private” behavior actually lives.

### `sources/gaming/wine/dlls/user32/win.c`
- **Purpose:** Core window-management API implementations (`CreateWindowEx*`, find/get/set window attributes/text, enumeration helpers, cascade/tile, layered updates, etc.).
- **Important symbols/config:** `WIN_CreateWindowEx` (MDI-specific style/param rewriting), `enum_windows()` + `NtUserBuildHwndList`, ANSI/Unicode entrypoints, 32/64-bit `Get/SetWindowLong*` behavior, dialog-proc special handling (`DWLP_DLGPROC`), DPI-aware geometry calls.
- **Dependencies:** Extensive `NtUser*` calls, `wow_handlers`, class helpers (`init_class_name`, `get_class_version`), GDI/window metrics, thread DPI context APIs.
- **Integration role:** Main USER32 façade over NTUSER stateful operations and compatibility shims.
- **Risks:** Partial/stubbed behavior (`AnimateWindow` partial, `IsWindowArranged` stub, composition/affinity stubs); semantics can diverge from Windows in edge cases (cross-process text, cascade/tile rules).
- **Study notes:** High-value file for behavior debugging; many subtle compatibility choices live here, especially around MDI and text retrieval.

### `sources/gaming/wine/dlls/user32/winhelp.c`
- **Purpose:** Legacy `WinHelpA/W` implementation using Wine-specific IPC protocol.
- **Important symbols/config:** `WINHELP` packed payload, `WINHELP_MAGIC`, command-based payload sizing, `WM_COPYDATA` transport; attempts to launch `winhlp32.exe -x` if help window not found.
- **Dependencies:** `FindWindowA`, `WinExec`, `SendMessageA(WM_COPYDATA)`, ANSI/Wide conversions.
- **Integration role:** Compatibility shim for apps calling WinHelp APIs without reproducing exact native WinHelp transport.
- **Risks:** Explicitly non-native protocol; may fail with native winhelp binaries/expectations; trusts command-specific `dwData` layouts.
- **Study notes:** Useful for legacy app triage; behavior is intentionally pragmatic rather than fully Windows-faithful.

### `sources/gaming/wine/dlls/user32/winproc.c`
- **Purpose:** Window-procedure dispatch/marshalling layer, especially ANSI<->Unicode translation and callback routing.
- **Important symbols/config:** `WINPROC_CallProcAtoW` / `WINPROC_CallProcWtoA` per-message translators; `dispatch_win_proc_params()` chooses direct vs translated vs WOW16 path; i386 assembly wrappers for calling-convention/register safety; `unpack_message()` for packed win32u messages; `winproc_init()` client proc table init.
- **Dependencies:** `NtUserMessageCall`, `NtCallbackReturn`, `RtlInitializeNtUserPfn`/`NtUserInitializeClientPfnArrays`, `wow_handlers`, DPI context switching, debug spy/relay hooks.
- **Integration role:** Central compatibility core for message delivery correctness across ANSI/Unicode, 16/32-bit, and kernel/user boundaries.
- **Risks:** Complex translation matrix; some fixed-size buffers (`512`) and FIXME paths; message coverage gaps can cause subtle app breakage.
- **Study notes:** If message behavior differs by A/W window class or WOW path, this is the primary file to inspect.

### `sources/gaming/wine/dlls/user32/winstation.c`
- **Purpose:** Window-station/desktop object APIs (`Create/Open/Enum*`, user object info/security wrappers).
- **Important symbols/config:** Session object directory resolution (`\Sessions\<id>\Windows\WindowStations`), default winstation naming via process token auth ID (`InitOnce`), A/W thunk wrappers, `open_winstation_desktop()`.
- **Dependencies:** `NtUserCreate/OpenWindowStation`, `NtUserCreate/OpenDesktop`, `NtUserBuildNameList`, `NtUserGet/SetObjectInformation`, NT object APIs (`OBJECT_ATTRIBUTES`, `UNICODE_STRING`), token/query APIs.
- **Integration role:** USER object namespace/access façade used by desktop/session-related app behavior.
- **Risks:** Security APIs are mostly stubbed/simplified (`GetUserObjectSecurity`, `SetUserObjectSecurity`); some behavior is Wine-specific (`DF_WINE_*` validation paths).
- **Study notes:** Good reference for how Wine maps Win32 station/desktop semantics onto NT object namespace per session.

### `sources/gaming/wine/dlls/user32/wsprintf.c`
- **Purpose:** USER32 implementations of `wsprintf*`/`wvsprintf*` and internal formatting engine.
- **Important symbols/config:** Parser flags (`WPRINTF_*`), type enum (`WPR_*`), per-A/W parse differences (`c/C/s/S`), custom integer/pointer formatting including `I64`/`I`.
- **Dependencies:** Win32 charset conversion APIs (`WideCharToMultiByte`, `MultiByteToWideChar`, `IsDBCSLeadByte`) and USER32 exports.
- **Integration role:** Provides legacy formatting APIs expected by old applications without pulling full CRT `printf` semantics.
- **Risks:** Fixed 1024-character cap in public APIs; limited specifier support; legacy behavior and truncation semantics can surprise callers.
- **Study notes:** Validate format compatibility assumptions; parser intentionally supports a constrained subset, not full modern `printf`.

