# Research: sources/gaming/wine/dlls/comctl32/tests/taskdialog.c

Source group: `group-018537-fa939f3ceeef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/comctl32/tests/taskdialog.c`

- **Purpose**
  - Exercises `TaskDialogIndirect` / `TaskDialog` behavior in comctl32, especially callback notification order, default button/radio selection, navigation, timer/progress APIs, verification checkbox, and `WM_CLOSE` semantics.
- **Important symbols / configuration**
  - Dynamic imports: `pTaskDialogIndirect`, `pTaskDialog`.
  - Test harness model: `struct message_info` + `run_test_()` builds expected callback sequence with implicit `TDN_DIALOG_CONSTRUCTED` and `TDN_DESTROYED`.
  - Callback driver: `taskdialog_callback_proc()` logs notifications and posts scripted follow-up messages (e.g., `TDM_CLICK_BUTTON`, `TDM_CLICK_RADIO_BUTTON`, `TDM_NAVIGATE_PAGE`).
  - Constants: custom IDs (`ID_START_*`) include negative IDs (`-1`, `-2`) to probe edge behavior.
- **Dependencies**
  - Win32/Comctl messages (`TDM_*`, `TDN_*`, `WM_*`), `wine/test.h`, `msg.h` sequence utilities, `v6util.h` activation-context loader.
- **Integration role**
  - Defines executable behavior contracts for Wine’s task dialog implementation, including non-obvious Windows quirks (invalid IDs, callback return `S_FALSE`, command vs `WM_COMMAND` path differences).
- **Risks / fragile points**
  - Sequence assertions are timing/message-order sensitive; small implementation differences may break many tests.
  - Tests explicitly encode odd/bug-compatible behavior (e.g., navigation cbSize handling, nonexistent button notifications), so “cleanup” changes can regress compatibility.
- **Study notes**
  - `run_test_()` + scripted `message_info.send` is the core pattern; understanding that flow explains nearly all scenarios.
  - Key compatibility areas: default button fallback logic, radio-default with `TDF_NO_DEFAULT_RADIO_BUTTON`, and callback return-value effects.

---

## `sources/gaming/wine/dlls/comctl32/tests/toolbar.c`

- **Purpose**
  - Comprehensive regression suite for toolbar control behavior: button groups/hot item logic, bitmap/string pools, sizing/layout/recalc rules, styles/extended styles, notify forwarding/conversion, save/restore persistence, theming/painting behavior.
- **Important symbols / configuration**
  - Dynamic imports from `comctl32` and `uxtheme` (`CreateToolbarEx`, imagelist APIs, theme APIs).
  - Central parent dispatcher `parent_wnd_notify()` handles many notifications (`TBN_*`, `NM_CUSTOMDRAW`, `TBN_SAVE/RESTORE`, `TBN_GETBUTTONINFOA`), often mutating payloads to probe control behavior.
  - Large golden-data layout system: `tbsize_results[]` and `check_sizes()` validate exact rect geometry across many style combinations.
  - Recalc-vs-relayout probes: `prepare_recalc_test()`, `did_recalc()`, `restore_recalc_state()`.
- **Dependencies**
  - `resources.h` bitmap/string resources, `msg.h` sequence checker, `v6util.h` for v6 context, registry APIs for `TB_SAVERESTOREW`.
- **Integration role**
  - Acts as high-coverage spec for Wine toolbar internals and version-specific behavior (classic vs v6/themed); many tests codify historical Windows quirks.
- **Risks / fragile points**
  - Highly environment-sensitive: theming active/inactive, font metrics, painting pipeline, and message ordering.
  - Contains `todo_wine`/`broken()` expectations and alternate rect allowances, signaling known variance and implementation gaps.
  - Registry-writing save/restore test (`HKCU\Software\Wine\WineTest`) requires cleanup discipline.
- **Study notes**
  - Most valuable anchors: `test_sizes()`, `test_recalc()`, `test_add_bitmap()`, `test_save()`, `test_WM_NOTIFY()`.
  - Parent notification handler is effectively part of test logic; read it before individual test cases.

---

## `sources/gaming/wine/dlls/comctl32/tests/tooltips.c`

- **Purpose**
  - Verifies tooltip creation styles, tool add/get/set semantics, text retrieval (literal/resource/callback), custom draw, tracking mode positioning, subclass flag effects, margin handling, `TTN_SHOW`, and ANSI/Unicode structure-size validation.
- **Important symbols / configuration**
  - Parent proc handles `TTN_GETDISPINFOA` callback text injection and checks `TTN_SHOW` geometry change.
  - `test_customdraw()` iterates expected `CDRF_*` return behaviors and validates observed draw stages.
  - Extensive `TTTOOLINFOA/W` size and version coverage (`V1/V2/V3` interactions, especially W-path strictness).
  - Uses both A and W tooltip windows/messages to expose conversion/compatibility differences.
- **Dependencies**
  - `resources.h` (resource text IDs), `wine/test.h`, `msg.h` sequence machinery, `v6util.h` for v6 activation context.
- **Integration role**
  - Guards API-surface compatibility for tooltip tool metadata and notification behavior, including old-version quirks and text truncation differences between A/W paths.
- **Risks / fragile points**
  - Cursor-position/time-based tests (`TTM_SETDELAYTIME`, `SetCursorPos`, event flush loops) are timing-sensitive.
  - Behavior differs by control version (v5/v6) and by ANSI vs Unicode message path.
- **Study notes**
  - Focus first on `test_gettext()`, `test_ttm_gettoolinfo()`, `test_TTM_ADDTOOL()`, `test_customdraw()` for core semantics.
  - Long-text tests highlight a key compatibility asymmetry: ANSI path truncation around 80 chars vs wide behavior.

---

## `sources/gaming/wine/dlls/comctl32/tests/trackbar.c`

- **Purpose**
  - Validates trackbar message semantics: range/position/selection/page-line size/tics/thumb length/tooltips/unicode/buddy windows, plus event/message sequencing and repaint side effects.
- **Important symbols / configuration**
  - Default style baseline: `WS_VISIBLE | TBS_TOOLTIPS | TBS_ENABLESELRANGE | TBS_FIXEDLENGTH | TBS_AUTOTICKS`.
  - Sequence harness logs both parent and subclassed trackbar messages (`sequences[PARENT_SEQ_INDEX/TRACKBAR_SEQ_INDEX]`) and WinEvent hooks (`EVENT_OBJECT_*`).
  - Helper subclasses:
    - `trackbar_subclass_proc()` for message capture.
    - `trackbar_no_wmpaint_proc()` to test geometry updates with paint suppression.
- **Dependencies**
  - Win32 common controls + accessibility WinEvent APIs, `msg.h`, `v6util.h`, `wine/test.h`.
- **Integration role**
  - Encodes expected observable behavior for Wine trackbar implementation, including accessibility event emission and when visual thumb geometry updates require repaint-triggering operations.
- **Risks / fragile points**
  - WinEvent hook ordering/availability can vary; tests already guard with skip when unsupported.
  - Many assertions depend on repaint timing and message ordering (`WM_PAINT`, parent `WM_NOTIFY`), which can be brittle across implementations.
  - Style-dependent behavior (e.g., `TBS_AUTOTICKS`, selection-range support) is intentionally strict.
- **Study notes**
  - High-signal cases: `test_page_size()`, `test_range()`, `test_position()`, `test_tic_settings()` (especially thumb update via `TBM_SETTICFREQ`), and `test_ignore_selection()` vs enabled selection style.

