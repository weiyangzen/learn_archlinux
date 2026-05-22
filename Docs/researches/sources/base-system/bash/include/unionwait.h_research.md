# Research: sources/base-system/bash/include/unionwait.h

## Purpose
Defines a local `union wait` representation and status macros for systems lacking native support.

## Important Symbols / Config
- Include guard: `_UNIONWAIT_H`.
- `union wait` bitfield layout provided for both little-endian and big-endian (`WORDS_BIGENDIAN`) hosts.
- Field alias macros: `w_termsig`, `w_coredump`, `w_retcode`, `w_stopval`, `w_stopsig`.
- Status macros: `WIFSTOPPED`, `WIFEXITED`, `WIFSIGNALED`, `WTERMSIG`, `WSTOPSIG`, `WEXITSTATUS`, `WIFCORED`.
- Constant: `WSTOPPED`.

## Dependencies
- Pure local definition; consumed by `posixwait.h` in non-POSIX fallback paths.

## Integration Role
Legacy compatibility provider for job-control status decoding.

## Risks
- Bitfield layout/ABI behavior is compiler- and platform-sensitive.
- Modern systems rarely use this path; regressions can go unnoticed.

## Study Notes
- Historical portability shim for classic UNIX variants.
