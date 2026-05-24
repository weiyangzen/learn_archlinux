# Research: sources/security/gnupg/m4/ChangeLog-2011

Source group: `group-026472-e9a6b89a2e69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/m4/ChangeLog-2011`
- **Purpose:** Historical log of macro-directory changes up to 2011; documents migration to Git commit log on 2011-12-01.
- **Important symbols/config:** No executable symbols; references many macro files and `Makefile.am (EXTRA_DIST)` churn.
- **Dependencies:** Human process dependency (`make dist` generating top-level ChangeLog from Git history).
- **Integration role:** Audit trail for why old compatibility macros were added/removed (gettext upgrades, socket/LDAP checks, gpgrt-era refreshes).
- **Risks:** Easy to misread as authoritative for current behavior; it is archival and explicitly superseded by Git log.
- **Study notes:** Use for historical intent only; verify actual behavior in current `.m4` bodies.

## `sources/security/gnupg/m4/Makefile.am`
- **Purpose:** Declares distributable `m4` macro files via `EXTRA_DIST`.
- **Important symbols/config:** `EXTRA_DIST` groups: gnulib/gettext macros, `pkg.m4`, project-specific checks (`ldap.m4`, `libusb.m4`), GnuPG library macros, `ChangeLog-2011`.
- **Dependencies:** Automake distribution workflow; assumes listed files are present and consumed by `aclocal/autoconf`.
- **Integration role:** Packaging boundary for configure-time macro inputs.
- **Risks:** Missing newly added macro files from `EXTRA_DIST` can break release tarballs but not local Git builds.
- **Study notes:** First place to check when `make dist` misses configure helper macros.

## `sources/security/gnupg/m4/autobuild.m4`
- **Purpose:** `AB_INIT` macro prints Autobuild metadata during configure.
- **Important symbols/config:** `AB_INIT([MODE])`; emits package name/version, hostname, `$EMAIL`, mode, timestamp.
- **Dependencies:** `AC_CANONICAL_BUILD`, `AC_CANONICAL_HOST`, shell utilities `hostname`, `date`.
- **Integration role:** Build-farm traceability/logging only; no compiler/linker feature detection.
- **Risks:** Non-hermetic metadata (hostname/date) reduces reproducibility of configure logs.
- **Study notes:** Safe to treat as diagnostics; no downstream `AC_SUBST` outputs.

## `sources/security/gnupg/m4/codeset.m4`
- **Purpose:** Detects `nl_langinfo(CODESET)` availability.
- **Important symbols/config:** `AM_LANGINFO_CODESET`; cache var `am_cv_langinfo_codeset`; define `HAVE_LANGINFO_CODESET`.
- **Dependencies:** `<langinfo.h>`, successful link test.
- **Integration role:** Enables charset-related i18n paths.
- **Risks:** Cross-compilation linkability assumptions; availability may differ from runtime locale behavior.
- **Study notes:** Straightforward compile/link feature probe with cache.

## `sources/security/gnupg/m4/gettext.m4`
- **Purpose:** Core GNU gettext integration macro set (NLS enablement and libintl selection).
- **Important symbols/config:** `AM_GNU_GETTEXT`, `AM_GNU_GETTEXT_NEED`, `LIBINTL/LTLIBINTL/POSUB`, `ENABLE_NLS`, `HAVE_GETTEXT`, `HAVE_DCGETTEXT`, `CATOBJEXT`.
- **Dependencies:** `AM_PO_SUBDIRS`, `AM_NLS`, `AM_ICONV_*`, `AC_LIB_*` helpers, Mac framework probe (`gt_INTL_MACOSX`).
- **Integration role:** Decides between system gettext/libintl, bundled intl, or no NLS; wires flags and po-subdir processing.
- **Risks:** Large control flow, old/new macro compatibility constraints, subtle link-flag interactions (iconv/CoreFoundation/libintl).
- **Study notes:** Read with `nls.m4`, `po.m4`, `iconv.m4`, `intlmacosx.m4` together; this is the i18n decision hub.

## `sources/security/gnupg/m4/gpg-error.m4`
- **Purpose:** Detects libgpg-error via `gpgrt-config` or legacy `gpg-error-config`.
- **Important symbols/config:** `AM_PATH_GPG_ERROR`; outputs `GPG_ERROR_CFLAGS/LIBS` and MT variants; warns on host mismatch.
- **Dependencies:** `AC_CANONICAL_HOST`, local `_AM_PATH_GPGRT_CONFIG`, optional `$SYSROOT`, compiler `-print-search-dirs`.
- **Integration role:** Provides foundational error/runtime flags used by other GnuPG components.
- **Risks:** Complex libdir inference for cross builds; duplicated `_AM_PATH_GPGRT_CONFIG` logic appears across multiple files and can drift.
- **Study notes:** Check gpgrt path resolution first when configure finds wrong arch or wrong `.pc`.

## `sources/security/gnupg/m4/iconv.m4`
- **Purpose:** Finds/validates `iconv`, including nontrivial runtime correctness checks.
- **Important symbols/config:** `AM_ICONV_LINKFLAGS_BODY`, `AM_ICONV_LINK`, `AM_ICONV`; defines `HAVE_ICONV`, `ICONV_CONST`; sets `LIBICONV/LTLIBICONV`.
- **Dependencies:** `AC_LIB_*` helpers, compile/link/run tests, host-based guesses for cross runs.
- **Integration role:** Supplies conversion library flags used by gettext and text-processing codepaths.
- **Risks:** `AC_RUN_IFELSE` behavior under cross compile can only guess; may misclassify broken system iconv implementations.
- **Study notes:** Runtime bug probes (AIX/Solaris/HP-UX cases) are historically important and easy to break during simplification.

## `sources/security/gnupg/m4/intlmacosx.m4`
- **Purpose:** Adds macOS-specific gettext/CoreFoundation link handling.
- **Important symbols/config:** `gt_INTL_MACOSX`; defines `HAVE_CFPREFERENCESCOPYAPPVALUE`, `HAVE_CFLOCALECOPYPREFERREDLANGUAGES`; substitutes `INTL_MACOSX_LIBS`.
- **Dependencies:** CoreFoundation/CoreServices frameworks, link checks.
- **Integration role:** Prevents macOS i18n link/runtime failures; feeds flags back into gettext logic.
- **Risks:** Platform-version behavior changes (explicit note for macOS 14 CoreServices dependency).
- **Study notes:** Useful example of configure logic tracking OS runtime regressions, not just header/function presence.

## `sources/security/gnupg/m4/ksba.m4`
- **Purpose:** Detects libksba and optional API-version compatibility.
- **Important symbols/config:** `AM_PATH_KSBA`; outputs `KSBA_CFLAGS/KSBA_LIBS`; supports `--with-libksba-prefix` and legacy alias.
- **Dependencies:** `AC_CANONICAL_HOST`, `_AM_PATH_GPGRT_CONFIG`, `ksba-config`/`gpgrt-config`.
- **Integration role:** Configures X.509/CMS-related crypto dependency flags.
- **Risks:** Parsing/version checks are shell/sed-heavy; host mismatch warnings are advisory only.
- **Study notes:** API-prefix syntax `api:version` pattern mirrors other GnuPG library macros.

## `sources/security/gnupg/m4/lcmessage.m4`
- **Purpose:** Tests whether `LC_MESSAGES` exists in `<locale.h>`.
- **Important symbols/config:** `gt_LC_MESSAGES`; cache `gt_cv_val_LC_MESSAGES`; define `HAVE_LC_MESSAGES`.
- **Dependencies:** Compile/link check with locale headers.
- **Integration role:** Minimal locale-category capability gate for gettext behavior.
- **Risks:** Very low; mainly portability coverage for unusual libc targets.
- **Study notes:** Small helper macro usually pulled transitively by gettext stack.

## `sources/security/gnupg/m4/ldap.m4`
- **Purpose:** Probes for usable LDAP client libs and exports LDAP tool/lib settings.
- **Important symbols/config:** `GNUPG_CHECK_LDAP`; outputs `GPGKEYS_LDAP`, `LDAPLIBS`, `LDAP_CPPFLAGS`; defines `NEED_LBER_H`, `HAVE_LDAP_LD_ERRNO`, checks TLS/starttls symbols.
- **Dependencies:** `ldap.h`/`winldap.h`, candidate libs (`-lldap`, `-llber`, `-lresolv`, `-lwldap32`), compile/link tests.
- **Integration role:** Enables LDAP keyserver helper build path.
- **Risks:** Uses deprecated `ldap_open`, legacy OpenLDAP assumptions, and mutable global `CPPFLAGS/LDFLAGS/LIBS` during probing.
- **Study notes:** Good portability case study for pre-pkg-config dependency detection.

## `sources/security/gnupg/m4/lib-ld.m4`
- **Purpose:** Detects linker path and whether GNU ld is used.
- **Important symbols/config:** `AC_LIB_PROG_LD_GNU`, `AC_LIB_PROG_LD`; sets `LD`, `with_gnu_ld`.
- **Dependencies:** Compiler toolchain behavior (`$CC -print-prog-name=ld`), host canonicalization.
- **Integration role:** Base layer for rpath and library-link macros.
- **Risks:** Old libtool-era shell logic; path canonicalization and platform edge cases can be fragile.
- **Study notes:** Foundational helper consumed by `lib-link.m4`.

## `sources/security/gnupg/m4/lib-link.m4`
- **Purpose:** Generic library discovery/link/rpath framework used by gettext/gnulib macros.
- **Important symbols/config:** `AC_LIB_LINKFLAGS`, `AC_LIB_HAVE_LINKFLAGS`, `AC_LIB_RPATH`, `AC_LIB_LINKFLAGS_BODY`, `AC_LIB_APPENDTOVAR`, `AC_LIB_LINKFLAGS_FROM_LIBS`.
- **Dependencies:** `config.rpath`, compiler/linker probes, `lib-prefix.m4` helpers.
- **Integration role:** Central abstraction for deriving `LIB*`, `LTLIB*`, include flags, and hardcoded runtime paths.
- **Risks:** Very complex shell flow; easy to introduce ordering/duplication/rpath bugs and hard to test across OSes.
- **Study notes:** Treat as infrastructure; changes require broad platform regression testing.

## `sources/security/gnupg/m4/lib-prefix.m4`
- **Purpose:** Prefix/multilib helpers for include/lib search path management.
- **Important symbols/config:** `AC_LIB_PREFIX`, `AC_LIB_PREPARE_PREFIX`, `AC_LIB_WITH_FINAL_PREFIX`, `AC_LIB_PREPARE_MULTILIB`, `AC_LIB_ARG_WITH`.
- **Dependencies:** Compiler search-dirs output and host OS heuristics for `lib` vs `lib64`.
- **Integration role:** Supplies common path-resolution primitives used by `lib-link.m4` and related macros.
- **Risks:** Heuristic `lib64` detection may mis-handle nonstandard toolchains; mutates global `CPPFLAGS/LDFLAGS`.
- **Study notes:** Critical for cross/prefix correctness even though logic looks generic.

## `sources/security/gnupg/m4/libassuan.m4`
- **Purpose:** Detects libassuan presence/version/API and exports flags.
- **Important symbols/config:** `_AM_PATH_LIBASSUAN_COMMON`, `AM_CHECK_LIBASSUAN`, `AM_PATH_LIBASSUAN`; outputs `LIBASSUAN_CFLAGS/LIBASSUAN_LIBS`, define `LIBASSUAN_API_REQUESTED`.
- **Dependencies:** `AC_CANONICAL_HOST`, duplicated `_AM_PATH_GPGRT_CONFIG`, `libassuan-config` or `gpgrt-config`.
- **Integration role:** Configures Assuan IPC dependency used by GnuPG components.
- **Risks:** Macro duplication pattern again; special-case API compatibility (`requested 2 accepts provided 3`) is subtle.
- **Study notes:** Common/feature-check split (`AM_CHECK_*` vs `AM_PATH_*`) is useful when gating optional features.

## `sources/security/gnupg/m4/libgcrypt.m4`
- **Purpose:** Detects libgcrypt with optional API-version matching and host sanity checks.
- **Important symbols/config:** `AM_PATH_LIBGCRYPT`; outputs `LIBGCRYPT_CFLAGS/LIBS`; supports `--with-libgcrypt-prefix`.
- **Dependencies:** `AC_CANONICAL_HOST`, duplicated `_AM_PATH_GPGRT_CONFIG`, `libgcrypt-config`/`gpgrt-config`, optional `$SYSROOT`.
- **Integration role:** Main cryptographic backend dependency configuration.
- **Risks:** Version/API parsing and host mismatch warning are non-fatal; can proceed with incompatible toolchain if ignored.
- **Study notes:** Similar structure to `ksba/ntbtls`; compare for consistency when debugging dependency detection.

## `sources/security/gnupg/m4/libusb.m4`
- **Purpose:** Detects usable libusb and related capability function.
- **Important symbols/config:** `GNUPG_CHECK_LIBUSB`; defines `HAVE_LIBUSB`; substitutes `LIBUSB_CPPFLAGS`, `LIBUSB`; checks `usb_get_busses`.
- **Dependencies:** `libusb-config` or `-lusb`, `usb.h`, link test using `usb_bulk_write`.
- **Integration role:** Optional USB smartcard/token support detection path.
- **Risks:** Command substitutions use `$LIBS $_usb_config --libs/cflags`; this looks brittle and may fail if `LIBS` is non-empty.
- **Study notes:** Candidate for modernization to pkg-config/libusb-1.0 style checks.

## `sources/security/gnupg/m4/lock.m4`
- **Purpose:** Thread lock capability probes for gnulib lock abstraction.
- **Important symbols/config:** `gl_LOCK`, `gl_PREREQ_LOCK`; defines `HAVE_PTHREAD_RWLOCK`, `HAVE_PTHREAD_MUTEX_RECURSIVE`.
- **Dependencies:** `gl_THREADLIB`, pthread headers, compile tests with platform guard clauses.
- **Integration role:** Enables safer concurrent primitives based on platform support.
- **Risks:** Compile-time availability does not guarantee runtime semantics on all old OS versions (partially handled by explicit exclusions).
- **Study notes:** Good example of rejecting nominally-defined APIs known to be broken.

## `sources/security/gnupg/m4/nls.m4`
- **Purpose:** Implements global `--disable-nls` option and `USE_NLS` variable.
- **Important symbols/config:** `AM_NLS`; `AC_SUBST(USE_NLS)`.
- **Dependencies:** None beyond autoconf core.
- **Integration role:** Shared switch consumed by gettext/po macros.
- **Risks:** Minimal; behavior is simple and stable.
- **Study notes:** This is the high-level NLS policy toggle; logic details live in `gettext.m4`.

## `sources/security/gnupg/m4/npth.m4`
- **Purpose:** Detects `npth` with version/API checks and emits build flags.
- **Important symbols/config:** `_AM_PATH_NPTH_CONFIG`, `AM_PATH_NPTH`; outputs `NPTH_CFLAGS/NPTH_LIBS`.
- **Dependencies:** `npth-config` or `gpgrt-config`, sed-based version parsing.
- **Integration role:** Threading abstraction dependency for GnuPG daemons/tools.
- **Risks:** No explicit `AC_CANONICAL_HOST` in public macro; host mismatch warning still compares `$host`, which assumes host is set elsewhere.
- **Study notes:** Reuses the same API-prefix idiom as other GnuPG libs.

## `sources/security/gnupg/m4/ntbtls.m4`
- **Purpose:** Detects ntbtls dependency and validates version/API.
- **Important symbols/config:** `AM_PATH_NTBTLS`; outputs `NTBTLS_CFLAGS/NTBTLS_LIBS`; supports prefix option and SYSROOT fallback.
- **Dependencies:** `AC_CANONICAL_HOST`, `ntbtls-config` or `gpgrt-config`.
- **Integration role:** Optional TLS library integration path.
- **Risks:** Similar shell-version parsing fragility and advisory host mismatch behavior as sibling macros.
- **Study notes:** Useful reference for consistent dependency-macro pattern across GnuPG internal libs.

## `sources/security/gnupg/m4/pkg.m4`
- **Purpose:** Standard pkg-config autoconf macro suite.
- **Important symbols/config:** `PKG_PROG_PKG_CONFIG`, `PKG_CHECK_MODULES`, `PKG_CHECK_EXISTS`, `PKG_CHECK_VAR`, install-dir helpers.
- **Dependencies:** External `pkg-config` tool and module `.pc` files.
- **Integration role:** Generic package-flag acquisition path, parallel to custom `*-config` scripts.
- **Risks:** Very old serial (`0.24`) may miss newer pkg-config features/behaviors.
- **Study notes:** Prefer this when migrating away from bespoke `*-config` probes.

## `sources/security/gnupg/m4/po.m4`
- **Purpose:** gettext `po/` directory orchestration (tool detection, language catalogs, generated Makefile wiring).
- **Important symbols/config:** `AM_PO_SUBDIRS`, `AM_POSTPROCESS_PO_MAKEFILE`, `AM_XGETTEXT_OPTION*`; sets `GETTEXT_MACRO_VERSION`, `MSGFMT_015`, `XGETTEXT_015`, `localedir`, many catalog lists.
- **Dependencies:** GNU gettext tools (`msgfmt`, `xgettext`, `msgmerge`), automake/config.status hooks.
- **Integration role:** Drives translation extraction/build/install mechanics.
- **Risks:** Large generated-shell text transforms are fragile; autoconf version differences and quoting are frequent breakpoints.
- **Study notes:** If NLS build artifacts are wrong, inspect this plus `POTFILES.in/LINGUAS` first.

## `sources/security/gnupg/m4/progtest.m4`
- **Purpose:** Provides `AM_PATH_PROG_WITH_TEST` to find executables that satisfy custom runtime checks.
- **Important symbols/config:** `AM_PATH_PROG_WITH_TEST`; supports optional fallback value and custom search path.
- **Dependencies:** Shell portability logic for path separator and executable test semantics.
- **Integration role:** Used by gettext macros to select GNU-compatible tooling over incompatible system variants.
- **Risks:** Old macro style, but widely used; path/executable detection can behave oddly on niche shells/platforms.
- **Study notes:** Key helper behind robust tool discovery in `po.m4`.

## `sources/security/gnupg/m4/readline.m4`
- **Purpose:** Detects readline plus required terminal backend libs.
- **Important symbols/config:** `GNUPG_CHECK_READLINE`; defines `HAVE_LIBREADLINE`; substitutes `LIBREADLINE`; sets `gnupg_cv_have_readline`.
- **Dependencies:** Headers `readline/readline.h`, `readline/history.h`; tries `-lreadline` with `-ltermcap/-lcurses/-lncurses`.
- **Integration role:** Enables optional command-line editing/history support.
- **Risks:** ABI differences across readline/editline variants; link-only sanity test may miss runtime issues.
- **Study notes:** Loop over termcap candidates is the main portability mechanism.

## `sources/security/gnupg/m4/socklen.m4`
- **Purpose:** Determines `socklen_t` availability or a safe substitute type; checks socket headers.
- **Important symbols/config:** `gl_TYPE_SOCKLEN_T`, `gl_SOCKET_HEADERS`, `gl_CHECK_SOCKET_HEADERS`; may `#define socklen_t` fallback.
- **Dependencies:** `sys/socket.h` or `ws2tcpip.h`, compile tests for `getpeername` signature compatibility.
- **Integration role:** Portable networking type compatibility for platforms lacking proper `socklen_t`.
- **Risks:** Fallback typedef can conflict with external headers if include ordering is inconsistent.
- **Study notes:** Header-selection macro and type-probe macro must stay synchronized (explicitly noted in comments).

