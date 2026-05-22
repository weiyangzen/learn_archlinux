# Research: sources/base-system/bash/tests/vredir4.sub

## Purpose
Exercises fd “swizzling” by capturing stdin/stdout descriptors into variable-named fds, including interaction with namerefs and invalid descriptor use.

## Important symbols/config
- `swizzle` stores `fd0=0`, `fd1=1`, then `exec {stdin}<&$fd0`, `exec {stdout}>&$fd1`.
- Reads from `stdin` heredoc, writes to `stdout`.
- Closes fds, then sets `stdin=-1 stdout=-1` and namerefs: `declare -n stdin=input`, `declare -n stdout=output`.
- Repeats `swizzle`, then attempts `echo invalid fd >&${output}` expecting bad-fd error.

## Dependencies
- Bash varredir, nameref (`declare -n`), descriptor duplication semantics.

## Integration role
Complex regression case for descriptor assignment through variable indirection and cleanup correctness.

## Risks
- High sensitivity to fd state; missing close can pollute later tests.
- Nameref indirection can make failures non-obvious.

## Study notes
- `vredir.right` expects one explicit bad file descriptor error at final invalid write.
