# Research: sources/base-system/bash/cross-build/cygwin32.cache

## Purpose
Pre-seeded Autoconf/Bash configure cache for cross-building Bash targeting `i686-pc-cygwin`. It avoids running probe binaries on the target by hardcoding feature-test outcomes.

## Important Symbols/Config
- Target identity: `ac_cv_build`, `ac_cv_host` set to `i686-pc-cygwin`.
- ABI assumptions: 32-bit pointer/long (`ac_cv_sizeof_char_p=4`, `ac_cv_sizeof_long=4`), little-endian (`ac_cv_c_bigendian=no`).
- Windows-like execution model: `ac_cv_exeext=.exe`, `bash_cv_dev_fd=absent`, `bash_cv_dev_stdin=absent`.
- Optional libc/API gaps marked missing: `strtoimax/strtoll/strtoull/strtoumax` related checks mostly `no`.
- Runtime shell behavior flags: `bash_cv_job_control_missing=present`, `bash_cv_sys_named_pipes=present`, `bash_cv_func_sigsetjmp=present`.

## Dependencies
- Consumed by Bash `configure`/`config.status` in cache mode (`--cache-file`).
- Semantically tied to Autoconf variable naming (`ac_cv_*`) and Bash-specific cache keys (`bash_cv_*`).
- Assumes Cygwin toolchain components (`gcc`, `ar`, `ranlib`, `bison -y`, `/usr/bin/install -c`).

## Integration Role
Acts as a deterministic compatibility profile in `cross-build/`; supports reproducible non-native builds without executing target tests, and aligns with other platform cache presets in the same folder.

## Risks
- Staleness risk: hardcoded probe results can drift from modern Cygwin headers/libs.
- False capability negatives (e.g., integer conversion APIs) may disable features unnecessarily.
- Misuse on non-matching triplets can generate subtly broken binaries.

## Study Notes
- File is near-identical to `msys32.cache`; primary difference is target triplet.
- Presence/absence decisions around `/dev/fd`, signals, and job control are key portability knobs in old Bash cross targets.
