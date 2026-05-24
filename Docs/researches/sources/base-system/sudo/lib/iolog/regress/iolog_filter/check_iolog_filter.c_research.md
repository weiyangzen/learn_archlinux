# Research: sources/base-system/sudo/lib/iolog/regress/iolog_filter/check_iolog_filter.c

Source group: `group-008264-cf016c8653d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/lib/iolog/regress/iolog_filter/check_iolog_filter.c`

### Purpose
Regression test driver for sudo’s I/O log password filter (`iolog_pwfilt_*`).  
It replays I/O events from recorded log directories and verifies that filtered `ttyin` output matches expected bytes in `ttyin.filtered`.

### Important symbols and configuration
- `main(int argc, char *argv[])`: orchestrates per-logdir validation and reports summary.
- `iolog_pwfilt_alloc() / iolog_pwfilt_free()`: create/destroy filter state.
- `iolog_pwfilt_add(passprompt_regex, "(?i)password[: ]*")`: configures case-insensitive password prompt regex.
- `iolog_pwfilt_run(...)`: applies filtering to each timing event payload.
- `struct iolog_file iolog_timing = { true };` + `iolog_open(..., IOFD_TIMING, "r")`: enables and opens timing stream.
- `iolog_read_timing_record(...)`: drives replay of timed events.
- Event handling:
  - `IO_EVENT_TTYOUT` reads from `ttyout`
  - `IO_EVENT_TTYIN` reads from `ttyin` and compares against `ttyin.filtered`
- Buffer sizing guard: rejects records where `timing.u.nbytes > sizeof(tbuf)`.

### Dependencies
- Sudo internals: `<sudo_iolog.h>`, `<sudo_util.h>`, `<sudo_fatal.h>`, `<sudo_compat.h>`.
- POSIX I/O APIs: `open/openat/read/close/lseek`, `O_DIRECTORY`.
- C runtime: `memcmp`, `memset`, `getopt`, stdio/stdlib.
- Assumes test fixture layout per directory: `timing`, `ttyout`, `ttyin`, `ttyin.filtered`.

### Integration role
- Lives under `lib/iolog/regress`, so this is a regression checker rather than production path.
- Validates behavior of password redaction/filter logic against real recorded streams, catching changes that break masking semantics.
- Uses exit status = `errors` for harness/CI friendliness; also prints success-rate summary.

### Risks and edge cases
- `ttyout_fd` is opened but never explicitly closed in cleanup (potential fd leak across many test dirs).
- Byte-count comparison for `ttyin.filtered` assumes filtered output length equals input event length; this constrains filter behavior and could hide/forbid variable-length transforms.
- Reads are single-shot; short reads are treated as failure (fine for regular files, less robust for other fd types).
- Error accounting is per incident, while success-rate denominator is per test directory (`ntests`), so reported percentage can be misleading when multiple errors occur in one test.
- `timing.decimal = "."` hardcodes decimal separator expectations for timing parsing.

### Study notes
- To understand end-to-end filtering semantics, inspect implementation of `iolog_pwfilt_run()` and timing record format (`struct timing_closure`, `IO_EVENT_*` definitions).
- Fixture contract is explicit in code; useful for creating new regression cases: provide synchronized `timing`, raw `ttyin/ttyout`, and expected `ttyin.filtered`.
- Useful quick read path: this test file -> `sudo_iolog` timing parser -> password filter engine.

