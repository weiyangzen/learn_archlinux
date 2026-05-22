# Research: sources/arch-packaging/mkinitcpio/test/cases/parse_cmdline.bats

## Purpose
Validates kernel command-line parsing semantics implemented in `init_functions`, including tokenization, quoting behavior, special-key normalization, and retrieval through `getarg`.

## Important symbols and config
- `setup() { source "init_functions"; }`: loads parser implementation.
- Helper `__assert()`:
  - Supports optional `--expect-fail` negative assertions.
  - Uses `eval` to inspect dynamic variable names populated by parser.
- Helper `__test_parse()`:
  - Pipes command line into `parse_cmdline` and checks generated shell variables.
  - Supports parse/assertion failure modes.
- Helper `__test_getarg()`:
  - Writes parsed cache via `parse_cmdline "parse_cmdline_item" "$cmdline_cache"`.
  - Executes `getarg key default cache` and asserts expected value.
- Coverage themes:
  - Bare words, overwrite precedence, valid key/value naming patterns.
  - Single/double quotes, dangling quotes, nested/escaped quotes.
  - Comment truncation behavior (`#` handling).
  - Shell metachar handling and pass-through behavior.
  - Invalid variable-name tolerance in `getarg` path.
  - Special mappings: `rw/ro/rwopt`, `fstype -> rootfstype`, `fsck.mode` flags, `rd.debug`, `rd.log=*` mask values.
  - Regression for escaped colon handling (`foo=bar\:baz:qux`).

## Dependencies
- Bats libs: `bats-assert`, `bats-support` and `../helpers/common`.
- `init_functions` parser/getarg implementation under test.
- Temporary file cache support via Bats temp directory.

## Integration role
- Defines expected parser contract for initramfs runtime argument handling.
- Serves as a regression suite for subtle quoting/tokenization issues that can break boot behavior.
- Couples parse output and retrieval API (`getarg`) so both producer and consumer paths are verified.

## Risks and edge observations
- Some negative tests (`--expect-fail`) encode known mismatches around neighboring quoted regions; intent is documentation of current behavior rather than strict POSIX-shell ideal parsing.
- Assertions suppress stderr in parse path (`2>/dev/null`), which may hide diagnostics during debugging.
- Uses dynamic `eval`, so parser variable naming assumptions are critical.

## Study notes
- This file is effectively a behavior spec for mkinitcpio cmdline grammar.
- The distinction between parser variable rules and `getarg` lookup permissiveness is deliberate and worth preserving during refactors.
