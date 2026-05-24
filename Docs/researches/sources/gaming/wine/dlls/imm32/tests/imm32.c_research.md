# Research: sources/gaming/wine/dlls/imm32/tests/imm32.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/imm32/tests/imm32.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/imm32/tests/imm32.c/chunk-cf257062578b-00001-of-00002_research.md` |
| 2 | 262144-320429 | `Docs/researches/chunks/sources/gaming/wine/dlls/imm32/tests/imm32.c/chunk-cf257062578b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cf257062578b-00001-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/imm32/tests/imm32.c` (bytes `0-262144`, partial)

### Purpose
This chunk is a large Wine conformance test harness for `imm32` (Input Method Manager). It validates IME/IMM behavior across context lifecycle, window/message routing, layout activation, composition/candidate data handling, and many edge/error cases, including cross-thread HIMC behavior and custom IME callback paths.

### Important symbols and configuration
- Core assertion helpers/macros:
  - `ok_eq`, `ok_ne`, `ok_wcs`, `ok_str`, `ok_ret`
  - struct-member comparators (`check_member*`) and higher-level verifiers (`check_composition_string`, `check_candidate_list`, `check_logfont_*`, etc.)
- Call-sequencing harness:
  - `struct ime_call`, global `ime_calls[]`, `ime_call_count`
  - `ok_call_()`, `ok_seq_()` compare expected vs observed IME/message events
  - `DEFINE_EXPECT` / `SET_EXPECT` / `CHECK_CALLED` for callback expectation tracking
- Message capture infrastructure:
  - window procs `ime_ui_window_proc`, `test_window_proc`
  - hook-based `msg_spy` (`WH_GETMESSAGE`, `WH_CALLWNDPROC`) for posted vs sent message analysis
- Runtime-loaded APIs:
  - `pImmAssociateContextEx`, `pNtUserAssociateInputContext`, `pImmIsUIMessageA`, `pSendInput`
- Custom test IME callbacks (`ime_Ime*`, `ime_NotifyIME`, `ime_DllMain`) packed into `ime_functions`
- Global state used across many tests:
  - `default_himc`, `default_hkl`, `wineime_hkl`, `expect_ime`, `ime_info`, `ime_path`, `ime_count`
  - toggles like `ignore_IME_NOTIFY`, `todo_*`, `ImeSelect_init_status`

### Dependencies
- Win32/IMM headers: `winuser.h`, `imm.h`, `immdev.h`, `wingdi.h`, COM (`objbase.h`)
- Wine test framework: `wine/test.h`
- Local test interface: `ime_test.h` (defines IME wrapper ABI/structs used for callback injection)
- OS behavior/locale-sensitive branches (CJK IME properties, platform differences, `todo_wine`/`broken` expectations)

### Integration role in repo
- Acts as a high-coverage behavioral contract for Wine’s `imm32` implementation.
- Verifies both public APIs and lower-level behavior surfaced through messages and IME callbacks.
- Uses a synthetic IME install/load path to force deterministic callback validation (including `ImmLoadIME` / `ImmFreeLayout` behavior).

### Risks / fragility points
- Environment-sensitive:
  - Requires IME availability; many tests skip/fallback if absent.
  - Locale and installed IME differences change expected values.
- Timing/flakiness:
  - Uses message pumping, timeouts, and async threads; some tests marked flaky/broken/todo.
- Privileged side effects:
  - Writes test DLLs to `c:\windows\system32\...`, edits keyboard layout registry keys, then cleans up.
- Cross-thread and lifecycle complexity:
  - Multiple tests mutate shared global state; ordering/cleanup correctness is critical.
- Interactive path:
  - One composition test relies on manual input when `winetest_interactive` is enabled.

### Study notes
- This chunk includes test foundations plus many major cases:
  - `ImmNotifyIME`, `ImmSetCompositionString`, `ImmAssociateContextEx`, `NtUserAssociateInputContext`
  - cross-thread HIMC restrictions
  - default IME window creation/disable semantics
  - lock-count and destroy semantics for IMC/IMCC
  - custom IME install/load/property APIs
  - conversion/open status propagation and notification sequencing
  - composition/candidate/font/status-window accessors and mutators
- The chunk ends mid-function (`test_ImmTranslateMessage`), so final translate-message expectations and any remaining tests are in chunk 2.

### Chunk 2: `chunk-cf257062578b-00002-of-00002`

### `sources/gaming/wine/dlls/imm32/tests/imm32.c` (chunk `cf257062578b-00002-of-00002`)

**Purpose in this chunk**
- Exercises IME behavior at message-flow level: `ImmProcessKey`, `ImmTranslateMessage`, `ImmGenerateMessage`, queued vs sent IME messages, and composition lifecycle for Korean/Japanese IMEs.
- Validates both direct API calls and real keyboard event paths (`keybd_event` + message loop).
- Finishes with top-level `START_TEST(imm32)` orchestration and ordering of all imm32 test groups.

**Important symbols / configuration**
- Sequence fixtures: many `struct ime_call ...[]` arrays (`to_ascii_ex_*`, `post_messages`, `sent_messages`, `complete_seq`, `cancel_seq`, `closed_seq`, etc.) encode expected call/message traces.
- Core test functions in this region:
  - `test_message_loop()`
  - `test_ga_na_da()` (Korean-specific flow)
  - `test_nihongo_no()` (Japanese-specific flow)
  - `test_ime_ui_window_child()`, `test_ime_ui_window()`
- IME/context state controls:
  - `ImmSetOpenStatus`, `ImmSetConversionStatus`, `ImmNotifyIME(..., NI_COMPOSITIONSTR, CPS_CANCEL/CPS_COMPLETE, ...)`
  - `ImmAssociateContext`, `ImmCreateContext`, `ImmLockIMC`/`ImmUnlockIMC`
- Behavior toggles/filters:
  - `ignore_WM_IME_NOTIFY`, `ignore_IME_NOTIFY`, `ignore_WM_IME_REQUEST`
  - `todo_wine` markers for known Wine-vs-Windows mismatch.
- Platform/layout guards:
  - Skip on 32-bit/WoW64 (`broken(sizeof(void *) == 4)`).
  - Hard checks for specific default HKLs:
    - Korean: `(HKL)0x04120412`
    - Japanese: `(HKL)0x04110411`

**Dependencies and external coupling**
- Strong dependency on Win32/IMM32 APIs (`CreateWindowW`, `GetMessageW`, `TranslateMessage`, `DispatchMessageW`, IMM functions).
- Depends on harness helpers/macros (`ok_ret`, `ok_seq`, `todo_wine`, `flush_events`, `process_messages`, `wait_child_process`, etc.) and global test state (`default_hkl`, `default_himc`, `wineime_hkl`, `ime_calls`).
- Uses process isolation (`CreateProcessA`) for IME UI window ordering test.

**Integration role in suite**
- Acts as high-fidelity behavioral contract for Wine IME emulation against Windows-observed message sequences.
- `START_TEST(imm32)` runs locale-specific tests before custom IME install, then broad imm32 API tests, then deeper hook/message-spy tests gated by `init()` and `pSendInput`.
- Ordering is intentional to sanitize/avoid persistent IME state contamination across tests.

**Risks / fragility**
- Highly timing/order sensitive (message queue, posted/sent ordering, synthetic key events).
- Locale/environment fragile: requires matching system IME layout; otherwise tests skip.
- Known nondeterminism accommodated via ignore flags and `todo_wine`; still prone to config-specific failures.
- HKL hard-coding and architecture checks reduce portability.

**Study notes**
- This chunk is the main reference for expected WM_IME* composition traces (start, comp updates, result commit, end).
- Korean/Japanese sections highlight different IME pipelines:
  - Korean path expects meaningful `ImmProcessKey` involvement and posted messages.
  - Japanese path explicitly expects `ImmProcessKey` to not accept input and relies on regular key/message handling.
- Useful anchor for debugging regressions in `ImmTranslateMessage`/composition commit semantics and `ImmSetOpenStatus` side effects.
