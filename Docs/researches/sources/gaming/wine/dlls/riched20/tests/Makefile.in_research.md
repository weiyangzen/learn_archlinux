# Research: sources/gaming/wine/dlls/riched20/tests/Makefile.in

Source group: `group-019378-11156dffcfb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/riched20/tests/Makefile.in`
- **Purpose**: Defines the `riched20` test module build inputs.
- **Important config/symbols**:
  - `TESTDLL = riched20.dll` ties tests to the rich edit DLL under test.
  - `IMPORTS = ole32 oleaut32 user32 gdi32` declares runtime Win32/COM dependencies.
  - `SOURCES = editor.c richole.c txtsrv.c` sets the test compilation units.
- **Integration role**: Build-system entrypoint wiring OLE/TOM/UI tests into Wine’s test runner for `riched20`.
- **Risks**: Dependency drift (missing import when tests expand), or source list omissions causing silently unbuilt tests.
- **Study notes**: Start here to map test coverage surface before diving into per-file behavior.

---

### FILE: `sources/gaming/wine/dlls/riched20/tests/richole.c`
- **Purpose**: Large conformance suite for `IRichEditOle`, TOM (`ITextDocument`, `ITextRange`, `ITextSelection`, `ITextFont`, `ITextPara`), OLE object insertion, clipboard, scrolling, undo/redo, and detached-object lifetime behavior.
- **Important symbols/configuration**:
  - Test helpers: `create_interfaces()`, `release_interfaces()`, `EXPECT_REF`, `CHECK_TYPEINFO`, range/selection check/reset macros.
  - Custom COM doubles:
    - `reolecb_obj` (`IRichEditOleCallback`) with expectation tracking (`expect_queryinsertobject` + `EXPECT_TODO_WINE`).
    - `testoleobj` implementing `IOleObject` + `IViewObject` for embedded object rendering/extent checks.
  - OLE object helpers: `fill_reobject_struct()`, `CHECK_REOBJECT_STRUCT`, `INSERT_REOBJECT`.
  - Many `todo_wine` assertions explicitly document known Wine-vs-native gaps.
- **Dependencies**: Win32 windowing/messages (`EM_*`, `WM_*`), OLE/COM (`ole2`, `richole`, `tom`, `textserv`), clipboard/file APIs, GDI drawing.
- **Integration role**: Primary behavioral contract testbed for rich edit COM/TOM semantics; catches regressions in interface identity, reference counting, object embedding, and text model edge cases.
- **Risks**:
  - Platform variance (notably 32/64-bit branches and locale/IME differences).
  - Timing/environment sensitivity (clipboard locking retries, message-pump ordering).
  - Extensive `todo_wine` zones can mask regressions if expected failures change.
- **Study notes**:
  - Read by feature clusters: interfaces/lifetime → text/range semantics → font/para → OLE insert/object retrieval → undo/clipboard.
  - Detached-object (`CO_E_RELEASED`) checks are a key correctness theme.

---

### FILE: `sources/gaming/wine/dlls/riched20/tests/txtsrv.c`
- **Purpose**: Conformance tests for **windowless** RichEdit `ITextServices` with a custom `ITextHost` implementation.
- **Important symbols/configuration**:
  - `ITextHostTestImpl`: host stub controlling client rect, char format, scroll flags, property bits, and notification capture.
  - x86 calling-convention bridge:
    - `setup_thiscall_wrappers()` builds runtime thunks to adapt `thiscall`/`stdcall` vtables.
    - `TXTSERV_VTABLE` macro abstracts platform calling convention path.
  - Core entrypoints under test: `CreateTextServices`, `TxSendMessage`, `TxDraw`, `TxGetText`, `TxSetText`, `TxGetNaturalSize`, scroll APIs, notifications, in-place activation.
  - COM tests include IID validation and aggregation behavior (`unk_impl`).
- **Dependencies**: `riched20.dll` exports (`IID_ITextServices`, `IID_ITextHost`, `IID_ITextHost2`, `CreateTextServices`), Win32 UI/GDI, COM/OLE, TOM/RichEdit messaging.
- **Integration role**: Validates text services behavior independent of normal windowed control plumbing; ensures host-callback contract and message semantics match native.
- **Risks**:
  - Architecture-specific thunk code is brittle and easy to break on toolchain/ABI changes.
  - Many host callbacks intentionally return `E_NOTIMPL`; good for focused tests, but can hide interactions outside covered paths.
  - Notification expectations include `todo_wine`, indicating known parity gaps.
- **Study notes**:
  - Start with `init_texthost()` + `ITextHostImpl_*` to understand host/service contract.
  - Then follow tests in order: IDs/COM → text operations → draw/layout/scroll → notifications/selection/in-place activation behavior.

