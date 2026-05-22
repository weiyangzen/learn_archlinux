# Research: sources/base-system/btrfs-progs/tests/test-console.sh

## Purpose
Interactive command loop with test environment preloaded and command/output logging to `tests/test-console.txt`.

## Important symbols/config
- Sets `TOP`, `TEST_TOP`, `IMAGE`, `RESULTS`, sources `common` and `common.convert`.
- Calls `setup_root_helper` to prepare privileged helper access.
- REPL-like loop reads commands, logs `COMMAND: ...`, executes via `eval`, tees output.

## Dependencies
- Shell interactive input, shared helper scripts, writable results file.

## Integration role
Developer convenience tool for rapid prototyping/debugging using the same helper environment as automated tests.

## Risks
- Uses `eval` on raw input; intentionally powerful but unsafe for untrusted commands.
- Can mutate test state significantly if used carelessly.

## Study notes
- Prompt includes current directory and continuously logs session history.
