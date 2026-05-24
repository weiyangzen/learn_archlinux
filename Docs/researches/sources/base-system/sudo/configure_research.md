# Research: sources/base-system/sudo/configure

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/sudo/configure`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/sudo/configure/chunk-bcfa2b077a48-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/sudo/configure/chunk-bcfa2b077a48-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/sudo/configure/chunk-bcfa2b077a48-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/sudo/configure/chunk-bcfa2b077a48-00004-of-00005_research.md` |
| 5 | 1048576-1095168 | `Docs/researches/chunks/sources/base-system/sudo/configure/chunk-bcfa2b077a48-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bcfa2b077a48-00001-of-00005`

## `sources/base-system/sudo/configure` (CHUNK `00001/00005`)
### Purpose
This chunk is the front half of sudo’s generated Autoconf `configure` script (Autoconf 2.72, sudo 1.9.18). It bootstraps a portable shell environment, parses build/config options, detects toolchains/platform details, and starts generating build-time defines and substitution variables.

### Important symbols and configuration
- Core shell/bootstrap helpers: `as_fn_*` (`as_fn_error`, `as_fn_append`, `as_fn_mkdir_p`, etc.) and `ac_fn_*` (`ac_fn_c_try_compile`, `ac_fn_c_try_link`, `ac_fn_c_try_run`, header/type/function probes).
- Package identity/constants: `PACKAGE_*`, `ac_unique_file="src/sudo.c"`.
- Large substitution surface: `ac_subst_vars` includes install paths, plugin paths, TLS/log server vars, compiler flags, hardening flags, etc.
- Option registries:
  - `ac_user_opts` (many `--enable-*`, `--with-*` knobs)
  - `ac_precious_vars` (tool/env overrides like `CC`, `CPPFLAGS`, `PYTHON_*`, `SENDMAILPROG`)
- Default sudo policy/manpage substitution values are initialized here (e.g., `secure_path`, `logpath`, `iolog_dir`, `timestamp_type`, `env_reset`, `passwd_tries`, `sudoers_path`, `plugindir`).
- Security/feature toggles parsed in this chunk include:
  - auth/policy behavior (`--disable-authentication`, `--enable-root-sudo`, `--enable-env-reset`, `--with-passwd-tries`, `--with-timeout`)
  - auditing/integration (`--with-linux-audit`, `--with-bsm-audit`, `--with-sssd`, `--with-ldap`, SELinux/AppArmor)
  - crypto/logging stack (`--enable-openssl`, `--enable-wolfssl`, `--enable-gcrypt`, log server/client toggles)
- Preprocessor feature defines staged into `confdefs.h` (`_GNU_SOURCE`, `_XOPEN_SOURCE` conditionally, `_ALL_SOURCE`, etc.).

### Dependencies detected/used
- Build tools: `CC`, `CPP`, `AR`, `RANLIB`, `LD`, `NM`, `SED`, `GREP`, `EGREP`, `FGREP`, `jq` (optional fallback to `:`).
- Autotools support files required: `ltmain.sh`, `config.guess`, `config.sub` under `${srcdir}/scripts`.
- Platform probes rely on shell utilities (`uname`, `hostname`, `expr`, `sed`, etc.) and compiler link/compile tests.

### Integration role
This chunk is the configuration gatekeeper for the whole sudo build:
- Validates environment and cache consistency.
- Determines host/build/cross state and both host/build compilers.
- Emits compile-time defines and variables consumed later by `config.status`, generated `Makefile`s, `config.h`, and `pathnames.h`.
- Assembles feature/library object lists (`SUDO_OBJS`, `SUDOERS_OBJS`, `SUDO_LIBS`, `SUDOERS_LIBS`) based on options/probes.

### Risks and footguns
- High-impact flags can weaken security posture (`--disable-authentication`, `--enable-root-sudo=no`, `--enable-env-reset=no`, path/umask changes).
- Mis-set cross/build vars can poison cache and force rebuild (`ac_cache_corrupted` path explicitly errors).
- Script is generated and uses many `eval` paths; manual edits are brittle and likely to be overwritten.
- Option interactions are non-trivial (e.g., OpenSSL/wolfSSL/gcrypt precedence; log client/server toggles affecting lib usage).

### Study notes
- Treat this as generated artifact; primary intent is clearer in `configure.ac`/m4 macros.
- For later chunks, track:
  - where final `LIBS/CFLAGS/LDFLAGS` are concretely assembled,
  - final plugin/log server enablement outcomes,
  - emitted files/substitutions at script end (`config.status` phase).

### Chunk 2: `chunk-bcfa2b077a48-00002-of-00005`

## `sources/base-system/sudo/configure` (chunk `00002/00005`)

### Purpose
This chunk is the core Autoconf/Libtool platform probe section for `sudo` build configuration. It determines toolchain capabilities, shared/static library behavior, dynamic loader semantics, and OS-specific linker/loader flags before finalizing sudo plugin/install-related variables.

### Important symbols and configuration
- Tool discovery and fallbacks:
  - `NM`, `OBJDUMP`, `DLLTOOL`, `RANLIB`, `AR`, `STRIP`, `FILECMD`, `AWK`, `MANIFEST_TOOL`, `DSYMUTIL`, `NMEDIT`, `LIPO`, `OTOOL`, `OTOOL64`.
  - Repeated `ac_cv_*` caches and cross-tool warnings (`using cross tools not prefixed with host triplet`).
- Libtool capability state:
  - `lt_cv_nm_interface`, `lt_cv_sys_global_symbol_pipe`, `lt_cv_deplibs_check_method`.
  - `archive_cmds`, `archive_expsym_cmds`, `module_cmds`, `hardcode_*`, `runpath_var`, `whole_archive_flag_spec`.
  - `enable_shared`, `enable_static`, `pic_mode`, `enable_fast_install`, `can_build_shared`.
- Dynamic loading and dlopen:
  - `lt_cv_dlopen`, `lt_cv_dlopen_libs`, `enable_dlopen`, `enable_dlopen_self`, `enable_dlopen_self_static`.
- Sysroot and command limits:
  - `with_sysroot` -> `lt_sysroot`, `lt_cv_sys_max_cmd_len`.
- Sudo-specific knobs near tail:
  - AIX plugin path handling (`sudoers.a(sudoers.so)`, `sudo_noexec.a(...)`, `sudo_intercept.a(...)`).
  - `--with-libtool`, `--enable-intercept`, `--with-noexec`.
  - If `enable_shared=no`: forces `enable_intercept=no`, `with_noexec=no`, `enable_dlopen=no`, and `LT_LDFLAGS=-static`.
  - Utility/path probes: `SHA1SUM`, `UNAMEPROG`, `TRPROG`, `GROFFPROG`, `MANDOCPROG`, `NROFFPROG`, `MANTYPE`.
  - Host cache safety: aborts if cached host differs (`sudo_cv_prev_host`).

### Dependencies
- External build tools: binutils, compiler driver, `file`, `dd`, `sed`, `awk`, `grep`, `expr`, `sort`, `uniq`, `cmp`, platform-specific tools (`dumpbin`, Apple tooling, manifest tool).
- System/ABI detection via `$host`, `$host_os`, `$host_cpu`, `$build_os`.
- Libtool/autoconf-generated helper functions and cached probe variables.

### Integration role
This chunk is the compatibility and policy gate before actual sudo feature compilation. It translates platform/toolchain reality into:
- linker/compiler flags,
- shared library strategy,
- plugin loading model,
- install-time artifact paths/names,
- and whether intercept/noexec plugins are feasible.

### Risks
- Extremely branch-heavy OS logic can silently mis-detect uncommon toolchains/targets.
- Cross-compilation probes may pass with fallback tools but produce wrong runtime/link behavior.
- Cache reuse across hosts is guarded, but stale partial cache values can still skew probes if not cleaned.
- `enable_shared=no` has major behavior impact (disables intercept/noexec/dlopen); easy to miss.
- Large generated script sections are duplicated/repeated; manual edits are fragile and should be done in `configure.ac`/m4 sources instead.

### Study notes
- Treat this as generated output; trace intent upstream in `configure.ac` and Libtool macros.
- For sudo behavior changes, focus on:
  - the `enable_shared`/`enable_dlopen` interactions,
  - AIX plugin path rewrites,
  - and manpage tool selection (`MANTYPE`).
- Next chunk likely continues platform auth checks (AIX/Solaris/PAM/LAM paths) and feature defines; that is where runtime auth behavior decisions become clearer.

### Chunk 3: `chunk-bcfa2b077a48-00003-of-00005`

## Chunk: `sources/base-system/sudo/configure` (bytes 524288–786432)

### Purpose
This chunk is the core portability/probing section of Sudo’s generated `configure` script. It selects OS-specific behavior, detects toolchain/system capabilities, and emits compile-time defines plus link flags so the same source can build across many Unix variants.

### Important symbols and configuration
- OS dispatch branches (`hpux`, `dec-osf`, `irix`, `linux`, `*bsd`, `darwin`, `sysv*`, etc.) set auth model defaults, manpage sections, preload behavior, and platform flags.
- Auth-related knobs: `shadow_funcs`, `shadow_libs`, `AUTH_EXCL_DEF`, `CHECKSIA`, `with_pam`, `with_bsdauth`, `with_logincap`.
- Link/compile flags: `SUDO_LDFLAGS`, `LDFLAGS`, `LDFLAGS_R`, `LT_LDFLAGS`, `CPPFLAGS`, `LIBS`, `NET_LIBS`.
- Feature macros written to `confdefs.h`: many `HAVE_*` and `HAVE_DECL_*` checks, plus policy macros like `RTLD_PRELOAD_*`, `LOGFAC`, `PUTENV_CONST`, `IOCTL_REQ_CAST`, `_FILE_OFFSET_BITS`, `_TIME_BITS`.
- Fallback mechanism: if libc/platform APIs are missing or broken, it appends replacement objects into `LIBOBJS` and exports compat symbols via `COMPAT_EXP`.
- Optional subsystems toggled here: Python plugin build, OpenSSL/wolfSSL/gcrypt digest backend, zlib, NLS/gettext.

### Dependencies detected in this chunk
- System/security libs by platform: `-lsecurity`, `-lsec`, `-laud`, `-ldb`, `-lprot`, `-lx`, `-lgen`, `-lutil`, `-lproject`, `-lmd`, `-lrt`, `-lpthread`.
- Crypto/TLS options: OpenSSL (`-lssl -lcrypto`) or wolfSSL (`-lwolfssl`), else gcrypt (`-lgcrypt`) or internal sha2 fallback.
- Networking fallbacks: probes for `socket`, `inet_pton`, `inet_ntop`, `getaddrinfo`, `gethostbyname` across `-lsocket`, `-lnsl`, `-linet`, `-lresolv`.
- Tooling/path probes: `awk`, `yacc`, `flex`, `mv`, `sh`, `sendmail`, `vi`, Python interpreter and `python-config`.

### Integration role
- Produces the feature contract consumed by the C code (`config.h`/`confdefs.h` defines), Makefiles, and conditional source selection.
- Decides whether Sudo uses native APIs or internal compatibility implementations for critical primitives (entropy, file/time APIs, path ops, string/time helpers, utmp handling, PTY, process helpers).
- Controls noexec/intercept preload env semantics per platform (`LD_PRELOAD`, `DYLD_INSERT_LIBRARIES`, `_RLD_LIST`, AIX variants).

### Risks and sharp edges
- Cross-compiling can force guesses (or skip runtime tests), increasing false positives/negatives.
- Generated `configure` is dense and repetitive; manual edits are fragile and should be avoided in favor of `configure.ac`/m4 sources.
- Security-sensitive fallbacks (entropy/TLS/noexec preload behavior) depend on probe accuracy; wrong detection can degrade behavior.
- User-supplied library/include paths (`with_libpath`, `enable_openssl`, `enable_nls`, etc.) can alter link order/rpath and produce subtle runtime differences.
- This is a partial chunk (starts/ends mid-block), so some branch context and closing logic are outside view.

### Study notes
- Treat this as generated output; trace intent in `configure.ac` and macro files for maintainable understanding.
- For any platform issue, inspect `config.log` alongside emitted `confdefs.h` and final `LIBOBJS`/`LIBS`.
- Focus review on: auth selection (`AUTH_EXCL_DEF`), preload/noexec path, largefile/year2038 logic, and crypto backend selection, since these have highest runtime/security impact.

### Chunk 4: `chunk-bcfa2b077a48-00004-of-00005`

## Chunk Notes: `sources/base-system/sudo/configure` (bytes 786432–1048576)

### Purpose
This chunk is the core feature-detection and build-policy section of sudo’s generated `configure` script. It decides which auth backends, libraries, platform APIs, plugin-loading mode, and hardening/compiler flags get enabled, then emits `confdefs.h` macros and link/compile variables used by Makefiles and `config.status`.

### Important symbols / configuration knobs
- Feature macros written to `confdefs.h`: e.g. `HAVE_PAM`, `HAVE_KERB5`, `HAVE_HEIMDAL`, `HAVE_LDAP_*`, `HAVE_DLOPEN`, `STATIC_SUDOERS_PLUGIN`, `HAVE_DSO_VISIBILITY`, `HAVE_FALLTHROUGH_ATTRIBUTE`, `HAVE_*` decl/function probes.
- Build/link variables heavily mutated:
  - `CPPFLAGS`, `CFLAGS`, `LDFLAGS`
  - `SUDOERS_LDFLAGS`, `SUDOERS_LIBS`, `SUDO_LIBS`
  - `HARDENING_CFLAGS`, `HARDENING_LDFLAGS`
  - `ASAN_CFLAGS`, `ASAN_LDFLAGS`, `PIE_CFLAGS`, `PIE_LDFLAGS`
  - `AUTH_OBJS`, `COMMON_OBJS`, `LIBOBJS`, `COMPAT_EXP`
- Option-driven branches:
  - `--with/--without-*` for PAM, Kerberos, LDAP, AFS, SecurID, OPIE/SKey, passwd/shadow, etc.
  - `--enable-*` for PIE, sanitizer, fuzzer, hardening, warnings, plugin/static behavior.

### Dependencies and probes in this slice
- Auth/security stacks: PAM, AIX auth, BSD auth, SIA, Kerberos (Heimdal/MIT split), AFS, DCE, S/Key, OPIE, shadow password libs.
- Directory/network/security services: LDAP (+ SASL + optional GSSAPI symbol/header probing), `dl_iterate_phdr`, signal-name/signal-string fallbacks.
- Platform toolchain behavior: PIE/non-PIE, `_FORTIFY_SOURCE` level, stack protector, CET (`-fcf-protection`), AArch64 branch protection, GNU ld hardening flags (`relro`, `now`, `noexecstack`, etc.), Solaris/HP-UX specific linker and visibility paths.
- Runtime/install paths auto-detected and emitted: utmp/log/run/var/iolog/tz dirs and config file search paths.

### Integration role
- Bridges `configure.ac` intent to concrete build artifacts:
  - Defines compile-time macros consumed by C sources.
  - Decides which `.lo/.o` objects and plugins are built/linked.
  - Assembles final flags/libs for sudo core vs sudoers plugin vs compat code.
  - Prepares `ac_config_files` and starts `config.status` generation.

### Risks / maintenance concerns
- High branch complexity: many mutually interacting options; easy to regress portability.
- Generated-file trap: direct edits to `configure` are brittle; durable changes belong in `configure.ac`/m4 macros.
- Cross-compiling limitations: some runtime checks (e.g., PIE “working” tests) degrade to conservative behavior.
- Security/perf tradeoffs: hardening flags are conditional and toolchain-dependent; behavior differs across OS/compiler/linker combinations.
- Legacy backend surface area (AFS/SIA/SecurID/etc.) increases test matrix burden and stale-path risk.

### Study notes
- Treat this as autoconf output; map behavior back to `configure.ac` for real source-of-truth research.
- Useful follow-up index terms in repo: `AUTH_OBJS`, `SUDOERS_LIBS`, `HARDENING_*`, `STATIC_SUDOERS_PLUGIN`, `_PATH_SUDO_*`.
- This chunk also begins the `config.status` script template emission, marking transition from probing to artifact generation.

### Chunk 5: `chunk-bcfa2b077a48-00005-of-00005`

### CHUNK: `sources/base-system/sudo/configure` (bytes `1048576-1095168`)

**Purpose**
- This tail section finalizes `configure` by generating and executing `config.status`, instantiating `CONFIG_FILES`/`CONFIG_HEADERS`/`CONFIG_COMMANDS`, generating `libtool`, and printing a full build-feature summary for Sudo.
- It is mostly Autoconf/Libtool machinery (template substitution, header define expansion, platform conditionals, and post-config warnings).

**Important symbols/configuration**
- Target routing: `ac_config_targets` mapped into `CONFIG_FILES`, `CONFIG_HEADERS`, `CONFIG_COMMANDS`.
- Core generation vars: `CONFIG_STATUS`, `ac_tmp`, `ac_delim`, `ac_vpsub`, `ac_sed_extra`, `configure_input`.
- File/header modes:
  - `:F` = template substitution via `sed` + `awk` (`$ac_tmp/subs.awk`).
  - `:H` = header generation from `confdefs.h` using `$ac_tmp/defines.awk`.
  - `:C` = command hooks (notably `libtool`, `harness` chmod).
- Libtool block: emits many `lt_*`-backed settings (`archive_cmds`, `module_cmds`, `runpath_var`, `hardcode_*`, `sys_lib_search_path_spec`, etc.) and appends `ltmain.sh`.
- Final user-visible config summary includes compiler/link flags, plugin toggles, auth/logging/path options, and OS-specific notes.

**Dependencies**
- Shell/toolchain utilities: `sed`, `awk`, `grep`, `tr`, `mktemp`, `diff`, `mv`, `cp`, `chmod`, `rm`, `mkdir`.
- Input artifacts: `confdefs.h`, template `*.in` files, `ltmain.sh` (from `$ac_aux_dir`), and previously discovered configure vars.
- Platform branches: `host_os`-specific handling (`linux`, `hpux`, `solaris`, `aix`, etc.).

**Integration role**
- This is the handoff from detection logic to concrete build outputs: Makefiles, headers, scripts, and `libtool` are materialized here.
- The emitted summary/warnings communicate effective build posture (e.g., TLS availability, PAM guidance, runtime dir behavior), which downstream packagers/operators rely on.

**Risks**
- Heavy `eval`/quoting complexity (`lt_*` and substitution plumbing) increases fragility and audit difficulty.
- Portability edge cases are actively worked around (CRLF handling, zsh options, mktemp fallback), indicating shell/environment sensitivity.
- Misconfiguration risk:
  - Missing OpenSSL dev libs leaves logsrv transport unencrypted (explicit warning).
  - Nonstandard `rundir` requires boot-time cleanup of timestamp dir.
  - Template `datarootdir` mismatch can silently produce bad paths (warning emitted).

**Study notes**
- Treat this as generated build-system code; prefer editing `configure.ac`/`Makefile.in` sources rather than this file directly.
- For debugging build output issues, follow the `:F/:H/:C` mode flow and inspect generated intermediates in `ac_tmp` plus `config.log`.
- If `libtool` behavior is wrong, inspect `lt_*` values here and the appended `ltmain.sh` provenance.
