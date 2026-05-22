# Research: sources/base-system/bash/builtins/psize.sh

## Purpose
Shell script wrapper that runs `psize.aux` and emits C header text defining `PIPESIZE`.

## Important symbols and config
- Tempfile strategy:
  - Prefer `mktemp $TMPDIR/pipsize.XXXXXX`
  - Fallback to `$TMPDIR/pipsize.$$`.
- Traps ensure tempfile cleanup on signals and normal exit.
- Probe command: `./psize.aux 2>"$TMPFILE" | sleep 3`.
- Output:
  - `#define PIPESIZE <measured>` if tempfile has size
  - default `#define PIPESIZE 512` fallback.

## Dependencies
- Requires compiled `psize.aux` in current directory.
- Relies on POSIX shell utilities (`mktemp`, `sleep`, `cat`, redirection semantics).

## Integration role
Build-time generator feeding `pipesize.h` include used by Bash code to pick pipe-related constants.

## Risks and edge cases
- Heuristic timing (`sleep 3`) may under/over-estimate in unusual scheduling/load conditions.
- Fallback tempfile path still has race potential when `mktemp` unavailable.
- If `psize.aux` missing/execution fails, silently falls back to 512.

## Study notes
- Consider whether modern systems should hardcode/query pipe size differently during configure.
