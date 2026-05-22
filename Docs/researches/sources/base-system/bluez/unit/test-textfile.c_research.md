# Research: sources/base-system/bluez/unit/test-textfile.c

## Purpose
Validates legacy key/value textfile helpers (`textfile_put/get/del/foreach`) against file-size and mutation scenarios on a temporary file.

## Important Symbols / Config
- Target file constant: `test_pathname = "/tmp/textfile"`.
- Utility creators: `util_create_empty`, `util_create_pagesize`.
- Tests: `test_pagesize`, `test_delete`, `test_overwrite`, `test_multiple`.
- `check_entry` callback validates parsed key/value lengths and expected progression.
- Uses repeated MAC-like keys (`00:00:00:00:00:XX`) with varying value sizes and deletion patterns.
- Registered tests under `/textfile/*`.

## Dependencies
- `src/textfile.h` implementation.
- Shared tester framework and GLib asserts.
- POSIX file APIs (`creat`, `ftruncate`, `write`, `getpagesize`).

## Integration Role
- Regression coverage for persistent text-backed storage helper still used by some legacy paths.
- Checks overwrite semantics and iterative enumeration consistency after deletions.

## Risks
- Uses fixed `/tmp/textfile`, so parallel test execution could collide.
- Assumes page size >= 4096 in assertions.
- Not hardened for unusual filesystem permission or locale/path edge cases.

## Study Notes
- Practical reference for expected behavior when records span or approach page boundaries.
