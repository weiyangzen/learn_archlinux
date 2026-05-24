# Research: sources/gaming/wine/dlls/comctl32/tests/listview.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/comctl32/tests/listview.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/comctl32/tests/listview.c/chunk-586a758395e2-00001-of-00002_research.md` |
| 2 | 262144-277484 | `Docs/researches/chunks/sources/gaming/wine/dlls/comctl32/tests/listview.c/chunk-586a758395e2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-586a758395e2-00001-of-00002`

## `sources/gaming/wine/dlls/comctl32/tests/listview.c` (chunk 1/2, bytes 0-262144)

### Purpose
This file is a large Wine conformance test suite for `SysListView32` (`comctl32`) behavior. It verifies message ordering, notification payloads, style interactions, drawing semantics, selection/focus rules, owner-data behavior, edit-label lifecycle, hit-testing, geometry calculations, and version-specific quirks against native Windows behavior.

### Important symbols and configuration
- Core harness/state:
  - `sequences[NUM_MSG_SEQUENCES]` + many `static const struct message ..._seq[]` define expected message traces.
  - Global toggles affect parent behavior: `blockEdit`, `g_block_hover`, `notifyFormat`, `g_disp_A_to_W`, `g_focus_test_LVN_DELETEITEM`, `g_WM_KILLFOCUS_on_LVN_ENDLABELEDIT`.
  - Captured notification structs: `g_nmlistview`, `g_nmlistview_changing`, `g_itema`, `g_editbox_disp_info`.
- Dynamic imports:
  - `pImageList_Create/Destroy/Add`, `p_TrackMouseEvent` via `GetProcAddress`.
- Window procedures/subclassing:
  - `parent_wnd_proc`, `listview_subclass_proc`, `header_subclass_proc`, `editbox_subclass_proc`.
  - Central to logging and mutating notification flow (including ANSI/Unicode format forcing and synthetic behaviors for tests).

### Dependencies
- Win32/Comctl headers: `windows.h`, `commctrl.h`, `objbase.h`.
- Wine test infrastructure: `wine/test.h`, plus local `v6util.h` and `msg.h` for sequence logging/assertion.
- Uses many Win32 APIs that are timing/focus sensitive (`SetForegroundWindow`, cursor movement, message pump flushing).

### Integration role
- This is a compatibility contract for Wine’s listview implementation.
- Encodes expected differences across versions/architectures (`todo_wine`, `broken(...)`, optional messages).
- Likely run under Wine test automation; failures indicate behavioral regressions in `comctl32/listview.c` implementation or message routing.

### Risks / fragility
- Heavy global mutable state between tests; ordering/reset mistakes can leak state.
- UI-focus and foreground-dependent tests (`hover`, one-click activation) are inherently flaky in CI/headless contexts.
- Timing/message-queue sensitivity (`flush_events`) can cause intermittent failures.
- Many tests intentionally depend on legacy quirks (NT4/Win98/Vista/v5-v6), making refactors easy to break.

### Study notes
- Test families in this chunk include: create/header lifecycle, redraw/erase semantics, custom draw stages, item/column operations, owner-data edge cases, selection logic, sorting/find APIs, geometry (`GETITEMRECT`, `GETSUBITEMRECT`, `APPROXIMATEVIEWRECT`), edit label flow, callback mask/state image behavior.
- Chunk ends mid-function (`test_LVM_GETCOUNTPERPAGE`), so final assertions/cleanup and the file’s test entrypoint are not visible yet.

### Chunk 2: `chunk-586a758395e2-00002-of-00002`

## `sources/gaming/wine/dlls/comctl32/tests/listview.c` (chunk `00002-of-00002`)

- **Purpose:** This chunk defines late-stage ListView behavior tests and the `START_TEST(listview)` driver that runs a broad regression suite against `comctl32` ListView behavior (default and v6 module contexts).
- **Scope in this chunk:** State-change notifications, selected-column APIs, next-item traversal APIs, background image ownership semantics, hot cursor retrieval, WM_PAINT/message-sequence edge cases, and final test orchestration.

### Important symbols and configuration

- `test_item_state_change()`
  - Verifies `LVM_SETITEMSTATE` and `LVM_SETITEMA` notification payloads via global `g_nmlistview`.
  - Checks `uNewState`, `uOldState`, and `uChanged` correctness across `LVS_ICON/LIST/REPORT/SMALLICON`.
- `test_selected_column()`
  - Exercises `LVM_GETSELECTEDCOLUMN` / `LVM_SETSELECTEDCOLUMN`, including unusual values (`-100`, `100`, `-1`).
- `test_LVM_GETNEXTITEMINDEX()`
  - Validates `LVM_GETNEXTITEMINDEX` iteration contract with `LVITEMINDEX` mutation behavior.
- `test_LVM_SETBKIMAGE(BOOL is_v6)`
  - Uses `LVBKIMAGEA` + `HBITMAP`; checks return values and bitmap lifetime effects (`GetObjectA` success/failure) when setting/replacing/clearing background images.
  - Contains `todo_wine` branches for non-v6 divergence.
- `test_LVM_GETNEXTITEM()`, `test_LVM_GETHOTCURSOR()`
  - Basic message-level correctness checks.
- `header_subclass_wmpaint_proc()` / `listview_subclass_wmpaint_proc()` + `test_WM_PAINT()`
  - Subclass hooks capture message sequences and validate paint/erase behavior when header `WM_PAINT` returns without validating update regions.
- `START_TEST(listview)`
  - Initializes hooks/context, runs large v5 test set, conditionally loads v6 and reruns version-specific set, then cleanup (`uninit_winevent_hook`, `unload_v6_module`, `DestroyWindow`).

### Dependencies and integration role

- **External helpers/globals (from earlier file scope):** `create_listview_control`, `insert_item`, `flush_events`, `flush_sequences`, `ok_sequence`, `expect`, `init_functions`, event-hook setup/teardown, `load_v6_module`.
- **Win32/COMCTL32 APIs:** `SendMessageA`, ListView message constants (`LVM_*`, `LVNI_*`, `LVIS_*`, `LVIF_*`), window subclassing APIs, GDI bitmap APIs, `CoInitialize/CoUninitialize`.
- **Test framework glue:** `ok`, `todo_wine`, `START_TEST`, message-sequence capture utilities.
- **Integration role:** Serves as compatibility contract coverage for Wine’s `comctl32` ListView implementation; especially important for subtle message semantics and version-dependent behavior.

### Risks and fragile points

- **Message-order brittleness:** WM_PAINT/sequence assertions can be sensitive to implementation timing differences.
- **Version skew:** Explicit v5 vs v6 branches (including `todo_wine`) indicate known divergence and potential false regressions if behavior changes upstream.
- **Resource ownership assumptions:** `test_LVM_SETBKIMAGE` asserts bitmap destruction/invalidity patterns; platform-specific ownership differences could break expectations.
- **Global-state coupling:** `g_nmlistview` and sequence buffers require strict reset discipline; leaks between tests could cause flaky outcomes.

### Study notes

- Track ListView state-change semantics by comparing `LVM_SETITEMSTATE` vs `LVM_SETITEMA` paths and their `LVN_ITEMCHANGED` fields.
- Pay attention to `START_TEST` ordering: many tests run in both classic and v6 contexts; this is central to compatibility intent.
- `todo_wine` markers identify behavior not yet matching expected Windows behavior and are useful entry points for implementation work.
