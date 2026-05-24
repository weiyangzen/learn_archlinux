# Research: sources/gaming/wine/dlls/user32/tests/cursoricon.c

Source group: `group-019554-1599889f07ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/tests/cursoricon.c`

**Purpose**
- Comprehensive conformance/regression suite for `user32` cursor/icon behavior: creation, loading, copying, drawing, destruction, animated cursor frames, and thread/process ownership rules.

**Important symbols / configuration**
- Packed on-disk structs for `.ico/.cur` and RIFF ANI (`CURSORICONFILEDIR*`, `ani_header`, `riff_cursor*`, `EMPTY_ICON32`).
- Optional API probes via function pointers: `pGetCursorInfo`, `pGetIconInfoExA/W`, `pGetCursorFrameInfo`.
- Large test drivers: `test_copy_image`, `test_LoadImage`, `test_CreateIconFromResource`, `test_GetCursorFrameInfo`, `test_DrawIcon*`, `test_SetCursor`, `test_ShowCursor`, `test_DestroyCursor`.
- Uses `todo_wine` / `broken(...)` for known Windows-version divergences.

**Dependencies**
- `user32`, `gdi32`, process/thread APIs, resource APIs, temp file I/O.
- Wine test harness (`ok`, `win_skip`, `winetest_push_context`, etc.).

**Integration role**
- Acts as executable behavioral spec for Wine’s cursor/icon code paths, including legacy quirks (Win9x/NT/XP/Vista and 64-bit oddities).

**Risks**
- Stateful globals and mutable static ANI templates can couple tests if ordering changes.
- Global cursor/show-count tests are sensitive to message queue/thread attachment behavior.
- File-name reuse (`icon.ico`, `test.bmp`, etc.) can collide in parallel/dirty environments.
- Many version-conditional expectations increase maintenance complexity.

**Study notes**
- Start with `START_TEST(cursoricon)` call order, then map helper-to-test flow.
- Focus first on: ANI structure construction, `CopyImage` matrix logic, and alpha/mask drawing assertions.

---

## `sources/gaming/wine/dlls/user32/tests/dce.c`

**Purpose**
- Verifies Device Context Entry behavior across `CS_OWNDC`, `CS_CLASSDC`, cache DCs, and `CS_PARENTDC`, including paint/clip/layout/destruction semantics.

**Important symbols / configuration**
- Core HWND fixtures: `hwnd_cache`, `hwnd_owndc`, `hwnd_classdc`, `hwnd_classdc2`, `hwnd_parent`, `hwnd_parentdc`.
- Key tests: `test_dc_attributes`, `test_dc_visrgn`, `test_begin_paint`, `test_scroll_window`, `test_dc_layout`, `test_destroyed_window`.
- Uses `DCX_NORESETATTRS`, `DCX_USESTYLE`, `DCX_INTERSECTRGN`, `DCX_EXCLUDERGN`, and `todo_wine/broken`.

**Dependencies**
- `user32` window/DC lifecycle and `gdi32` state APIs (`GetROP2`, `SetROP2`, clip regions, layout).
- Relies on real message/paint flow and window styles.

**Integration role**
- Guards subtle DC caching/reset rules that are easy to regress in Wine’s USER/GDI interaction layer.

**Risks**
- Highly stateful; failures can cascade if cleanup/order is altered.
- Region ownership/lifetime expectations differ by DC class and are easy to mis-implement.
- Platform differences around `SetLayout` and clip reset behavior require careful interpretation.

**Study notes**
- Read by DC type (cache vs own vs class vs parentdc) rather than function-by-function.
- Track “after `ReleaseDC`” semantics explicitly; that is where most distinctions are asserted.

---

## `sources/gaming/wine/dlls/user32/tests/dde.c`

**Purpose**
- End-to-end and unit-level validation of classic DDE (`WM_DDE_*`) and DDEML APIs, including transaction semantics, parameter validation, and ANSI/Unicode conversion behavior.

**Important symbols / configuration**
- Service/topic constants and command variants: `TEST_DDE_SERVICE`, `exec_cmdA/W/AW/WA`.
- Cross-process harness: `create_process`, child modes (`ddeml`, `msg`, `enda`, `endw`).
- Major callback/test surfaces:
  - Message DDE: `dde_server_wndproc`, `dde_msg_client_wndproc`, `test_msg_server/client`.
  - DDEML: `server_ddeml_callback`, `test_ddeml_server/client`.
  - A/W conversion matrix: `test_dde_aw_transaction`, `test_end_to_end_server/client`.
  - Utility API coverage: `test_DdeCreateDataHandle`, `test_DdeCreateStringHandle`, `test_FreeDDElParam`, `test_PackDDElParam`, `test_UnpackDDElParam`.
- Uses `default_timeout`, message pumping (`flush_events`), and many strict step counters (`msg_index`).

**Dependencies**
- `user32` messaging/atoms/global memory, `ddeml`/`dde` APIs, process creation, codepage conversion APIs.
- Locale/codepage sensitivity (ACP, CJK paths).

**Integration role**
- Defines expected interoperability between old WM_DDE protocol and DDEML wrapper behavior, including tricky acknowledgment and data-handle ownership rules.

**Risks**
- Timing-sensitive cross-process message sequencing can be flaky.
- ACP/CJK-dependent conversions create environment-sensitive expectations.
- Extensive `todo_wine`/version quirks mean some failures are compatibility gaps, not immediate regressions.

**Study notes**
- Follow the two protocol layers separately first (`WM_DDE_*` vs DDEML), then study A/W conversion matrix.
- Pay close attention to ownership/lifetime of packed `LPARAM` handles and `HDDEDATA` access/unaccess/free paths.

