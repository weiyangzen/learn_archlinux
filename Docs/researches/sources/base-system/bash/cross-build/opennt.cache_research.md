# Research: sources/base-system/bash/cross-build/opennt.cache

## Purpose
Cross-build configure cache for Bash on OpenNT/Interix-like environment, capturing a narrower and older UNIX-compatibility surface than Cygwin/MSYS presets.

## Important Symbols/Config
- Dynamic loading unavailable: `ac_cv_func_dlopen=no`, `ac_cv_func_dlsym=no`, `ac_cv_header_dlfcn_h=no`.
- Localization stack largely absent: `ac_cv_func_gettext=no`, `ac_cv_header_libintl_h=no`, `ac_cv_lib_intl_bindtextdomain=no`.
- Install path specialized: `ac_cv_path_install='$INTERIX_ROOT/bin/install -c'`.
- Some resource/process APIs missing: `getdtablesize/getrlimit/getrusage/sbrk/wait3` are `no`.
- Bash-specific behavior: `bash_cv_job_control_missing=present`, `bash_cv_dev_fd=absent`, `bash_cv_sys_named_pipes=present`, `bash_cv_fionread_in_ioctl=yes`.

## Dependencies
- Interacts with Bash `configure` and sub-configures through shared cache.
- Dependent on Interix/OpenNT userland layout and compiler assumptions (`gcc`, `cc -E`).
- Uses both generic Autoconf keys and Bash custom probe keys.

## Integration Role
Functions as a platform adaptation layer for a niche target where many common GNU/Linux assumptions are invalid; enables non-executable configure for that target.

## Risks
- Highly legacy target profile; likely mismatched with contemporary environments.
- Missing feature declarations may disable code paths expected by newer patches.
- Environment variable interpolation in install path (`$INTERIX_ROOT`) can fail if unset.

## Study Notes
- Compared to `cygwin32/msys32`, this cache advertises substantially fewer libc/syscall capabilities.
- Useful as a historical portability map for Bash’s non-mainstream Windows POSIX layers.
