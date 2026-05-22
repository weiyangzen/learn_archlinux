# Research: sources/base-system/bash/cross-build/msys32.cache

## Purpose
Autoconf/Bash cache preset for cross-building Bash to `i686-pc-msys`, pre-answering platform tests for MSYS32 environments.

## Important Symbols/Config
- Target triplet: `ac_cv_build`, `ac_cv_host` are `i686-pc-msys`.
- ABI profile: little-endian, 32-bit pointer/int/long (`ac_cv_sizeof_char_p=4`, `ac_cv_sizeof_int=4`, `ac_cv_sizeof_long=4`).
- Executable/platform model: `ac_cv_exeext=.exe`, `bash_cv_dev_fd=absent`, `bash_cv_dev_stdin=absent`.
- Function/header matrix broadly mirrors Cygwin variant (many POSIX calls yes; intl/dlopen libs constrained).
- Bash behavior toggles include `bash_cv_job_control_missing=present`, `bash_cv_termcap_lib=libtermcap`, `bash_cv_unusable_rtsigs=no`.

## Dependencies
- Used by Bash build system when passed as cache file during configure.
- Requires Autoconf cache variable contract and Bash’s internal `bash_cv_*` probes.
- Encodes assumptions about MSYS GCC-based toolchain (`gcc`, `ranlib`, `ar`, `bison`).

## Integration Role
Provides a stable cross-build baseline for legacy 32-bit MSYS target, reducing configure-time probe variability and enabling scripted cross toolchain workflows.

## Risks
- Shares same historical staleness risk as Cygwin cache; API support may have changed.
- Overly conservative `no` values can silently limit feature paths.
- Cache contamination risk if reused outside `i686-pc-msys` target.

## Study Notes
- Content is effectively a sibling profile to `cygwin32.cache` with triplet substitution.
- Last block contains Bash runtime semantics (signals/job control/termcap) that most directly impact interactive shell behavior.
