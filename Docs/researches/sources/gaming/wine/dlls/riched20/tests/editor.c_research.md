# Research: sources/gaming/wine/dlls/riched20/tests/editor.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/riched20/tests/editor.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/riched20/tests/editor.c/chunk-3e2492327f0f-00001-of-00002_research.md` |
| 2 | 262144-384819 | `Docs/researches/chunks/sources/gaming/wine/dlls/riched20/tests/editor.c/chunk-3e2492327f0f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3e2492327f0f-00001-of-00002`

## CHUNK Notes: `sources/gaming/wine/dlls/riched20/tests/editor.c` (bytes `0-262144`)

### Purpose
This chunk is a large portion of Wine’s `riched20` conformance test suite. It validates Win32 RichEdit behavior against native Windows for text handling, formatting, selection, scrolling, clipboard/undo, URL detection, stream in/out, and mode flags (`TM_PLAINTEXT`/`TM_RICHTEXT`).

### Important symbols and configuration
- Window/test helpers:
  - `new_window/new_windowW`, `new_richedit/new_richeditW`, `new_richedit_with_style`
  - `disable_beep()` (uses `EM_GETOLEINTERFACE` + `ITextServices::OnTxPropertyBitsChange` to disable beep)
  - `make_simple_class`, `keep_responsive`, keyboard helpers (`hold_key/release_key`, `send_ctrl_key`)
- Search test fixtures:
  - `haystack`, `find_s`, `find_tests`, `find_tests2`
  - `check_EM_FINDTEXT`, `check_EM_FINDTEXTEX`, `run_tests_EM_FINDTEXT`
- Major test groups in this chunk:
  - `test_EM_FINDTEXT`, `test_EM_GETLINE`, `test_EM_LINELENGTH`
  - caret/scroll positioning: `test_EM_SCROLLCARET`, `test_EM_POSFROMCHAR`, `test_EM_SCROLL`, `test_scrollbar_visibility`
  - char/para formatting and mode behavior: `test_EM_SETCHARFORMAT`, `test_SETPARAFORMAT`, `test_EM_SETTEXTMODE`, `test_TM_PLAINTEXT`
  - text APIs: `test_WM_GETTEXT`, `test_WM_SETTEXT`, `test_EM_GETTEXTRANGE`, `test_EM_GETSELTEXT`, `test_EM_SETTEXTEX`, `test_EM_REPLACESEL`
  - options/limits: `test_EM_SETOPTIONS`, `test_EM_LIMITTEXT`, `test_EM_EXLIMITTEXT`, `test_EM_GETLIMITTEXT`, `test_EM_SETUNDOLIMIT`
  - clipboard/paste/modify: `send_paste`, `open_clipboard_`, `test_WM_PASTE`, `test_EM_GETMODIFY`
  - streaming: `test_EM_STREAMOUT`, `test_EM_STREAMOUT_FONTTBL`, `test_EM_STREAMOUT_empty_para`, `test_EM_STREAMIN`, `test_EM_StreamIn_Undo`
  - URL detection: `test_EM_AUTOURLDETECT` (+ helper `check_CFE_LINK_selection`)
- Global state used by tests:
  - `hmoduleRichEdit`, `is_lang_japanese`
  - recursion guards for scrollbar recursion test
  - callback counters/stream callback state

### Dependencies
- Win32/UI APIs: `CreateWindow*`, `SendMessage*`, `GetWindowLong/SetWindowLong`, scroll APIs, clipboard APIs, keyboard state APIs.
- RichEdit/OLE interfaces and messages:
  - `richedit.h`, `richole.h`, `textserv.h`
  - heavy use of `EM_*` messages (`EM_STREAMIN/OUT`, `EM_SETCHARFORMAT`, `EM_AUTOURLDETECT`, etc.)
- Wine test framework:
  - `ok`, `todo_wine`, `skip`, `trace`, `broken`, `winetest_push_context`.
- Locale/codepage-sensitive paths:
  - ACP/UTF-8/UTF-16 handling, Japanese multibyte gated by `is_lang_japanese`.

### Integration role
This file acts as a behavioral contract for Wine’s RichEdit implementation. It codifies expected native-compatible semantics, including many edge cases and known version quirks (e.g., XP/2003 differences, `todo_wine` expectations), and is used to catch regressions in `riched20`.

### Risks and fragile areas
- Environment sensitivity:
  - clipboard contention (explicit retries and diagnostics),
  - locale/language-dependent behavior (`is_lang_japanese`, RTL checks),
  - font/rendering/device differences (`EM_FORMATRANGE`, `EM_POSFROMCHAR`).
- Legacy divergence:
  - many `todo_wine`/`broken(...)` paths show known incompatibilities and non-determinism across Windows versions.
- Side effects in message-driven tests:
  - style bit vs option bit mismatches,
  - recursion hazards around scrollbar visibility and `WM_SIZE`.
- Partial chunk caveat:
  - chunk ends at `static BOOL is_em_...`; remaining tests/symbols are not visible here.

### Study notes
- Most valuable sections for behavior mapping:
  1. newline/CRLF normalization (`WM_SETTEXT`, `EM_SETTEXTEX`, `EM_REPLACESEL`, `EM_STREAMIN/OUT`)
  2. modify/undo semantics (`EM_GETMODIFY`, `EM_SETUNDOLIMIT`, `EM_StreamIn_Undo`)
  3. URL tokenization boundaries (`test_EM_AUTOURLDETECT`)
  4. selection bounds semantics (`EM_SETSEL`/`EM_EXSETSEL` tables)
- If extending/fixing `riched20`, mirror these tests first; many checks encode subtle native expectations not obvious from MSDN.

### Chunk 2: `chunk-3e2492327f0f-00002-of-00002`

### Chunk Notes: `sources/gaming/wine/dlls/riched20/tests/editor.c` (chunk `...00002-of-00002`)

**Purpose**
This chunk is the second half of Wine’s `riched20` editor conformance tests. It codifies expected RichEdit 2.0 behavior across text encoding, message handling, formatting, selection semantics, notifications, undo/redo grouping, word movement, wrapping/scrolling, dialog-key behavior, zoom, RTF parsing, OLE object selection, and window-class availability.

**Important Symbols and Configuration**
- `test_unicode_conversions()`: validates `WM_SETTEXT`/`EM_SETTEXTEX` and `WM_GETTEXT`/`EM_GETTEXTEX` across ANSI/Unicode (`CP_ACP`, `1200`) and `RichEdit20A/W`.
- `test_WM_CHAR()`, `test_EM_GETTEXTLENGTHEX()`, `test_enter()`, `test_WM_GETTEXTLENGTH()`: newline/CRLF normalization and length semantics (`GTL_*`, `GT_*` flags).
- Notification/event-mask plumbing:
  - Globals: `eventMaskEditHwnd`, `queriedEventMask`, `watchForEventMask`, `received_WM_NOTIFY`, `modify_at_WM_NOTIFY`, `filter_on_WM_NOTIFY`.
  - Parent procs: `ParentMsgCheckProcA`, `WM_NOTIFY_ParentMsgCheckProcA`, `EN_LINK_ParentMsgCheckProcA`.
  - Tests: `test_eventMask()`, `test_WM_NOTIFY()`, `test_EN_LINK()`.
- Undo/editing behavior: `test_undo_coalescing()`, `EM_STOPGROUPTYPING`, `EM_EMPTYUNDOBUFFER`.
- Word movement/breaking:
  - `customWordBreakProc()` with `WB_*` codes.
  - `test_word_movement*()`, `test_EM_FINDWORDBREAK_A/W()`.
- Layout/visual behavior: `test_word_wrap()`, `test_autoscroll()`, `test_format_rect()`, `test_background()`, `test_zoom()`.
- Dialog/input contract: `test_WM_GETDLGCODE()`, `test_dialogmode()` with `DM_GETDEFID`, `WM_NEXTDLGCTL`.
- Formatting/RTF:
  - `test_alignment_style()`, `test_reset_default_para_fmt()`, `test_EM_SETFONTSIZE()`, `test_rtf()`, `test_eop_char_fmt()`, `test_para_numbering()`.
- OLE integration: `fill_reobject_struct()`, `test_EM_SELECTIONTYPE()` via `IRichEditOle_InsertObject`.
- Entrypoint: `START_TEST(editor)` loads `riched20.dll`, runs all test blocks, optional `WINETEST_RICHED20` keep-alive, `OleFlushClipboard()`, unloads DLL.

**Dependencies**
- Win32 messaging/window APIs (`CreateWindow*`, `SendMessage*`, styles/notifications/message constants).
- RichEdit-specific classes/messages/options (`RICHEDIT_CLASS20A/W`, `EM_*`, `ENM_*`, `ECO_*`, `PFM_*`, `CFM_*`).
- OLE COM interfaces (`IRichEditOle`, `IOleClientSite`).
- Wine test framework macros (`ok`, `todo_wine`, `todo_wine_if`, `skip`, `trace`).
- Locale-sensitive path: Japanese codepage branch (`is_lang_japanese`).

**Integration Role**
This file acts as an executable compatibility spec for Wine’s `riched20` implementation. `START_TEST(editor)` aggregates granular behavioral assertions; failures indicate regressions or deviations from native RichEdit behavior.

**Risks / Fragility**
- Platform/version variance is explicit (`todo_wine`, comments about RichEdit versions and `msftedit` differences).
- Input-state and cursor-position-sensitive tests (`EN_LINK`, wheel zoom with `VK_CONTROL`) can be environment-fragile.
- Global mutable test state across custom parent wndprocs can create coupling if ordering changes.
- Some behaviors intentionally contradict MSDN docs (e.g., `EM_SETRECT` with `wParam=1`), so implementation choices must follow observed behavior, not docs.

**Study Notes**
- Treat this chunk as behavior contracts grouped by subsystem: encoding, notifications, undo engine, paragraph/char format, dialog model, RTF parser, OLE embedding.
- The `todo_wine` assertions mark known divergence hotspots and likely implementation backlog.
- `START_TEST(editor)` order is useful for dependency awareness and regression triage sequencing.
