# Research: `sources/base-system/bash/tests/new-exp2.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp2.sub`
- `extension`: `.sub`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `FILENAME=$TMPDIR/bashtmp.x$$`, `LINES1=$(cat $FILENAME)`, `LINES2=$(< $FILENAME)`, `LINES2=$(< $TMPDIR/bashtmp.x*)`, `LINES2=$(< $TMPDIR/bashtmp.x*)`, `LINES3=$(< /tmp/redir-notthere)`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Behavior depends on exact Bash version and test harness conventions.

## Study Notes
- File stats: `1714` bytes, `62` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `set -o posix` | `set +o posix`
- Representative variable assignments: `FILENAME=$TMPDIR/bashtmp.x$$` | `LINES1=$(cat $FILENAME)` | `LINES2=$(< $FILENAME)` | `LINES2=$(< $TMPDIR/bashtmp.x*)` ...
- Keyword density hints: LC_ALL:1, LANG:1, export:2, trap:1, set:2, test:1, for:1
