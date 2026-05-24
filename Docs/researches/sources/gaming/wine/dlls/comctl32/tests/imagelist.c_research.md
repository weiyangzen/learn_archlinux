# Research: sources/gaming/wine/dlls/comctl32/tests/imagelist.c

Source group: `group-018534-c479b41e29d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/comctl32/tests/imagelist.c`

- **Purpose:** Exhaustive Wine conformance/regression tests for `comctl32` image list behavior across classic API (`HIMAGELIST` functions), COM interfaces (`IImageList`, `IImageList2`), serialization, drawing, alpha handling, and v5/v6 compatibility.
- **Important symbols/configuration:** `ILHEAD` (on-disk imagelist header layout), dynamic function pointers loaded in `init_functions()`, `is_v6_test()` switch, bitmap/icon test patterns (`icon_bits`, `bitmap_bits`), alpha helpers (`get_premultiplied_argb()`, `get_alpha_blended()`), custom `memstream` `IStream` wrapper validating `ImageList_Write/Read`.
- **Dependencies:** Win32 GDI/User (`CreateBitmap`, `GetDIBits`, `CreateDIBSection`, `GetPixel`), COM/OLE stream APIs, `shell32` (`SHGetImageList` via ordinal 727), Wine test harness macros (`ok`, `todo_wine`, `broken`, `win_skip`), and `v6util.h` activation context helpers.
- **Integration role:** Defines expected external behavior for Wine’s imagelist implementation, including edge-case/native quirks (invalid indexes, growth rules, mask/color table handling, interop between v5/v6 binaries, downlevel write format), so downstream controls depending on imagelists stay Windows-compatible.
- **Risks/fragility:** Heavy reliance on native quirks and version-dependent branches; environment-sensitive tests (shell image list availability, metrics, interactive rendering); hardcoded ordinals and system DLL path assumptions; large-grow behavior intentionally gated due to known v6 hang.
- **Study notes:** Follow `check_iml_data()` for serialization invariants, `test_alpha()` for v5 vs v6 semantic differences, and `test_ImageList_DrawIndirect()` for pixel-accurate rendering contracts (`ILD_*`, `ILS_*`, ROP, grayscale, preserve-alpha).

## FILE: `sources/gaming/wine/dlls/comctl32/tests/ipaddress.c`

- **Purpose:** Validates core behavior of the IP address common control (`WC_IPADDRESS`): text representation, focus behavior, and clearing/reset behavior.
- **Important symbols/configuration:** `create_ipaddress_control()`, `test_child_enum_proc()` (maps child edit fields by content index), tests for `IPM_SETADDRESS`, `IPM_SETFOCUS`, `IPM_CLEARADDRESS`, and `WM_SETFOCUS` forwarding semantics.
- **Dependencies:** `commctrl.h` IP control messages/macros (`MAKEIPADDRESS`, `IPM_*`), child edit control messages (`EM_SETSEL`, `EM_GETSEL`), Wine harness + `v6util.h` for repeating tests under v6 activation.
- **Integration role:** Protects expected control-level UX behavior that dialogs/network config UIs depend on, especially field selection/focus and canonical string formatting.
- **Risks/fragility:** Child enumeration depends on internal field text-to-index behavior; assumptions about exactly four child edits; focus/selection assertions can be timing-sensitive across implementations.
- **Study notes:** The key compatibility contract is that control-level focus targets/selects the first field, and clear resets both composite text (`0.0.0.0`) and each child field content.

## FILE: `sources/gaming/wine/dlls/comctl32/tests/listbox.c`

- **Purpose:** Large behavioral suite for listbox control semantics: selection models, owner-draw paths, message/event ordering, sizing/scrolling, item storage/data APIs, keyboard search, and directory-list helper behavior.
- **Important symbols/configuration:** Message-sequence harness (`sequences`, `msg.h`, `listbox_wnd_proc`, win-event hook), scenario runner (`run_test()` with `listbox_test` expected state matrices), parent proc checks for `WM_MEASUREITEM/WM_COMPAREITEM/WM_DRAWITEM`, and extensive API-specific tests (`LB_DIR`, `DlgDirListA`, `DlgDirSelectExA`, `LB_SETCOUNT`, `LB_INITSTORAGE`, `LB_FINDSTRING`, etc.).
- **Dependencies:** Win32 windowing/messages, GDI metrics, scroll APIs, filesystem APIs (temp dirs/files, drive listing), locale-sensitive sorting (`LB_SETLOCALE`), Wine test infrastructure (`todo_wine`, sequence assertions), v6 activation (`load_v6_module`).
- **Integration role:** Acts as compatibility oracle for Wine listbox internals and common-dialog interactions, including subtle style-dependent behavior (`LBS_NODATA`, `LBS_OWNERDRAW*`, `LBS_EXTENDEDSEL`, `LBS_MULTIPLESEL`, `LBS_NOSEL`).
- **Risks/fragility:** Environment-dependent directory/drive tests, locale/collation sensitivity, timing sensitivity (`Sleep(2100)` keypress search reset), and many native-quirk expectations (`todo_wine`, legacy-version branches).
- **Study notes:** Start with `create_listbox()` + `run_test()` for core selection-state model, then `test_listbox_LB_DIR()`/`test_listbox_dlgdir()` for file-dialog semantics, and `test_WM_MEASUREITEM()` for owner-draw notification order/contracts.

