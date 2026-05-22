# Research: sources/base-system/bash/cross-build/qnx.cache

## Purpose
Minimal Bash cross-build cache for QNX target, containing only Bash-specific `bash_cv_*` overrides rather than full Autoconf `ac_cv_*` matrix.

## Important Symbols/Config
- Integer conversion declarations forced present: `bash_cv_decl_strto*` family all `yes`.
- Device/runtime semantics: `bash_cv_dev_fd=absent`, `bash_cv_dev_stdin=present`.
- Job control and signaling: `bash_cv_job_control_missing=present`, `bash_cv_signal_vintage=posix`, `bash_cv_unusable_rtsigs=no`.
- Wide-char/type support explicitly declared (`wchar_t`, `wctype_t`, `wint_t`, `intmax_t`, `uintmax_t` all present).
- Networking hints conservative: `bash_cv_have_gethostbyname=no`, `bash_cv_have_socklib=no`.

## Dependencies
- Consumed by Bash configure as partial cache overlay.
- Relies on remaining probes being resolved elsewhere (defaults, additional cache files, or actual tests when possible).
- Tied to Bash’s internal configure variable names rather than generic Autoconf completeness.

## Integration Role
Provides targeted overrides for known-problem Bash probes on QNX, reducing configure mis-detection while avoiding a fully frozen platform matrix.

## Risks
- Partial cache can leave behavior sensitive to environment/toolchain differences.
- Explicit `job_control_missing=present` may constrain interactive behavior if QNX variant differs.
- No target triplet/ABI declarations here; wrong pairing with build scripts can cause inconsistent outcomes.

## Study Notes
- This file is intentionally compact compared to other cross-build caches.
- It appears designed as a corrective patch layer, not a standalone full platform profile.
