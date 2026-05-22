# Research: sources/base-system/bash/CWRU/misc/open-files.c

## Purpose
Simple process-introspection utility that reports which file descriptors are currently open.

## Important symbols/config
- `main()` loops from `0` to `getdtablesize()-1`.
- Openness test: `fcntl(i, F_GETFD, 0) != -1`.
- Report sink: `fprintf(stderr, "fd %d: open\n", i)`.

## Dependencies
- Headers: `<sys/types.h>`, `<fcntl.h>`, `<sys/file.h>`, `<unistd.h>`, `<stdlib.h>`, `<stdio.h>`.
- Syscalls/libc: `getdtablesize`, `fcntl`, `fprintf`, `exit`.

## Integration role
Developer diagnostic aid for debugging descriptor leaks or verifying FD state while working on bash internals and child-process behavior.

## Risks
- `getdtablesize()` is legacy and not ideal for modern portability.
- `F_GETFD` check only reports descriptor validity, not underlying file target or access mode.
- No error differentiation (`EBADF` vs other failures).

## Study notes
- Minimal, intentionally narrow utility.
- Useful companion to shell/job-control debugging where inherited descriptors matter.
