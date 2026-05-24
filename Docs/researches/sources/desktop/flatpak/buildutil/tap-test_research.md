# Research: sources/desktop/flatpak/buildutil/tap-test

Source group: `group-009654-1d4db04e4998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/buildutil/tap-test`

### Purpose
Wrapper script to run a TAP-mode test binary in an isolated temporary directory, then clean up that directory on exit.

### Important symbols / configuration
- `srcd=$(cd $(dirname $1) && pwd)`: absolute directory of the provided test path.
- `bn=$(basename $1)`: test filename.
- `tempdir=$(mktemp -d /tmp/tap-test.XXXXXX)`: per-run temp workspace.
- `touch ${tempdir}/.testtmp`: sentinel file used as a safety check before deletion.
- `cleanup()` + `trap cleanup EXIT`: guarantees cleanup runs at process exit.
- `TEST_SKIP_CLEANUP`: if set/non-empty, skips deleting tempdir and prints its path.
- `if [[ $bn == *.wrap ]]; then WRAPPER=${srcd}/test-wrapper.sh; fi`: enables optional wrapper for `*.wrap` tests.
- Final exec line:
  - `$WRAPPER ${srcd}/${bn} -k --tap "$@"`
  - Always injects `-k --tap` and forwards extra args.

### Dependencies
- Runtime tools: `bash`, `mktemp`, `rm`, `touch`, `basename`, `dirname`, `pwd`, `cd`, `trap`.
- Optional helper script: `${srcd}/test-wrapper.sh` when basename ends in `.wrap`.
- Assumes test binary/script accepts `-k --tap`.

### Integration role
Part of test infrastructure (`buildutil`), standardizing TAP execution and tempdir isolation for test invocations. Likely called by higher-level test drivers in build/CI flows.

### Risks / edge cases
- Unquoted expansions in several places (`$1`, `${tempdir}`, `${srcd}/${bn}`) can break with spaces/globs in paths.
- Uses `else if ...` instead of idiomatic `elif`; works but is less clear/maintainable.
- Cleanup guard only checks sentinel existence; if tempdir path were malformed unexpectedly, `rm -rf` safety relies on that sentinel logic.
- `$WRAPPER` may be empty; command still works, but behavior depends on shell word-splitting semantics.
- No explicit check that input `$1` exists/is executable before running.

### Study notes
- Key behavior is “run in fresh cwd + TAP flags + deterministic cleanup”.
- `.wrap` naming convention is significant: it changes execution path via `test-wrapper.sh`.
- `TEST_SKIP_CLEANUP` is useful for debugging failed tests by preserving artifacts.

