# Research: sources/gaming/wine/dlls/user32/icontitle.c

Source group: `group-019543-4d98f7c340f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/user32/edit.c`
- **Purpose:** Full USER32 Edit control implementation (single-line + multiline), including text storage, layout/wrapping, selection/caret, painting, scrolling, clipboard, undo, IME, and ANSI/Unicode message behavior.
- **Important symbols/configuration:**
  - `EDITSTATE` is the core state machine (buffer handles, style flags, selection, undo, line defs, IME, Uniscribe caches).
  - `LINEDEF` + `LINE_END` model multiline logical/visual lines and wrap/CRLF/soft-break endings.
  - Internal flags (`EF_*`) drive focus/update/scroll tracking/wrap and dialog mode behavior.
  - Key constants: `BUFLIMIT_INITIAL`, `GROWLENGTH`, `HSCROLL_FRACTION`.
  - Main dispatcher: `EditWndProc_common()` with extensive `EM_*` and `WM_*` handling.
- **Dependencies:**
  - Heavy USER/GDI/IMM/Uniscribe usage (`NtUser*`, `ScriptStringAnalyse`, `ScriptBreak`, `Imm*`, `TabbedTextOutW`, scroll APIs).
  - ANSI/Unicode conversion paths (`WideCharToMultiByte`, `MultiByteToWideChar`) and DBCS handling.
- **Integration role:** Central compatibility layer for Windows edit semantics in Wine; many parent notifications (`EN_*`, `WM_COMMAND`) and combo-box coupling (`es->hwndListBox`) make it foundational for dialog/forms behavior.
- **Risks/edge cases:**
  - Large, stateful, lock-based buffer lifetime (`EDIT_LockBuffer`/`UnlockBuffer`) is error-prone for reentrancy and ownership (`hlocapp`).
  - Complex wrap recalculation (`EDIT_BuildLineDefs_ML`) and mixed metrics paths can cause subtle rendering/caret bugs.
  - Partially implemented areas (TODOs: alignment notifications, `ES_OEMCONVERT`, soft breaks) and multiple FIXME paths.
  - ANSI/Unicode hook paths and DBCS lead-byte state can desync under unusual input sequences.
- **Study notes:**
  - Trace core mutation flow: `WM_CHAR`/paste -> `EDIT_EM_ReplaceSel` -> line rebuild/invalidate/scroll/update notifications.
  - Compare single-line vs multiline code paths for caret/scroll semantics.
  - Review notification ordering (`EN_UPDATE`, `EN_CHANGE`) and Win-version compatibility logic (`get_app_version()`).

---

### `sources/gaming/wine/dlls/user32/exticon.c`
- **Purpose:** Implements icon extraction APIs (`PrivateExtractIcons*`, `PrivateExtractIconEx*`) for `.ico`, NE, and PE resources.
- **Important symbols/configuration:**
  - On-disk icon/NE structs (`icoICONDIR`, `icoICONDIRENTRY`, `NE_TYPEINFO`, `NE_NAMEINFO`) are `#pragma pack(1)`.
  - Core engine: `ICO_ExtractIconExW()` (file mapping, format detection, group/icon lookup, creation via `CreateIconFromResourceEx`).
  - Resource traversal helpers: `find_entry_by_id()`, `find_entry_default()`, `USER32_GetResourceTable()`.
- **Dependencies:**
  - PE resource helpers (`RtlImageDirectoryEntryToData`, `RtlImageRvaToVa`, `RtlImageNtHeader`), file mapping APIs, icon helper APIs (`LookupIconIdFromDirectoryEx`).
  - ANSI wrappers convert filenames only.
- **Integration role:** USER32-facing extraction entrypoint used by shell/app code needing indexed or size-specific icons from binaries/resources.
- **Risks/edge cases:**
  - Mixed legacy format handling (ICO/NE/PE) with many pointer/size calculations; malformed files can trigger tricky boundary issues.
  - Some behavior is explicitly approximate vs native (negative index semantics noted; FIXME for 16-bit/cursor/ani-cursor/bitmap support).
  - Uses packed structs and mapped memory casting heavily.
- **Study notes:**
  - Follow extraction in two phases: resolve icon IDs from group resources, then resolve actual icon blobs.
  - Check dual-size mode (`HIWORD(sizeX/sizeY)`) handling; index increments are easy to misread.

---

### `sources/gaming/wine/dlls/user32/hook.c`
- **Purpose:** USER32 hook plumbing for Windows hooks and WinEvent hooks, including A/W callback conversion and server callback bridging.
- **Important symbols/configuration:**
  - `set_windows_hook()` backs `SetWindowsHookExA/W`.
  - Callback adapters: `call_hook_AtoW()`, `call_hook_WtoA()`, `call_hook_proc()`.
  - Cross-process callback entrypoints: `User32CallWindowsHook()`, `User32CallWinEventHook()`.
  - Hook proc resolution for module-relative pointers: `get_hook_proc()`.
  - Undocumented API hook toggles: `RegisterUserApiHook()`, `UnregisterUserApiHook()`.
- **Dependencies:**
  - `NtUserSetWindowsHookEx`, `NtUserSetWinEventHook`, `NtCallbackReturn`, `unpack_message()`, module loader APIs.
  - i386 assembly wrapper (`HOOKPROC_wrapper`) for non-stdcall tolerance.
- **Integration role:** Critical interop layer between win32k/user server-delivered hook invocations and client-side hook DLL procedures with encoding conversion.
- **Risks/edge cases:**
  - Lifetime/module loading caveat: comment notes hook module may never be freed in some paths.
  - Complex marshaling for CBT/CALLWNDPROC/CALLWNDPROCRET payloads; alignment/size assumptions are sensitive.
  - Several hook families still unimplemented/partial per file header notes.
- **Study notes:**
  - Start from `User32CallWindowsHook()` to understand packed argument decoding and callback return mechanics.
  - Pay attention to `prev_unicode`/`next_unicode` conversions; behavior differs only for specific payload types.

---

### `sources/gaming/wine/dlls/user32/icontitle.c`
- **Purpose:** Implements the icon-title window class used for minimized/iconic window labels.
- **Important symbols/configuration:**
  - Global style state: `bMultiLineTitle`, `hIconTitleFont` (initialized on `WM_CREATE` from `SystemParametersInfo`).
  - Geometry and paint helpers: `ICONTITLE_SetTitlePos()`, `ICONTITLE_Paint()`.
  - Shared wndproc core: `IconTitleWndProc_common()`; A/W wrappers delegate selected messages only.
- **Dependencies:**
  - USER/GDI text metrics and drawing (`DrawTextW`, system metrics, brushes, font selection).
  - Owner-window coordination via `GW_OWNER`, activation forwarding, and non-client message forwarding.
- **Integration role:** Small but visible shell/window-management component for legacy/iconic UI behavior.
- **Risks/edge cases:**
  - Uses fixed 80-char title buffers; truncation behavior is implicit.
  - Global font state is process-wide and lazily initialized; no explicit teardown.
  - Limited message handling; most messages fall through to `DefWindowProcA/W`.
- **Study notes:**
  - Positioning is owner-relative then mapped to parent; verify this when debugging odd icon-label placement.
  - Active/inactive coloring differs for child vs top-level owners.

---

### `sources/gaming/wine/dlls/user32/input.c`
- **Purpose:** USER32 input/keyboard/mouse API surface, mostly wrappers to `NtUser*`, plus device notification routing and many touch/gesture/pointer stubs.
- **Important symbols/configuration:**
  - Basic inject/wrappers: `keybd_event`, `mouse_event`, `GetCursorPos`, `GetCapture`, `GetFocus`, etc.
  - Keyboard translation/layout APIs (`VkKeyScan*`, `MapVirtualKey*`, `ToUnicode`, `ToAsciiEx`, `LoadKeyboardLayout*`).
  - Device notification registration: `RegisterDeviceNotificationW/A` with ANSI callback remapping helpers.
  - Raw input: `GetRawInputDeviceInfoA` has explicit `RIDI_DEVICENAME` char-count conversion path.
- **Dependencies:**
  - Heavy reliance on `NtUser*` syscalls and Setup/plugplay helpers (`I_ScRegisterDeviceNotification`).
  - Registry reads for layout metadata (`HKLM\...\Keyboard Layouts\...`).
- **Integration role:** Broad compatibility shim exposing classic Win32 input APIs while delegating core behavior to lower layers.
- **Risks/edge cases:**
  - Many APIs are stubs (`BlockInput`, touch/gesture/pointer families, unload layout) and may break modern app expectations.
  - `LoadKeyboardLayoutW` is marked semi-stub and may return fallback locale layout.
  - ANSI device-notification conversions allocate/copy variable payloads; uncommon `dbch_devicetype` paths are incomplete.
- **Study notes:**
  - Treat this file as “API façade + compatibility gaps” map; identify real behavior by checking whether each function calls `NtUser*` vs `FIXME stub`.
  - For keyboard bugs, compare `ToUnicode`/`VkKeyScan`/`MapVirtualKey` paths and current HKL assumptions.

