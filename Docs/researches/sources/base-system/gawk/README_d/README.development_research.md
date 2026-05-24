# Research: sources/base-system/gawk/README_d/README.development

Source group: `group-002112-0ad73fc666ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/README_d/ChangeLog`
- Purpose: Ongoing change history for `README_d` and release-tar milestones from 2019-04-12 through 2026-04-04.
- Important symbols/configuration: No code symbols; notable tracked docs include `README.matchers`, `README.pc`, `README.VMS`, `README.macosx`, `README.mpfr`.
- Dependencies: Maintainer workflow and release process (`5.0.0` through `5.4.0` tarball entries).
- Integration role: Chronology anchor for when platform docs and matcher guidance changed.
- Risks: Operational guidance in READMEs can become stale between updates; release entries don’t describe behavioral deltas.
- Study notes: Matcher migration activity is frequent in 2024–2026; Windows/VMS/macOS docs were actively maintained.

### `sources/base-system/gawk/README_d/ChangeLog.0`
- Purpose: Initial seed changelog (2010) before later rotations.
- Important symbols/configuration: Mentions `README.pc` simplification and dropping outdated system guidance.
- Dependencies: Windows build/test documentation maintenance.
- Integration role: Historical baseline for `README_d` changelog chain.
- Risks: Very limited scope; not sufficient for current build behavior.
- Study notes: Indicates early cleanup of unsupported targets already underway in 2010.

### `sources/base-system/gawk/README_d/ChangeLog.1`
- Purpose: Historical changelog segment for 2011–2018 after first rotation.
- Important symbols/configuration: Adds/updates many platform docs (`README.aix`, `.zLinux`, `.VMS`, `.macosx`, `.pc`, `.rpm`, `.alpine`, `.freebsd`, `.mpfr`), plus release-tar markers.
- Dependencies: Platform-specific compilers, libc behavior, test environments.
- Integration role: Explains provenance of most per-platform READMEs still present.
- Risks: Some referenced targets (DJGPP/OS2 era context) are legacy and may conflict with current support posture.
- Study notes: Useful for tracing when workarounds were introduced and whether they may now be obsolete.

### `sources/base-system/gawk/README_d/README.VMS`
- Purpose: Build/test/install/run guidance for OpenVMS, including dynamic extensions and status-code mapping.
- Important symbols/configuration: `@[.VMS]VMSBUILD.COM`, `MMS/..DESCRIP.MMS`, `MMK/..DESCRIP.MMS`; macros `_LARGEFILE`, `_USE_STD_STAT`; compiler flags `/name=(as_is,short)` and `/float=ieee/ieee_mode=denorm_results`; logical names `AWKLIBPATH`, `AWKPATH`, `AWK_LIBRARY`, `SYS$TIMEZONE_RULE`, `TZ`.
- Dependencies: OpenVMS toolchains (VSI C x86_64, HP C IA64/Alpha), MMK/MMS, VMS logical-name environment, VMS test scripts.
- Integration role: Canonical VMS port contract for binary compatibility, extension ABI consistency, and test procedures.
- Risks: `vmsbuild.com` noted as untested; TODO items show known gaps (`system()` status propagation, logical-name aliases, `gawk.cld` option-parameter behavior).
- Study notes: Exit-code encoding details are critical for script compatibility; extension build options must match core gawk exactly.

### `sources/base-system/gawk/README_d/README.aix`
- Purpose: AIX-specific compiler workaround note.
- Important symbols/configuration: Requires `xlc -qalias=noansi` for gawk 4.1.4.
- Dependencies: IBM `xlc` optimizer behavior.
- Integration role: Prevents miscompilation/core dumps on tests.
- Risks: Version-pinned advice (4.1.4-era); may not generalize to newer compilers/releases.
- Study notes: Treat as targeted historical workaround; verify before carrying forward.

### `sources/base-system/gawk/README_d/README.alpine`
- Purpose: Alpine Linux test-environment caveats with BusyBox tools.
- Important symbols/configuration: `apk add coreutils`, `apk add diffutils`; missing BusyBox `ls -f` and `diff -c`.
- Dependencies: Alpine package set and test harness assumptions of POSIX/GNU utilities.
- Integration role: Ensures test targets (`make diffout`, at least one `ls -f`-dependent test) can run reliably.
- Risks: False test failures if BusyBox-only environment is used.
- Study notes: This is primarily test-tooling compatibility, not core gawk runtime logic.

### `sources/base-system/gawk/README_d/README.bootstrap`
- Purpose: Bootstrapping note for systems without any preinstalled `awk`.
- Important symbols/configuration: `./configure` fails when `awk` missing in `config.status`; workaround is installing `mawk` or BWK awk first.
- Dependencies: Autotools/configure pipeline requires an awk interpreter.
- Integration role: Documents bootstrap precondition for building gawk from source.
- Risks: Build dead-end on minimal systems (example GNU/Hurd case).
- Study notes: Also mentions missing `cmp` can block self-checks in sparse environments.

### `sources/base-system/gawk/README_d/README.development`
- Purpose: Contributor onboarding guidance via archived mailing-list discussion.
- Important symbols/configuration: Upstream repo URL, `gawkworkflow.texi`, FSF copyright-assignment requirement, patch submission by email list.
- Dependencies: Git workflow, mailing-list review process, gawkextlib for new libraries.
- Integration role: Defines contribution boundaries (core language features high bar; extensions preferred externally).
- Risks: Process bottlenecks for contributors unfamiliar with FSF paperwork/email patch flow.
- Study notes: Strong signal that performance/internal improvements are welcome, language-surface expansion is constrained.

### `sources/base-system/gawk/README_d/README.freebsd`
- Purpose: FreeBSD static-link configure detection workaround.
- Important symbols/configuration: `./configure ac_cv_func_working_mktime=yes` when `-static` causes `mktime(3)` misdetection.
- Dependencies: Autoconf cache variables, FreeBSD libc behavior under static builds.
- Integration role: Unblocks build configuration in affected static-link scenarios.
- Risks: Forcing configure cache variables can mask genuine platform problems if misapplied.
- Study notes: Scope is specifically FreeBSD 11 + static flags context.

### `sources/base-system/gawk/README_d/README.hacking`
- Purpose: Internal coding conventions for numeric `NODE` access.
- Important symbols/configuration: `get_number_ui`, `get_number_si`, `get_number_d`, `get_number_uj`, and `iszero(n)`.
- Dependencies: Internal `NODE` numeric representation APIs/macros.
- Integration role: Prevents type misuse and inconsistent numeric handling in core code.
- Risks: Bypassing these macros could break correctness/portability across numeric backends.
- Study notes: Small but high-value for anyone editing evaluator/runtime internals.

### `sources/base-system/gawk/README_d/README.macosx`
- Purpose: macOS build/runtime status notes across Intel/ARM/PPC, readline, and PMA behavior.
- Important symbols/configuration: `--with-readline=/opt/homebrew/opt/readline`, `--without-readline`; PMA and non-PIE constraints; references `os_disable_aslr()` in `posix/gawkmisc.c`.
- Dependencies: Homebrew/MacPorts toolchains, architecture mode, readline linkage, GCC/MPFR/GMP for PPC.
- Integration role: Captures platform-specific decisions affecting debugger stability and PMA availability.
- Risks: Older entries describe temporary hacks (x86_64-on-M1 approach) later superseded; readers must follow latest dated guidance.
- Study notes: Latest note says PMA works out-of-box on ARM+Intel since 5.3.2, so historical caveats should be interpreted chronologically.

### `sources/base-system/gawk/README_d/README.matchers`
- Purpose: Announces and explains transition to MinRX regex matcher (2026).
- Important symbols/configuration: Environment variable `GAWK_GNU_MATCHERS` to force legacy GNU matchers.
- Dependencies: MinRX behavior and POSIX regex conformance expectations; bug reporting via `gawkbug`.
- Integration role: Core semantic layer for regex-dependent awk operations, with dual-matcher compatibility period.
- Risks: Behavioral differences may impact existing scripts; eventual removal of legacy matchers raises migration urgency.
- Study notes: Key change-management file; users should regression-test regex-heavy workloads under new default matcher.

### `sources/base-system/gawk/README_d/README.mpfr`
- Purpose: Status and platform notes for MPFR/GMP support, including maintenance policy.
- Important symbols/configuration: “On parole” status; potential total removal if maintenance arrangement fails.
- Dependencies: MPFR/GMP versions per platform; external binary sources for DJGPP/MinGW.
- Integration role: Documents numeric-precision feature support boundaries and compatibility expectations.
- Risks: Feature stability risk due to reduced maintainer ownership; version skew between GMP/MPFR builds can break behavior.
- Study notes: macOS PPC support history changed over time; cross-check with `README.macosx` for current PPC guidance.

### `sources/base-system/gawk/README_d/README.multibyte`
- Purpose: Multibyte/Unicode behavior and testing/performance notes.
- Important symbols/configuration: Character-vs-byte semantics for `index`, `length`, `substr`, `match`; `GAWKLOCALE=... make check`; locale vars `LC_ALL`, `LANG`.
- Dependencies: Locale subsystem and multibyte character handling.
- Integration role: Defines expected semantics and test-mode switching for locale-sensitive behavior.
- Risks: Regex bracket ranges can behave unexpectedly in UTF-8 locales; performance penalty for non-`C` locale with non-`\n` single-byte `RS`.
- Study notes: Useful when debugging locale-specific test failures (`gsubtst5` historically noted).

### `sources/base-system/gawk/README_d/README.pc`
- Purpose: Comprehensive Windows build/test/install notes for GNU awk 5.
- Important symbols/configuration: Copy `pc/*` (excluding `ChangeLog`), `make mingw32`, `-D__USE_MINGW_ANSI_STDIO`, extension build with/without MPFR (`make MPFR= MPFR_LIBS=`), test setup (`pc/Makefile.tst`, `SLASH=//` in MSYS Bash).
- Dependencies: MinGW/Cygwin toolchains, GNU make, Unix-like helper tools (`sh`, `sed`, `cp`, `cmp`, etc.).
- Integration role: Primary contract for native Windows port assembly and expected test outcomes.
- Risks: High setup sensitivity; expected failures (24/25 in MPFR test mode) can be misread as regressions.
- Study notes: Distinguish normal failure baseline from true regressions; ensure Makefile/test-file EOL adjustments are handled.

### `sources/base-system/gawk/README_d/README.rpm`
- Purpose: Pointer to Fedora’s gawk `.spec` as packaging reference.
- Important symbols/configuration: URL to Fedora spec (`src.fedoraproject.org/.../gawk.spec`).
- Dependencies: Fedora RPM packaging conventions.
- Integration role: Starter template for downstream packagers, not a generic build recipe.
- Risks: Fedora-specific assumptions may not port directly.
- Study notes: Treat as reference input, not authoritative cross-distro packaging guidance.

### `sources/base-system/gawk/README_d/README.solaris`
- Purpose: Solaris compiler invocation requirements.
- Important symbols/configuration: Use `c99 -Xc -D_XPG6` for gawk and extensions.
- Dependencies: Solaris Studio compiler and installed locales for tests.
- Integration role: Ensures standards mode/feature macros align for successful builds.
- Risks: Missing locales produce test failures unrelated to core defects.
- Study notes: Advice is explicit for Solaris 10/11 on x86 and SPARC with Sun compiler.

### `sources/base-system/gawk/README_d/README.tests`
- Purpose: Documents `noexec` mount gotcha affecting test scripts using `/tmp`.
- Important symbols/configuration: Example shebang `#!/tmp/gawk -f`; `/tmp` mounted with `noexec`.
- Dependencies: Filesystem mount options and test harness temporary path assumptions.
- Integration role: Explains environment-induced test/build failures not caused by gawk logic.
- Risks: Any temp path can be `noexec`; hardcoding executable script locations in tmp-like dirs is fragile.
- Study notes: Important for CI/container hardening contexts where `noexec` is common.

### `sources/base-system/gawk/README_d/README.zLinux`
- Purpose: z/Linux-specific optimization workaround.
- Important symbols/configuration: Change `-O2` to `-O1` in top-level and `extension/Makefile`; known `fmtspcl` failure expectation.
- Dependencies: Compiler optimization behavior on z/Linux (CentOS 4 noted).
- Integration role: Stabilizes extension test behavior (`testext`) during build/test.
- Risks: Manual Makefile edits are error-prone and version-specific.
- Study notes: Historic platform note; validate whether still relevant for modern z/Linux toolchains.

### `sources/base-system/gawk/README_d/README.zos`
- Purpose: z/OS porting recipe for unpack/build/install/test with charset conversion.
- Important symbols/configuration: `pax` conversion `from=ISO8859-1,to=IBM-1047`; `./configure CC=c89`; warnings about prototype redeclarations can be ignored.
- Dependencies: EBCDIC environment, z/OS toolchain, IEEE/ASCII assumptions in tests.
- Integration role: Enables source import and local build in mainframe environment.
- Risks: Test failures expected due to non-ASCII/non-IEEE assumptions; false negatives likely if baseline isn’t adjusted.
- Study notes: Encoding conversion at unpack time is a critical prerequisite; skipping it can corrupt build inputs.

