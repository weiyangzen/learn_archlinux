# Research: sources/base-system/coreutils/dist-check.mk

Source group: `group-001140-1455e11999ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/configure.ac`

- **Purpose**
  - Primary Autoconf entrypoint for coreutils: generates `configure`, drives feature detection, selects which programs are built, and exports build/install/manpage variables.
- **Important symbols/configuration**
  - Project/bootstrap: `AC_INIT`, `AM_INIT_AUTOMAKE`, `gl_EARLY`, `gl_INIT`, `coreutils_MACROS`.
  - Build mode flags: `--enable-single-binary`, `--enable-single-binary-exceptions`, `--disable-bold-man-page-references`, `--enable-manual-url`, `--enable-gcc-warnings`.
  - Output-defining vars: `optional_bin_progs`, `bin_PROGRAMS`, `pkglibexec_PROGRAMS`, `man1_MANS`, `EXTRA_MANS`, `single_binary_*`.
  - Feature macros: `BOLD_MAN_REFS`, `MANUAL_URL`, `FLOAT16_SUPPORTED`, `BF16_SUPPORTED`, `USE_*_CRC32`, `USE_*_WC_LINECOUNT`, `DLOPEN_LIBCRYPTO`.
  - Conditionals: `AM_CONDITIONAL` for single-binary modes, cross-compiling, SIMD/CRC paths, Perl availability.
- **Dependencies**
  - Heavy gnulib/autoconf stack (`gl_*` macros, `m4/cu-progs.m4`, gettext macros).
  - Toolchain/runtime probes rely on compiler flags and system headers/libraries (`dlopen`, OpenSSL, termios/ioctl, x86/ARM intrinsics).
  - Some checks run executables (`AC_RUN_IFELSE`) and degrade conservatively during cross compile.
- **Integration role**
  - Central contract between platform capabilities and Makefile targets; directly controls which utilities, helper libs, and docs/manpages are emitted.
  - Enables architecture-specific performance paths (`wc` line counting, CRC implementations) via compile-time defines/conditionals.
- **Risks**
  - Very high portability surface; subtle probe failures can silently disable programs/features.
  - Run-time checks in cross environments may default to “no”, reducing functionality/performance.
  - Manual list/string assembly (`optional_bin_progs`, manpage lists) is brittle if program naming rules evolve.
  - Warning policy (`-Werror`) can break builds with newer compilers.
- **Study notes**
  - Trace `m4/cu-progs.m4` generation path (`gen-lists-of-programs.sh`) to understand final program inclusion/exclusion.
  - Correlate `USE_*` defines with source callsites in `src/` to verify fallback behavior.
  - Review single-binary install path (`shebangs|symlinks|hardlinks`) in `src/local.mk` and install rules.

## `sources/base-system/coreutils/dist-check.mk`

- **Purpose**
  - Custom distribution validation layer augmenting `distcheck`: tarball extraction/build/install/rebuild parity checks plus tainted-path safety checks.
- **Important symbols/configuration**
  - Targets: `taint-distcheck`, `my-distcheck`.
  - Dynamic tarball handling: `tar_decompress_opt_`, `preferred_tarball_`.
  - Install validation macros: `install-transform-check`, `my-instcheck`.
  - Safety knobs: `null_AM_MAKEFLAGS` to ensure no autotools regeneration from release tarball.
- **Dependencies**
  - Requires standard build/test toolchain (`make`, `configure`, `diff`, `find`, `xargs`, tar compressor support).
  - Assumes project vars from automake context (`DIST_ARCHIVES`, `distdir`, `bin_PROGRAMS`, `EXEEXT`).
- **Integration role**
  - Release gate: verifies install tree completeness, program-transform behavior, distclean/re-extract reproducibility, and tainted-dir correctness.
- **Risks**
  - Coreutils-specific assumptions (manpage layout, excluded programs like `ginstall` and `[`) reduce reuse portability.
  - Path/space taint handling skips when libtool is present; some taint coverage can be bypassed.
  - Shell/find/sed behavior differences across platforms may cause false failures.
- **Study notes**
  - Compare with upstream Automake `distcheck` expectations to identify redundant vs unique safeguards.
  - Validate that `built_programs` derivation still matches current single-binary modes.

## `sources/base-system/coreutils/init.cfg`

- **Purpose**
  - Pre-initialization shell library for test infrastructure (`init.sh`), providing environment sanitization, capability checks, skip logic, and helper utilities.
- **Important symbols/configuration**
  - Environment setup: `sanitize_path_`, `stderr_fileno_=9`.
  - Capability gates: `require_selinux_`, `require_smack_`, `require_openat_support_`, `require_strace_`, `require_valgrind_`, `require_sparse_support_`, `require_inotify_supported_`, etc.
  - Privilege/user checks: `uid_is_privileged_`, `require_root_`, `skip_if_root_`, `require_membership_in_two_groups_`.
  - Test control toggles: `expensive_`, `very_expensive_` via `RUN_EXPENSIVE_TESTS` env vars.
  - Utility transforms/probes: `rwx_to_mode_`, `retry_delay_`, `sanitizer_build_`, `seek_data_capable_`.
- **Dependencies**
  - Broad reliance on external commands (`df`, `getfacl/setfacl`, `sestatus/getenforce`, `python`, `perl`, `timeout`, `strace`, `valgrind`, `stat`, `awk`, etc.).
  - Linux/proc-specific logic appears in multiple helpers (`/proc/*`, SELinux, inotify heuristics).
  - Assumes functions provided by `init.sh` (`skip_`, `fatal_`, `framework_failure_`, `warn_`, `returns_`).
- **Integration role**
  - Shared guardrail layer used by many test scripts to skip unsupported environments instead of hard-failing.
  - Normalizes test behavior across heterogeneous platforms/filesystems/security modes.
- **Risks**
  - Platform skew: Linux-centric probes may mis-detect on non-Linux or containerized systems.
  - Soft-fallback behavior can hide regressions by over-skipping when dependencies are missing.
  - Complex shell logic and many external command assumptions make maintenance fragile.
- **Study notes**
  - Map which tests call each `require_*` function to identify over-broad skips.
  - Audit for modern shell portability (bash vs POSIX sh paths) and dependency minimization opportunities.

## `sources/base-system/coreutils/thanks-gen`

- **Purpose**
  - Perl filter that formats contributor entries (name/email), aligns names with multibyte-safe formatting, and warns on duplicate names.
- **Important symbols/configuration**
  - UTF-8 decode/encode via `Encode`.
  - Input parsing on NUL delimiter: `split '\0', decode('UTF-8', $_)`.
  - Duplicate tracking hashes: `%seen` (name and name+email uniqueness checks).
  - Output format: `sprintf('%-36s', $name)` then append email.
- **Dependencies**
  - Perl runtime with `Encode` module.
  - Expects upstream input format compatible with `THANKS.in` processing (NUL-separated name/email fields).
- **Integration role**
  - Small build-time content generator for acknowledgments/credits pipeline, ensuring deterministic formatted output with duplicate diagnostics.
- **Risks**
  - Assumes strict input encoding/field structure; malformed lines can produce bad splits or warnings.
  - Duplicate-name warning is non-fatal; data quality issues may persist in output.
- **Study notes**
  - Verify caller pipeline that produces NUL-separated UTF-8 records.
  - Check whether duplicate handling policy should be warning-only or fail-fast for release hygiene.

