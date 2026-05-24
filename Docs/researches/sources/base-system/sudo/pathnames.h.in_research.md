# Research: sources/base-system/sudo/pathnames.h.in

Source group: `group-008226-8def61bdc762`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/config.h.in`

- **Purpose**
  - Autoconf template for generated `config.h`; central compile-time feature/behavior switchboard for `sudo`.
  - Captures platform capability probes, selected security defaults, plugin toggles, and portability shims.

- **Important symbols / configuration**
  - **Policy/security defaults:** `ENV_RESET`, `SECURE_PATH`, `NO_ROOT_SUDO`, `DONT_LEAK_PATH_INFO`, `TRIES_FOR_PASSWORD`, `TIMEOUT`, `PASSWORD_TIMEOUT`, `TIMESTAMP_TYPE`, `SUDO_UMASK`.
  - **Auth/backends:** `HAVE_PAM`, `HAVE_LDAP`, `HAVE_SSSD`, `HAVE_KERB5`, `WITHOUT_PASSWD`, `EXEMPTGROUP`.
  - **Auditing/MAC:** `HAVE_LINUX_AUDIT`, `HAVE_BSM_AUDIT`, `HAVE_SOLARIS_AUDIT`, `HAVE_SELINUX`, `HAVE_APPARMOR`.
  - **Plugin/loading:** `ENABLE_SUDO_PLUGIN_API`, `STATIC_SUDOERS_PLUGIN`, `HAVE_DLOPEN`/`HAVE_SHL_LOAD`, RTLD preload vars.
  - **Portability/compiler layer:** many `HAVE_*` probes, typedef fallbacks (`sig_atomic_t`, `socklen_t`), attribute macros (`sudo_noreturn`, `sudo_printflike`, `FALLTHROUGH`), symbol visibility (`sudo_dso_public`), extension feature macros (`_GNU_SOURCE`, `_DARWIN_C_SOURCE`, etc.).

- **Dependencies**
  - Generated from `configure.ac` via `autoheader`/`configure`.
  - Consumed broadly by C sources and plugins as the canonical capability map.

- **Integration role**
  - Bridges configure-time detection and compile-time code paths.
  - Keeps one source tree portable across Linux/BSD/macOS/Solaris/AIX/HP-UX variants.

- **Risks**
  - Manual edits are fragile (regenerated).
  - Macro drift between `configure.ac` templates and code usage can silently change behavior.
  - Security-sensitive defaults (auth, path handling, mail/log behavior) can be weakened by packaging flags.

- **Study notes**
  - Treat as generated artifact; trace any macro back to `configure.ac` option/check.
  - For behavior debugging, inspect final generated `config.h` in build output, not just `.in`.

---

## `sources/base-system/sudo/configure.ac`

- **Purpose**
  - Master build/configuration script for sudo (Autoconf input).
  - Defines CLI options, defaults, platform-specific logic, feature detection, fallback replacements, and output files/macros.

- **Important symbols / configuration**
  - **Project/init:** `AC_INIT([sudo],[1.9.18])`, `AC_CONFIG_HEADERS([config.h pathnames.h])`.
  - **Large option surface:** `--with-*` and `--enable-*` control auth, logging, paths, plugins, hardening, sanitizer/fuzzer, TLS backend, LDAP/SSSD, SELinux/AppArmor, etc.
  - **Security defaults encoded here:** env reset, secure path, mail behavior, root sudo, auth requirements, timestamp model.
  - **OS-specific branches:** extensive `case "$host"` logic for Solaris/AIX/Linux/BSD/macOS/HP-UX/... adjusting probes, libs, init scripts, preload semantics, auth defaults.
  - **Compatibility engine:** many `AC_CHECK_*` + `AC_LIBOBJ(...)` fallbacks; exports symbols for compat library.
  - **Output wiring:** `AC_SUBST` variables for Makefiles/docs; `SUDO_DEFINE_*` macros for `config.h/pathnames.h`; final configure summary report.

- **Dependencies**
  - Autoconf, libtool, m4 macros (including custom `SUDO_*` and `AX_*` macros), system toolchain/utilities.
  - Drives generation of `configure`, `config.h.in`, `pathnames.h`, multiple `Makefile`s.

- **Integration role**
  - Source of truth for build-time behavior across repo.
  - Feeds both runtime defaults (via compiled macros/path defines) and packaging/install layout.

- **Risks**
  - High complexity: option interactions and host-condition branches can regress edge platforms.
  - Security-impacting knobs are easy to mis-set in distro builds.
  - Cross-compile assumptions (some tests skipped/assumed) can produce subtle mismatches.
  - Template maintenance burden: new macros must stay aligned with `AH_TEMPLATE`/usage.

- **Study notes**
  - Best read by theme: auth, logging, preload/intercept, crypto/TLS, OS branches, fallback funcs.
  - When investigating a macro/path, follow chain: `AC_ARG_*` -> `AC_DEFINE/SUDO_DEFINE_*` -> generated header -> source usage.
  - The end-of-config summary is a practical checklist for validating expected build posture.

---

## `sources/base-system/sudo/pathnames.h.in`

- **Purpose**
  - Template for generated `pathnames.h`; centralizes filesystem/program path constants used by sudo components.

- **Important symbols / configuration**
  - Baseline path defaults: `_PATH_DEV`, `_PATH_TTY`, `_PATH_DEVNULL`, `_PATH_DEFPATH`, `_PATH_STDPATH`, temp dirs.
  - Configure-controlled path macros (mostly `#undef` placeholders): `_PATH_SUDO_CONF`, `_PATH_SUDOERS`, `_PATH_SUDO_LOGFILE`, `_PATH_SUDO_PLUGIN_DIR`, `_PATH_SUDO_NOEXEC`, `_PATH_SUDO_INTERCEPT`, `_PATH_LDAP_CONF`, `_PATH_SSSD_CONF`, etc.
  - OS-specific nuance: `_PATH_ENVIRONMENT` on AIX/Linux without PAM; `_PATH_SUDO_BSHELL` override on AIX.

- **Dependencies**
  - Optionally uses system headers (`<paths.h>`, `<maillock.h>`) for native path constants.
  - Values are injected from `configure.ac`/Makefile substitutions.

- **Integration role**
  - Decouples source code from hardcoded distro/OS paths.
  - Enables packaging- and platform-specific layout without invasive source changes.

- **Risks**
  - Incorrect path substitutions can break auth, logging, plugin loading, or policy file discovery.
  - Search-path style macros (e.g., config file lists, device search paths) can alter precedence/security expectations.
  - As with other `.in` files, manual edits can be overwritten.

- **Study notes**
  - Distinguish compile-time defaults here from runtime overrides in config files/environment.
  - Validate generated `pathnames.h` against install layout and packaging policy during integration testing.

