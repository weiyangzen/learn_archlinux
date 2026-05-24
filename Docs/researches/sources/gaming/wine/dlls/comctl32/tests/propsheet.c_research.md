# Research: sources/gaming/wine/dlls/comctl32/tests/propsheet.c

Source group: `group-018536-0f0dc2630cc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/comctl32/tests/propsheet.c`
- **Purpose:** Comprehensive behavioral test suite for `comctl32` property sheets/wizards, covering creation, navigation, focus rules, message ordering, page add/insert/remove APIs, callback semantics, invalid handles, theming, and keyboard hotkeys.
- **Important symbols/configuration:** Global state (`rtl`, `active_page`, `is_v6`, `is_theme_active`), callback procs (`sheet_callback`, `page_dlg_proc`, `nav_page_proc`), hook-based subclassing (`hook_proc`, `new_nav_dialog_proc`), message-sequence fixture (`property_sheet_seq`), API pointers (`pCreatePropertySheetPage[A/W]`, `pPropertySheet[A/W]`, `pIsThemeDialogTextureEnabled`), and v6 activation (`load_v6_module`).
- **Dependencies:** `windows.h`, `commctrl.h`, Wine test harness (`wine/test.h`), message recorder helpers (`msg.h`), test resources (`resources.h`), and activation-context helpers (`v6util.h`).
- **Integration role:** Acts as a conformance gate for Wine’s `PropertySheet*` and `PSM_*` behavior against Windows quirks across modeless sheets, wizard style, Unicode/ANSI paths, theme/v6 differences, and accessibility/focus-sensitive flows.
- **Risks:** Timing-sensitive (`flush_events`, posted input), locale-sensitive (RTL layout), theme-version-sensitive (`is_v6`, `is_theme_active`), and intentionally accepts platform variance via `broken()/todo_wine`; brittle around exact message sequences and focus defaults.
- **Study notes:** High-value areas are `test_CreatePropertySheetPage()`, `test_invalid_hpropsheetpage()`, `test_QueryInitialFocus()`, and hotkey navigation thread/hook logic, as they encode edge-case contract details.

## `sources/gaming/wine/dlls/comctl32/tests/rebar.c`
- **Purpose:** Verifies rebar layout engine, resizing behavior, band metadata, color handling, style effects, notifications, hidden/chevron behavior, and vertical/horizontal autosize semantics.
- **Important symbols/configuration:** Large expected-layout fixtures (`rbsize_results`, `resize_results`), assertion macros (`check_sizes`, `check_client`), helpers (`create_rebar_control`, `add_band_w`, `build_toolbar`), parent notification sink (`parent_wndproc` for `RBN_HEIGHTCHANGE`, `RBN_CHEVRONPUSHED`), and image list API pointers.
- **Dependencies:** `commctrl` rebar/toolbar APIs, image list APIs loaded dynamically, system font metrics, and explicit font availability checks (`System`/`Tahoma`) before running layout-heavy tests.
- **Integration role:** Provides regression coverage for geometry/style fidelity (including `CCS_*`, `RBS_*`, `RBBS_*` interactions) and ensures Wine maps subtle rebar packing/height rules like native.
- **Risks:** Highly environment-sensitive (fonts, DPI, theme metrics); expected rectangles are strict and can fail with metric drift. Some checks explicitly tolerate narrow variance but still assume stable baseline rendering.
- **Study notes:** `rbsize_results_init()` is the core “spec table.” `test_layout()` and `test_resize()` encode most real compatibility expectations; `test_bandinfo()` documents field-level read/write semantics.

## `sources/gaming/wine/dlls/comctl32/tests/resources.h`
- **Purpose:** Central numeric IDs for dialog templates, controls, strings, and bitmap resources shared by multiple tests.
- **Important symbols/configuration:** Property page IDs (`IDD_PROP_PAGE_*`), control IDs (`IDC_PS_EDIT1`, `IDC_PS_COMBO1`, etc.), toolbar string IDs, bitmap IDs.
- **Dependencies:** Included by C tests and `rsrc.rc`; ID consistency is required for message/focus assertions.
- **Integration role:** Contract layer between code-driven tests and compiled resources.
- **Risks:** ID drift silently breaks tests (wrong control focused, wrong dialog template instantiated).
- **Study notes:** Cross-check any failing resource-based tests against these constants first.

## `sources/gaming/wine/dlls/comctl32/tests/rsrc.rc`
- **Purpose:** Defines concrete dialog templates, controls, strings, and bitmap assets used by comctl32 tests.
- **Important symbols/configuration:** Property sheet page templates (`PROP_PAGE1`, `IDD_PROP_PAGE_*`), error-path templates (`IDD_PROP_PAGE_ERROR`, `IDD_PROP_PAGE_BAD_CONTROL`), custom-default-button page, several edit-dialog variants, and bitmap resources with makedep hints.
- **Dependencies:** `resources.h` IDs; runtime creation via `CreatePropertySheetPage`, `CreateWindow`, and test-specific message/focus logic.
- **Integration role:** Provides deterministic UI/layout scaffolding so behavioral tests can assert message order, focus, navigation, and control-class error handling.
- **Risks:** Font/metric/rendering differences can alter geometry/focus expectations; invalid-class resources intentionally probe failure paths and may be brittle across platforms.
- **Study notes:** For property sheet failures, map the failing test to its template definition here to inspect style/class/control differences.

## `sources/gaming/wine/dlls/comctl32/tests/static.c`
- **Purpose:** Tests static control behavior across style variants, repaint/`WM_CTLCOLORSTATIC` flow, text/image APIs, alpha/premultiplication handling, and `STM_SETIMAGE` type semantics.
- **Important symbols/configuration:** Parent `WndProc` validates clipping region on `WM_CTLCOLORSTATIC`; image inspection helpers (`test_image`, `remove_alpha`); intensive `test_STM_SETIMAGE()` matrix across `SS_*` styles and image types.
- **Dependencies:** GDI (`GetDIBits`, `BITMAP`), user32 static class messages, test bitmaps from resources, v6 activation helpers (`v6util.h`).
- **Integration role:** Guards Wine behavior for static control painting and ownership semantics, especially how bitmaps are copied/premultiplied and when redraw notifications occur.
- **Risks:** Pixel-value assertions are strict and format-dependent; timing/repaint sequencing uses `flush_events`; behavior differs by style and comctl version.
- **Study notes:** `test_set_image()` and `test_STM_SETIMAGE()` are the key compatibility specs, especially for DIB section ownership and repeated set/get transitions.

## `sources/gaming/wine/dlls/comctl32/tests/status.c`
- **Purpose:** Validates status bar creation/subclass behavior, part/text APIs, font/height calculations, owner-draw notifications, notify forwarding, unicode mode, tooltip/icon/background operations, and size-grip hit-testing.
- **Important symbols/configuration:** Subclass class `SUBCLASS_NAME`, custom wndprocs for create/draw/notify interception, global height baselines (`g_ysize`, `g_dpisize`), and helper macros (`expect`, `expect_rect`).
- **Dependencies:** `STATUSCLASSNAME`, `SB_*` message family, `InitCommonControlsEx` (loaded dynamically), font enumeration APIs.
- **Integration role:** Enforces end-user-visible shell/status behaviors and edge compatibility (nonprintable text normalization, `WM_GETTEXT` quirks, RTL/maximized size grip hit regions).
- **Risks:** Font/DPI dependent height expectations; known historical divergences (Win95/Win8 marked with `broken()`); parent style/state affects hit-test outcomes.
- **Study notes:** `test_height()` and `test_sizegrip()` are the most nuanced; they encode formula-level and hit-region contracts that often regress.

## `sources/gaming/wine/dlls/comctl32/tests/subclass.c`
- **Purpose:** Focused tests for comctl32 subclass helper APIs (`SetWindowSubclass`, `GetWindowSubclass`, `RemoveWindowSubclass`, `DefSubclassProc`) including ordering, reentrancy, self-removal, previous-removal, and unicode/ANSI wndproc transitions.
- **Important symbols/configuration:** Message sequence fixtures (`Sub_*Test` arrays), dynamic sequence recorder, subclass proc flags (`SEND_NEST`, `DELETE_SELF`, `DELETE_PREV`), `check_unicode()` validation of wndproc handle behavior, ordinal-based API loading.
- **Dependencies:** comctl32 subclass APIs (often by ordinal), custom window class `TestSubclass`, Wine test macros.
- **Integration role:** Regression suite for subclass chain correctness and ABI compatibility, especially in mixed ANSI/unicode and nested message scenarios.
- **Risks:** Sensitive to call ordering and internal thunk/proc-handle representation; platform differences in named exports are explicitly handled.
- **Study notes:** The “fun” section in `test_subclass()` (nested send + removal) is the core logic stress test and best entry point for debugging chain issues.

## `sources/gaming/wine/dlls/comctl32/tests/syslink.c`
- **Purpose:** Tests SysLink control creation/message sequences, visibility/text-change behavior, link hit detection, ideal size/height queries, and MSAA accessibility contract.
- **Important symbols/configuration:** Dual message logs (parent + syslink), WinEvent hook capture, subclassed syslink wndproc logger, link click tracking (`g_link_id`), and extensive `IAccessible` checks (role/state/name/default action/location/child count).
- **Dependencies:** `WC_LINK`, `LM_*` messages, `oleacc` (`ObjectFromLresult`, `IAccessible`, `IOleWindow`), v6 activation (`v6util.h`), message helper framework (`msg.h`).
- **Integration role:** Ensures SysLink behaves like native both in UI eventing and accessibility exposure, which is critical for assistive tech compatibility.
- **Risks:** Locale-sensitive checks (`"Click"` action name hardcoded for English), timing sensitivity in click waits, message-order variance (`optional`/Wine FIXME).
- **Study notes:** `test_msaa()` is the primary accessibility spec; `test_create_syslink()` captures expected lifecycle/message choreography.

## `sources/gaming/wine/dlls/comctl32/tests/tab.c`
- **Purpose:** Broad tab control conformance suite: sizing algorithms, min width/padding/image interactions, selection/focus semantics, extended/unicode style APIs, item storage rules, tooltip association, owner-draw behavior, notifications, row count, and create-style normalization.
- **Important symbols/configuration:** Extensive message sequence fixtures (including WinEvent selection/focus/create/destroy events), sizing helpers/macros (`CHECKSIZE`, `TABCHECKSETSIZE`, `TabWidthPadded`), parent/tab subclass logging, and dynamic image-list API pointers.
- **Dependencies:** `WC_TABCONTROL`, `TCM_*`, `TCN_*`, WinEvent hook APIs, image list APIs, parent window harness from `msg.h`-style sequence assertions.
- **Integration role:** Encodes many subtle compatibility rules (e.g., `TCN_SELCHANGING` veto effects, `TCM_SETITEMEXTRA` constraints, icon-removal index remap) crucial for control-heavy UI correctness.
- **Risks:** Highly sensitive to fonts/DPI and legacy-version differences (`todo_wine`, `broken` allowances); message-order assertions can be fragile with implementation refactors.
- **Study notes:** `test_width()`, `test_curfocus()/test_cursel()`, and `test_TCS_OWNERDRAWFIXED()` are the densest behavioral specs and best starting points for regressions.

