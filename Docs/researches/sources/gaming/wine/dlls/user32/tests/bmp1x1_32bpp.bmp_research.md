# Research: sources/gaming/wine/dlls/user32/tests/bmp1x1_32bpp.bmp

Source group: `group-019553-89f5665b7b20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/tests/Makefile.in`
- **Purpose:** Build definition for the `user32` Wine test DLL and its test sources.
- **Important symbols/configuration:**  
  - `TESTDLL = user32.dll` ties this suite to `user32` behavior validation.  
  - `IMPORTS = user32 gdi32 advapi32 hid imm32 setupapi` declares runtime DLL deps for test execution.  
  - `EXTRADLLFLAGS = -Wl,--subsystem,console:5.2` forces console subsystem targeting old Windows baseline behavior.  
  - `SOURCES` enumerates all test modules plus `resource.rc`, `testdll.c`, `testdll.spec`.
- **Dependencies:** Wine test framework + wide User/GDI/IME/setup APIs via imported DLLs.
- **Integration role:** Central manifest controlling what gets compiled/run in the user32 test binary.
- **Risks:** Adding/removing files here changes coverage silently; import list drift can mask missing symbol linkage issues.
- **Study notes:** Use this file first to map scope and prioritize which test C files define platform-compat expectations.

## `sources/gaming/wine/dlls/user32/tests/bmp1x1_32bpp.bmp`
- **Purpose:** Tiny fixture bitmap for tests needing deterministic image payload.
- **Important symbols/configuration:** Encodes a **1x1, 32bpp BMP** (header indicates minimal `BITMAPINFOHEADER` style payload).
- **Dependencies:** Consumed by tests that load raw bitmap assets (likely resource/clipboard/icon-related code paths).
- **Integration role:** Stable binary input to validate parsing/format handling independent of rendering complexity.
- **Risks:** Binary fixtures are opaque in diffs; accidental regeneration can change bytes while looking equivalent visually.
- **Study notes:** Keep checksum/hex snapshot when debugging regressions in bitmap handling.

## `sources/gaming/wine/dlls/user32/tests/broadcast.c`
- **Purpose:** Verifies `BroadcastSystemMessage*` and `BroadcastSystemMessageEx*` parameter validation and sync/async semantics.
- **Important symbols/configuration:**  
  - Function pointer typedefs `PBROADCAST`, `PBROADCASTEX`.  
  - `hevent` + `main_window_procA(WM_NULL)` provide timing/synchronization probe.  
  - `test_parameters()` and `test_parametersEx()` assert behavior for flags like `BSF_QUERY`, `BSF_POSTMESSAGE`, `BSF_SENDNOTIFYMESSAGE`, `BROADCAST_QUERY_DENY`.
- **Dependencies:** `user32` messaging APIs, wait/event primitives from `kernel32`, Wine `ok()/trace()/win_skip()`.
- **Integration role:** Guards compatibility for broadcast message delivery contracts and error codes.
- **Risks:** Timing-sensitive checks (`WaitForSingleObject`, `PulseEvent`) can be flaky across schedulers; some TODO blocks are disabled (`if (0)`) so hang-flag coverage is incomplete.
- **Study notes:** Focus on same-process sync-vs-async distinctions and `GetLastError` expectations; these are easy to regress in message dispatch refactors.

## `sources/gaming/wine/dlls/user32/tests/class.c`
- **Purpose:** Large conformance suite for window class registration, lookup, instance scoping, built-in classes, wndproc behavior, activation-context class versioning, and related edge cases.
- **Important symbols/configuration:**  
  - Architecture-specific manifest string (`ARCH`) for comctl32 activation tests.  
  - Core helpers: `check_class`, `check_instance`, `check_thread_instance`, `check_class_info_a`, `check_atom_name_a`, `check_class_name_a`.  
  - Major test blocks: `ClassTest`, `test_instances`, `test_builtinproc`, `test_ntdll_wndprocs`, `test_wndproc_forwards`, `test_comctl32_classes`, `test_actctx_classes`, `test_class_name`, `test_class_multithread`.
- **Dependencies:** Heavy `user32` surface + `ntdll` internals (`RtlRetrieveNtUserPfn`), activation context APIs, process/thread creation, comctl32 lazy-loading behavior.
- **Integration role:** Canonical spec-by-test for complex Windows class semantics (local/global class visibility, A/W proc transitions, atom naming, manifest-version redirection).
- **Risks:**  
  - Extremely broad and stateful; failures can cascade after class unregistering system classes (`BUTTON`).  
  - OS-version divergence guarded by `broken()/todo_wine` means interpretation requires platform context.  
  - Concurrency test is basic and may not expose rare races.
- **Study notes:** Treat as thematic clusters (instances, built-in procs, actctx, class name/atom rules) rather than linear reading; `test_actctx_classes()` contains many subtle name-resolution invariants.

## `sources/gaming/wine/dlls/user32/tests/clipboard.c`
- **Purpose:** Exhaustive clipboard behavior validation: ownership/open semantics, formats, delayed rendering, notifications, cross-thread/process behavior, and data-handle lifetime rules.
- **Important symbols/configuration:**  
  - Dynamic APIs: `pAddClipboardFormatListener`, `pRemoveClipboardFormatListener`, `pGetUpdatedClipboardFormats`.  
  - Robust open helpers `open_clipboard()` / `has_no_open_wnd()` with contention diagnostics.  
  - Major suites: `test_ClipboardOwner`, `test_RegisterClipboardFormatA`, `test_synthesized`, `test_messages`, `test_data_handles`, `test_GetUpdatedClipboardFormats`, `test_string_data`.
- **Dependencies:** `user32`, `gdi32`, global memory APIs, child-process test execution (`CreateProcessA`) for inter-process assertions.
- **Integration role:** High-value regression net for clipboard interoperability and Windows-compatible object ownership transfer rules.
- **Risks:**  
  - Timing and environment sensitivity (clipboard contention, external clipboard managers, desktop state).  
  - Many platform-conditioned expectations (`broken`, Win11-specific error code allowances).  
  - GDI/object lifetime checks can vary with OS cleanup behavior.
- **Study notes:** Distinguish “clipboard open” state vs “clipboard owner” state; many assertions intentionally probe that boundary. Cross-process sections are especially important for handle materialization rules (moveable/fixed conversions).

## `sources/gaming/wine/dlls/user32/tests/combo.c`
- **Purpose:** Tests combobox UI/control semantics: geometry, font/item-height behavior, selection notifications, focus/edit selection, listbox styles/sizing, owner-draw measure flow, and ctlcolor forwarding.
- **Important symbols/configuration:**  
  - `build_combo()` factory and macros `expect_eq`, `expect_rect`.  
  - Parent/edit subclass procs (`parent_wnd_proc`, `combobox_subclass_proc`, `test_window_proc`) used to capture notifications/messages.  
  - Key suites: `test_setitemheight`, `test_setfont`, `test_CBN_SELCHANGE`, `test_WM_LBUTTONDOWN`, `test_changesize`, `test_editselection(_focus)`, `test_listbox_styles`, `test_listbox_size`, `test_combo_ctlcolor`, `test_combo_setfont`, `test_combo_measureitem`.
- **Dependencies:** `user32` control/window messaging, GDI font metrics, combobox/listbox internals via `COMBOBOXINFO`.
- **Integration role:** Defines expected behavior for combobox UX interactions and message contracts across styles (`CBS_SIMPLE`, `CBS_DROPDOWN`, `CBS_DROPDOWNLIST`, owner-draw variants).
- **Risks:** Pixel/metric assumptions and font availability (`Marlett`) can cause environment-specific failures; several `todo_wine` markers indicate known divergence.
- **Study notes:** Keep style-dependent behavior tables while reading; many assertions differ only by combo style and focus path.

