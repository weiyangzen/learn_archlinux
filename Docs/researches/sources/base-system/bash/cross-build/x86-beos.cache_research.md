# Research: sources/base-system/bash/cross-build/x86-beos.cache

## Purpose
Small, hand-curated configure cache for cross-compiling Bash to x86 BeOS; comments document rationale for several forced results.

## Important Symbols/Config
- Explicit platform model: little-endian, 32-bit pointer/int/long (`ac_cv_c_bigendian=no`, `ac_cv_sizeof_char_p=4`, `ac_cv_sizeof_long=4`).
- Syscall restart behavior forced off: `ac_cv_sys_restartable_syscalls=no`, `bash_cv_sys_restartable_syscalls=no`.
- Job control limited: `bash_cv_job_control_missing=present`.
- Signal/setjmp constraints: `bash_cv_func_sigsetjmp=missing`.
- Named pipes available, `/dev/fd` absent: `bash_cv_sys_named_pipes=present`, `bash_cv_dev_fd=absent`.

## Dependencies
- Used by Bash configure in cross mode for BeOS target.
- Assumes historical BeOS libc/kernel semantics called out in inline comments.
- Depends on Autoconf/Bash cache key compatibility.

## Integration Role
Acts as an intentionally narrow portability preset for BeOS, encoding only decisive compatibility facts needed to prevent incorrect runtime probing during cross builds.

## Risks
- Very old target assumptions; modern forks/Haiku-like environments may diverge.
- `sigsetjmp` marked missing can alter error-handling/control-flow code paths.
- Sparse cache means unlisted probes may still vary by build environment.

## Study Notes
- Contains explanatory comments uncommon in other cache files, making intent clearer.
- Mixes `ac_cv_*` and `bash_cv_*` keys to pin both generic and Bash-specific behavior.
