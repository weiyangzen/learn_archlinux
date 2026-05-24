# Research: sources/gaming/wine/programs/conhost/tests/Makefile.in

Source group: `group-020346-80628dcc2502`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/conhost/tests/Makefile.in`

**Purpose**
- Defines the Wine test target for conhost TTY/pseudoconsole behavior.

**Important configuration**
- `TESTDLL = conhost.exe`: builds/runs this test as part of Wine’s test suite.
- `IMPORTS = user32`: links against `user32`.
- `SOURCES = tty.c`: single test source file.

**Dependencies**
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- Windows user32 import at link/runtime.

**Integration role**
- Entry point wiring: ensures `tty.c` is compiled into the conhost test binary and executed by Wine test infra.

**Risks / notes**
- Minimal risk in this file; correctness depends almost entirely on `tty.c` and the surrounding Wine test harness.


## `sources/gaming/wine/programs/conhost/tests/tty.c`

**Purpose**
- End-to-end behavioral test suite for pseudoconsole/conhost TTY semantics: VT output rendering, cursor movement, screen-buffer ops, input decoding, `ReadConsole*` behavior, control-wakeup handling, and cross-version quirks.

**Important symbols / configuration**
- Dynamic API binding:
  - `pCreatePseudoConsole`, `pClosePseudoConsole` loaded from `kernel32`.
- Test transport/state:
  - `console_pipe`, `child_pipe`, `console_output[4096]`, `console_output_count`.
- Core protocol:
  - `enum req_type` + `struct pseudoconsole_req` define parent↔child command IPC.
- Output assertion helpers:
  - `fetch_console_output_`, `expect_output_sequence_`, `expect_empty_output_`, `skip_sequence_`, cursor/erase helpers.
- Input assertion helpers:
  - `expect_input`, `expect_key_input_`, `expect_key_pressed_`, `expect_char_key_`, `get_input_key_vt_`.
- Child command emitters:
  - `child_*` wrappers (write console/output chars, scroll, fill, mode/cp switches, read-console requests).
- Child execution loop:
  - `child_process()` dispatches `REQ_*` to Win32 console APIs.
- Lifecycle:
  - `create_pseudo_console()` sets named pipes + `CreatePseudoConsole`.
  - `run_child()` launches same binary in `"child"` mode using `PROC_THREAD_ATTRIBUTE_PSEUDOCONSOLE`.
  - `test_pseudoconsole()` orchestrates all subtests.
  - `START_TEST(tty)` handles parent/child mode split.

**Dependencies**
- Wine test framework (`wine/test.h`: `ok`, `todo_wine_if`, `broken`, `win_skip`, etc.).
- Win32 console + process APIs (`ReadConsole*`, `WriteConsole*`, `SetConsoleMode`, screen buffer APIs, named pipes, overlapped I/O).
- Terminal VT escape behavior from conhost/pseudoconsole.
- Keyboard layout/code page dependent behavior (`VkKeyScan*`, `MapVirtualKeyW`, code pages 932/437).

**Integration role**
- Regression shield for Wine conhost implementation against Windows-compatible behavior.
- Encodes known Windows-version divergences and skips/todo markers rather than forcing strict uniformity.
- Validates both data-path correctness (IPC + API results) and presentation-path correctness (actual VT stream bytes).

**Risks**
- Flakiness potential:
  - timing-sensitive reads (`WaitForSingleObject`, `Sleep(50)`, overlapped I/O cancellation).
- Environment sensitivity:
  - keyboard layout, IME/code page, Windows version differences.
- Buffer/protocol fragility:
  - multiple fixed-size stack buffers (`4096`) and manual `memcpy`/`FIELD_OFFSET` packing.
- Non-unique hardcoded pipe names may collide in parallel runs.
- Some assertions intentionally tolerate divergent native behavior (`broken`, `todo_wine_if`), so strict failures may not catch all regressions.

**Study notes**
- Read in this order for quickest understanding:
  1. `enum req_type` / `struct pseudoconsole_req` (IPC contract),
  2. `child_process()` (authoritative operation semantics),
  3. output helpers + `test_tty_output()` / `test_write_console()`,
  4. input helpers + `test_read_console*()` / `test_tty_input()`,
  5. `create_pseudo_console()` + `START_TEST`.
- The file is effectively a protocol-driven harness: parent asserts VT/output and input events; child performs real console API calls.

