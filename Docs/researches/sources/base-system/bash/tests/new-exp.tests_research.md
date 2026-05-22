# Research: `sources/base-system/bash/tests/new-exp.tests`

## Purpose
Primary Bash test driver script; orchestrates assertions and often invokes companion .sub fixtures or compares with .right expectations.

## Important Symbols / Config
- `basename`: `new-exp.tests`
- `extension`: `.tests`
- `encoding`: `ascii`
- `shebang`: `(none)`
- `referenced test assets`: `./new-exp1.sub`, `./new-exp10.sub`, `./new-exp11.sub`, `./new-exp12.sub`, `./new-exp13.sub`, `./new-exp14.sub`, `./new-exp15.sub`, `./new-exp16.sub`, `./new-exp2.sub`, `./new-exp3.sub`, `./new-exp4.sub`, `./new-exp5.sub`, `./new-exp6.sub`, `./new-exp7.sub`, `./new-exp8.sub`, `./new-exp9.sub`, `new-exp.right`, `new-exp.tests`
- `declared variables (sample)`: `HOME=/usr/homes/chet	# to make the check against new-exp.right work`, `_ENV=oops`, `x=${_ENV[(_$-=0)+(_=1)-_${-%%*i*}]}`, `P=*@*`, `foo='abcd   '`, `foo=bar`
- `declared functions (sample)`: `expect()`, `patfunc()`

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Top-level suite entry executed by Bash test runner during parser/expansion conformance checks.
- Consumes companion fixtures: `./new-exp1.sub`, `./new-exp10.sub`, `./new-exp11.sub`, `./new-exp12.sub`, `./new-exp13.sub`, `./new-exp14.sub`, `./new-exp15.sub`, `./new-exp16.sub` ...

## Risks
- Strict shell options can turn minor environment differences into hard failures.

## Study Notes
- File stats: `12370` bytes, `671` lines, detected type `ASCII text`.
- Decode path: `utf-8`; non-ASCII character count: `0`.
- Key shell option lines: `set +o posix` | `set 'ab cd' 'ef' 'gh ij' 'kl mn' 'op'` | `set a b c d e` | `set -- a 'b c' d` ...
- Representative variable assignments: `HOME=/usr/homes/chet	# to make the check against new-exp.right work` | `_ENV=oops` | `x=${_ENV[(_$-=0)+(_=1)-_${-%%*i*}]}` | `P=*@*` ...
- Function declarations seen: `expect()` | `patfunc()`
- Keyword density hints: eval:2, local:3, set:21, test:2, case:1, for:1, until:1
