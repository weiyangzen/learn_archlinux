# Research: sources/base-system/sudo/plugins/sudoers/regress/iolog_plugin/check_iolog_plugin.c

Source group: `group-008373-75b8fd067afc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/regress/iolog_plugin/check_iolog_plugin.c`

**Purpose**
- Regression test executable for sudoers I/O logging plugin (`sudoers_io`), focused on endpoint behavior and emitted log artifacts.
- Verifies plugin lifecycle (`open` -> log operations -> `close`) and on-disk outputs (`log.json`/legacy log info, `timing`, `ttyout`).

**Important symbols and configuration**
- `extern struct io_plugin sudoers_io;`: core plugin under test.
- `io_ctx` (`struct sudoers_context`): static context used by plugin callbacks; populated with runas root and invoking user.
- `test_endpoints(...)`: orchestrates endpoint calls and validates generated files/records.
- `validate_iolog_info(...)`: parses event log metadata via `iolog_parse_loginfo()` and asserts expected fields (cwd, host, users, tty, command, terminal size, timestamp window).
- `validate_timing(...)`: parses timing lines with `iolog_parse_timing()` and validates event type/payload and near-zero delay.
- Test inputs:
  - `user_info`: cols/lines/cwd/host/tty/user.
  - `command_info`: command path, `iolog_path`, enabled streams (`stdin/stdout/stderr/ttyin/ttyout`), no compression, mode `0644`, runas uid/gid.
- Output expectation: exact tty output string `uid=0(root) gid=0(wheel)\r\n`.

**Dependencies**
- Sudo internals: `<sudoers.h>`, `<sudo_eventlog.h>`, `<sudo_iolog.h>`, `<sudo_plugin.h>`, plus `<def_data.c>` inclusion for iolog path-related defaults.
- libc/system: passwd lookup, getopt, file I/O, time, unlink.
- Requires parse/serialization compatibility with iolog formats (JSON and legacy fallback behavior).

**Integration role**
- Part of `sudoers/regress/iolog_plugin` test suite; validates that the I/O plugin implementation remains API-compatible and file-format-correct after changes.
- Uses local stub implementations (`set_perms`, `restore_perms`, `log_warning`, `log_warningx`, `sudoers_get_context`) to isolate plugin behavior from full sudo runtime.

**Risks / fragility**
- Environment-sensitive assumptions:
  - Expects `getpwuid(0)` / `root` user exists.
  - Hardcoded output uses `gid=0(wheel)`; systems where group name differs can fail.
- Timing tolerance (`now ±10s`) can be flaky under heavy load or clock anomalies.
- File-content strictness (`strcmp` with CRLF) and exact field values increase portability sensitivity.
- Early returns in validation paths may skip cleanup in some failure branches (acceptable for short-lived test binary, but can hide later checks).

**Study notes**
- Good reference for sudo plugin endpoint contract usage (`open`, `log_ttyout`, `change_winsize`, `close`).
- Demonstrates dual-format validation strategy: JSON first, then forced legacy path by deleting `log.json`.
- Stubbed context/callback pattern is useful for unit-style testing of sudo plugins without full daemon/execution flow.

