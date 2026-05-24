## CHUNK Research Notes: `sources/gaming/wine/dlls/mshtml/tests/events.c` (bytes 262144-267058)

### Purpose in this chunk
This tail section is the test runner/orchestration end of `events.c`, plus a focused regression-style test (`test_navigation_during_notif`) and IE capability probing (`check_ie`). It wires together many event tests and controls version-gated coverage (notably IE9+ paths).

### Important symbols and configuration
- `test_navigation_during_notif()`
  - Creates a document, sets client site, advises `IPropertyNotifySink`, loads `about:setting` via `IPersistMoniker_Load`, then pumps messages until expected notification state transitions.
  - Uses globals/state flags:
    - `notif_doc`
    - `doc_complete`
    - `in_nav_notif_test`
    - `nav_notif_test_depth`
- `check_ie()`
  - Creates a doc and probes `IID_IHTMLDocument7` and `IID_IHTMLDocument5`.
  - Sets `is_ie9plus` if `IHTMLDocument7` is available.
  - Returns whether `IHTMLDocument5` is supported (minimum capability gate for running suite).
- `START_TEST(events)`
  - COM lifecycle: `CoInitialize` / `CoUninitialize`.
  - Initializes `main_thread_id`, creates `container_hwnd`, optionally shows it if `winetest_interactive`.
  - Executes many `run_test(...)` / `run_test_from_res(...)` cases, with conditional IE9+ extensions.
  - Runs non-`run_test` helpers (`test_empty_document`, `test_storage_events`, `test_sync_xhr_events`, `test_navigation_during_notif`, `test_document_close`).
  - Destroys window and skips on too-old IE (`win_skip("Too old IE\n")`).

### Dependencies
- COM/MSHTML interfaces: `IHTMLDocument2`, `IHTMLDocument5`, `IHTMLDocument7`, `IPersistMoniker`, `IPropertyNotifySink`, `IHTMLXMLHttpRequest`.
- URL moniker APIs: `CreateURLMoniker`, `IMoniker`.
- Win32 messaging/windowing: `GetMessageA`, `TranslateMessage`, `DispatchMessageA`, `ShowWindow`, `DestroyWindow`.
- Winetest framework macros/helpers: `ok`, `trace`, `SET_EXPECT`, `CHECK_CALLED`, `todo_wine`, `win_skip`, `run_test`, `run_test_from_res`.

### Integration role
This chunk is effectively the suite entrypoint control flow for this file: feature-detect engine level, run baseline + version-specific event tests, then cleanup. It is the integration hub connecting many per-feature test functions defined earlier in the file.

### Risks and edge cases
- Message pump loops in `test_navigation_during_notif` can stall if expected state (`in_nav_notif_test` transition / `doc_complete`) is not reached.
- Heavy reliance on global mutable flags can cause inter-test coupling if setup/teardown is incomplete.
- Version probing by interface availability may behave differently across host/compat layers.
- Comment indicates `test_document_close()` leaves view state dirty, so ordering is fragile (must run last).

### Study notes
- If investigating failures, prioritize:
  1. Capability gate outcome (`check_ie`, `is_ie9plus`).
  2. Message-loop exit conditions in navigation notification test.
  3. Cleanup ordering (`set_client_site(FALSE)`, interface `Release`, window destroy).
- Because this is a partial chunk, definitions of helper functions/globals are outside scope and should be read from earlier parts of `events.c` before changing behavior.
