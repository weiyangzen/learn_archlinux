# Research: sources/gaming/wine/dlls/oledlg/tests/Makefile.in

Source group: `group-019312-a1b7c15355fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/oledlg/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `oledlg` and builds a single test source (`main.c`).
- **Important configuration**:
  - `TESTDLL = oledlg.dll`: test target is tied to the `oledlg` DLL test harness.
  - `IMPORTS = oledlg ole32 user32`: links to OLE dialog code plus COM/UI dependencies.
  - `SOURCES = main.c`: only one test unit in this directory.
- **Dependencies/integration role**: Hooks this test into Wine’s DLL test infrastructure; ensures the `main.c` cases run as part of `oledlg` validation.
- **Risks/notes**:
  - Very narrow test surface (single source file), so coverage depends entirely on `main.c`.

### FILE: `sources/gaming/wine/dlls/oledlg/tests/main.c`
- **Purpose**: Behavioral test suite for `OleUIAddVerbMenuW`, validating return values and menu mutations under multiple object/menu conditions.
- **Important symbols and test scaffolding**:
  - Mock COM interfaces:
    - `IEnumOLEVERB` mock (`enumverbsvtbl`, `enumverbs_*`)
    - `IOleObject` mock (`oleobjectvtbl`, `oleobject_*`)
  - Control globals:
    - `g_enumpos`: controls/validates enumerator progression.
    - `g_enumverbsfail`: forces `IOleObject::EnumVerbs` failure path.
  - Entry point:
    - `test_OleUIAddVerbMenu()`, invoked by `START_TEST(main)`.
- **Key behaviors asserted**:
  - Invalid/NULL argument combinations return failure and clear output verb-menu handle.
  - No insertion when target menu/position conditions are unsuitable.
  - `EnumVerbs` failure inserts a disabled item (graceful fallback path).
  - No-object path inserts a grayed item with provided command ID.
  - Successful object path inserts string containing verb/usertype (localization-tolerant via substring check).
  - Repeated calls at same slot are idempotent-ish (menu count stable), and existing item state/text may be rewritten to expected disabled/default form.
- **Dependencies**:
  - Wine test framework: `wine/test.h` (`ok`, `START_TEST`).
  - OLE/COM + dialog headers: `initguid.h`, `oledlg.h`.
  - Win32 menu APIs: `CreatePopupMenu`, `InsertMenuItemW`, `GetMenuItemInfoW`, `SetMenuItemInfoW`, `GetMenuItemCount`, `DestroyMenu`, etc.
  - COM alloc helpers: `CoTaskMemAlloc`.
- **Integration role**:
  - Regression guard for Wine’s `oledlg` implementation against Windows-like `OleUIAddVerbMenuW` behavior, especially menu-state/ID insertion semantics and EnumVerbs error handling.
- **Risks and limitations**:
  - Mock `AddRef/Release` are non-realistic constants, so refcount/lifetime issues are not meaningfully tested.
  - Most `IOleObject` methods are hard-fail `ok(0)` stubs; test scope is intentionally narrow and may miss alternate internal call paths.
  - Enumerator asserts strict call shape (`count == 1`, `fetched == NULL`), which can make tests brittle if implementation call pattern changes while still being valid.
- **Study notes**:
  - This file is best read as a scenario matrix for `OleUIAddVerbMenuW`: inputs (`object`, `menu`, `pos`, `id`) -> expected return + menu item count/state/string.
  - Useful reference for emulating native fallback UX: disabled/grayed placeholder item behavior when verbs are unavailable.

