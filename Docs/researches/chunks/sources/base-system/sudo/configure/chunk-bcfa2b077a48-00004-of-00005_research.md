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
