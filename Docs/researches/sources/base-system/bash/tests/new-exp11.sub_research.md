# Research: `sources/base-system/bash/tests/new-exp11.sub`

## Purpose
Auxiliary Bash fixture/subtest script used by a parent .tests file to isolate a parser/expansion behavior.

## Important Symbols / Config
- `basename`: `new-exp11.sub`
- `extension`: `.sub`
- `encoding`: `utf-8`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `LANG=en_US.UTF-8`, `s1='abcÃ¥def'`, `s2='Ã¥'`, `s3='ḅć'`, `s23=${s2}${s3}`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Invoked by parent `.tests` scripts to keep targeted edge-case scenarios isolated and reusable.

## Risks
- Encoding-sensitive content; locale/charset drift can cause false negatives.

## Study Notes
- File stats: `1234` bytes, `59` lines, detected type `Unicode text, UTF-8 text`.
- Decode path: `utf-8`; non-ASCII character count: `6`.
- Representative variable assignments: `LANG=en_US.UTF-8` | `s1='abcÃ¥def'` | `s2='Ã¥'` | `s3='ḅć'` ...
- Keyword density hints: LANG:1, for:1
