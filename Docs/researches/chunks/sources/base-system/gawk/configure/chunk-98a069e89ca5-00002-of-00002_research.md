# Chunk Research: `sources/base-system/gawk/configure` (chunk-98a069e89ca5-00002-of-00002)

## Scope
- Source file: `sources/base-system/gawk/configure`
- Byte range: `262144-426738`
- This chunk begins and ends mid-script (not at logical boundaries), so some variables/functions are referenced without their definitions in this slice.

## High-Level Summary
This chunk covers the middle-to-late `configure` flow for gawk 5.4.60. It primarily implements:
1. NLS/gettext/iconv/CoreFoundation detection and link flag construction.
2. Broad platform feature probes (headers, types, functions, socket behavior, printf formats, char/const/restrict/inline traits).
3. Optional subsystem probing (extensions via `dlopen`, readline, mpfr, persistent malloc strategy).
4. Construction of `config.status`, cache update logic, generated file/header machinery, automake depfile bootstrapping, PO directory generation.
5. Recursive `configure` dispatch for subdirs and post-config Makefile optimization/debug rewrites.

## Visible APIs, Config Knobs, and Data

### User-facing configure options handled in this chunk
- `--with-libintl-prefix[=DIR|no]` (lines ~538-568): controls additional include/lib search roots for `libintl`.
- `--enable-extensions` (lines ~2865-2967): enables/disables dynamic extension support; hard-fails if explicitly requested but unavailable.
- `--with-readline[=DIR|no]` (lines ~3264-3468): probes readline + termcap/curses combos.
- `--with-mpfr[=DIR|no]` (lines ~3474-3546): probes MPFR/GMP integration.
- Implicit behavior toggles via env/vars:
  - `USE_NLS`, `SKIP_MPFR`, `SKIP_PERSIST_MALLOC`, `REALLY_USE_PERSIST_MALLOC`, `OPT_O3`, `DEBUG`, `.developing` markers.

### Key generated/preprocessor defines (`confdefs.h` writes in this chunk)
Representative categories:
- i18n/NLS:
  - `HAVE_CFPREFERENCESCOPYAPPVALUE`, `HAVE_CFLOCALECOPYPREFERREDLANGUAGES`
  - `ENABLE_NLS`, `HAVE_GETTEXT`, `HAVE_DCGETTEXT`
  - `HAVE_LANGINFO_CODESET`, `HAVE_LC_MESSAGES`
- Header availability:
  - `HAVE_ARPA_INET_H`, `HAVE_LOCALE_H`, `HAVE_LIBINTL_H`, `HAVE_SPAWN_H`, `HAVE_SYS_SOCKET_H`, etc.
- Type/ABI probes:
  - `HAVE_C_BOOL`, `HAVE_LONG_LONG_INT`, `HAVE_UNSIGNED_LONG_LONG_INT`
  - `HAVE_INTMAX_T`, `HAVE_UINTMAX_T`
  - `SIZEOF_UNSIGNED_INT`, `SIZEOF_UNSIGNED_LONG`, `SIZEOF_VOID_P`
  - fallback typedef defines for `pid_t`, `size_t`, `uid_t`, `gid_t`, `ssize_t`, `socklen_t`, `GETGROUPS_T`.
- Function/behavior probes:
  - `HAVE_GETADDRINFO`, `HAVE_SOCKETS`, `PRINTF_HAS_F_FORMAT`, `PRINTF_HAS_A_FORMAT`
  - many libc/system funcs (`HAVE_SETLOCALE`, `HAVE_CLOCK_GETTIME`, `HAVE_WCTYPE`, etc.)
- Build features:
  - `USE_PERSISTENT_MALLOC`, `HAVE_ADDR_NO_RANDOMIZE`, `DYNAMIC`, `HAVE_LIBREADLINE`, `HAVE_HISTORY_LIST`, `HAVE_MPFR`.

### Link/include variables assembled in this chunk
- i18n-related:
  - `LIBINTL`, `LTLIBINTL`, `INCINTL`, `INTLLIBS`, `LIBINTL_PREFIX`, `INTL_MACOSX_LIBS`
- iconv-related:
  - `LIBICONV`, `LTLIBICONV`
- optional libs:
  - `SOCKET_LIBS`, `LIBREADLINE`, `LIBMPFR`

### Config/status outputs generated
- `ac_config_headers`: `config.h:configh.in`
- `ac_config_files`: `Makefile`, `support/Makefile`, `awklib/Makefile`, `doc/Makefile`, `extras/Makefile`, `po/Makefile.in`, `test/Makefile`, `gawkbug`
- Conditional `subdirs += extension` when extensions enabled.
- Generates full `config.status` body with:
  - argument parsing (`--recheck`, `--file`, `--header`, etc.)
  - file substitution and header substitution machinery
  - depfile and `po-directories` command handlers

## Control Flow and Major Logic

### 1) NLS/gettext/iconv decision tree (early chunk)
- Starts in trailing logic that appends rpath/hardcode flags to `LIBICONV`/`LTLIBICONV` (chunk starts mid-block).
- Probes macOS CoreFoundation symbols:
  - `CFPreferencesCopyAppValue`
  - `CFLocaleCopyPreferredLanguages`
- If either exists, sets `INTL_MACOSX_LIBS` to CoreFoundation/CoreServices framework flags.
- Computes gettext API revision demand from `gt_needs`:
  - version 1/2/3 based on needed features like `need-ngettext` and formatstring macros.
- If `USE_NLS=yes`:
  - Probe GNU gettext in libc first.
  - If absent, probe iconv availability and runtime correctness.
  - Resolve `libintl` by searching configured/additional/system libdirs with dependency expansion from `.la` files.
  - Probe GNU gettext in located `libintl` (with and without `LIBICONV` appended).
  - Decide whether to use preinstalled gettext or fallback/included intl directory.
  - Enable NLS and append macOS framework libs when relevant.
  - Set `POSUB=po`, `INTLLIBS="$LIBINTL"`, and define gettext-related macros.

### 2) Header/type/function/platform capability sweep
- Checks locale/langinfo and many headers.
- Checks language/type traits (`bool`, `pid_t`, `size_t`, `uid_t`, `gid_t`, `intmax_t`, `uintmax_t`, etc.).
- Computes fundamental sizes (`unsigned int`, `unsigned long`, `void *`) with fatal errors if unverifiable in expected conditions.
- Socket ABI portability:
  - `socklen_t` existence or inferred equivalent type via compile tests.
  - `getaddrinfo` direct or via `-lsocket`.
- Math symbol discovery via library search (`fmod`, `isinf`, `ismod`, `isnan`) typically across libc and `-lm`.

### 3) Optional memory model and OS-specific behavior
- Persistent malloc gating requires:
  - `SKIP_PERSIST_MALLOC=no`, 64-bit pointers, `mmap` + `munmap`.
- OS-specific branches:
  - Linux: probe `ADDR_NO_RANDOMIZE` availability.
  - NetBSD 10/11: enable `paxctl` path.
  - OpenBSD 7: appends `-no-pie`.
  - Some OSes allowed directly; unknown OSes default conservative off unless `REALLY_USE_PERSIST_MALLOC` override.
- Emits automake conditionals:
  - `USE_PERSISTENT_MALLOC_{TRUE,FALSE}`
  - `HAVE_ADDR_NO_RANDOMIZE_{TRUE,FALSE}`
  - `USE_PAXCTL_{TRUE,FALSE}`

### 4) Extension/readline/mpfr option branches
- Extensions:
  - If not disabled, probe `dlfcn.h` and `dlopen` in libc/`-ldl`/`-lzrldsrl`.
  - If explicitly requested but unavailable: `as_fn_error` hard failure.
  - If available: define `DYNAMIC` and enable extension subdir.
- Readline:
  - Tries link/run sanity for `-lreadline` with optional termcap/curses variants.
  - On success defines `HAVE_LIBREADLINE`, sets `LIBREADLINE`, optionally defines `HAVE_HISTORY_LIST`.
- MPFR:
  - Probes `-lmpfr -lgmp` usability; defines `HAVE_MPFR` and sets `LIBMPFR` when found.

### 5) Build trait probes and canonicalization
- Determines if `getpgrp` is zero-arg style (`GETPGRP_VOID`).
- Runtime probes for `printf("%F")` and `printf("%a")` formats.
- Socket library location summary and `HAVE_SOCKETS` define.
- Compiler semantic probes:
  - undeclared builtin detection option (`-fno-builtin` fallback)
  - `char` signedness
  - ANSI `const`
  - `restrict` keyword spelling
  - `inline` keyword spelling
  - preprocessor stringizing support (`HAVE_STRINGIZE`).

### 6) `config.status` generation and execution
- Updates cache file with `ac_cv_*` vars while guarding newline-containing values.
- Verifies automake conditionals are defined; errors if missing.
- Writes `config.status` shell script including:
  - shell portability helpers (`as_fn_*`)
  - CLI handling
  - file and header instantiation engines
  - depfiles bootstrap command
  - PO directory/materialization command
  - special action `gawkbug`: `chmod +x gawkbug`
- Executes `config.status` unless `no_create=yes`.

### 7) Recursive sub-configure + final local rewrites
- Rebuilds `ac_sub_configure_args`, stripping duplication-prone args.
- Iterates `subdirs`, resolves src/build path context, dispatches sub-configure with cache/srcdir wiring.
- Warns for unrecognized options unless disabled.
- Developer-mode Makefile rewrites:
  - if `.developing` contains `debug`: removes `-O2`, injects `${DEBUG}` flags; optional yacc `%no-lines` edits via `ed`.
  - else if `OPT_O3=yes`: rewrites `-O2` to `-O3` in Makefiles.

## External Dependencies and Tooling Assumptions
- Toolchain: C compiler/linker that supports autoconf compile/link/run probes.
- Shell utilities heavily relied upon: `sed`, `grep/egrep`, `sort`, `awk`, `expr`, `ed`, `diff`, `mktemp`, `mkdir`, `mv`, `rm`, `cat`, `hostname`/`uname`.
- Platform libs/frameworks potentially linked:
  - `libintl`, `libiconv`, `libm`, `libsocket`, `libnsl`, `libdl`, `libreadline`, `libtermcap`/`libcurses`/`libncurses`, `libmpfr`, `libgmp`.
  - macOS frameworks: `CoreFoundation`, `CoreServices`.
- Relies on libtool-ish metadata and variables (`.la` dependency parsing, `acl_*` naming conventions).

## Risks and Notable Edge Cases
- Chunk starts mid-block: initial `LIBICONV` rpath logic is incomplete in this slice; misread risk if analyzed standalone.
- Cross-compiling behavior:
  - some runtime probes degrade to guesses (`iconv` correctness, printf format behavior), potentially wrong for target runtime.
- `iconv` probe complexity:
  - extensive bug-specific checks across AIX/macOS/Solaris/HP-UX; false positives/negatives can alter charset behavior or NLS linking.
- `--enable-extensions` strictness:
  - explicit request fails configure when `dlopen` path unavailable.
- Post-config mutation of generated Makefiles:
  - brittle `sed` text rewrites and use of temp file `foo`; could conflict with unusual Makefile formatting.
- `ed`-based yacc source editing in developer mode:
  - depends on `ed` presence and expected grammar file structure.
- Cache persistence:
  - stale `ac_cv_*` values can short-circuit probes, producing incorrect configuration if environment changes.

## Unresolved Cross-Chunk References
Because this chunk is partial, these references are used but not fully established here:
- Variable provenance from earlier chunk(s):
  - `gt_needs`, `nls_cv_use_gnu_gettext`, `acl_*` family (`acl_hardcode_*`, `acl_libname_spec`, `acl_library_names_spec`, `acl_shlibext`, etc.), `enable_rpath`, `INCICONV`, `LIBICONV` seed values.
- Helper function definitions likely outside this byte range:
  - `acl_is_expected_elfclass`, `ac_fn_*` helpers and some `as_fn_*` may be generated/declared earlier (some are also embedded into generated `config.status` later here).
- Subdir population logic:
  - `subdirs` initial content exists earlier; this chunk only appends `extension` conditionally.
- Option defaults/origin:
  - `USE_NLS`, `SKIP_MPFR`, `SKIP_PERSIST_MALLOC`, `OPT_O3`, `DEBUG`, `PACKAGE` are consumed here but likely initialized earlier.
- Initial `LIBICONV`/`LTLIBICONV` search block entry is truncated at chunk start, so full control path for iconv rpath setup begins before this range.

## Practical Impact
Within this chunk, the configure script transitions from i18n detection into global platform capability mapping, then commits final build configuration artifacts (`config.h`, Makefiles, `config.status`) and kicks recursive/subdir configuration. Most downstream build behavior in this repository is controlled by values established in this slice.
