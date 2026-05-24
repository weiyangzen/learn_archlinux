# Research: sources/security/gnupg/configure.ac

Source group: `group-026408-dc3c14c4e990`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/configure.ac`

### Purpose
Top-level Autoconf script for GnuPG 2.5.21 that generates `configure`, `config.h`, and many `Makefile`s, while deciding which components/features are compiled based on platform, toolchain, and optional libraries.

### Important Symbols / Configuration
- Versioning/build metadata:
  - `mym4_major/minor/micro`, `mym4_version`, `mym4_revision`, `BUILD_COMMITID`, `BUILD_TIMESTAMP`.
  - Writes `VERSION` via `autogen.sh --find-version`.
- Required dependency version gates:
  - `NEED_GPGRT_VERSION=1.56`, `NEED_LIBGCRYPT_VERSION=1.11.0`, `NEED_LIBASSUAN_VERSION=3.0.0`, `NEED_KSBA_VERSION=1.6.3`, `NEED_NPTH_VERSION=1.2`, etc.
- Build toggles and component switches:
  - `GNUPG_BUILD_PROGRAM(...)` for `gpgsm`, `scdaemon`, `dirmngr`, `keyboxd`, `tpm2d`, `gpgtar`, etc.
  - `--disable-*` flags for `trust-models`, `tofu`, `libdns`, `zip`, `bzip2`, `exec`, `card-support`, `tests`.
- Security/behavior defines:
  - `SECMEM_BUFFER_SIZE`, `AGENT_S2K_CALIBRATION`, `NO_EXEC`, `ENABLE_CARD_SUPPORT`, `USE_TOFU`, `HTTP_USE_NTBTLS`/`HTTP_USE_GNUTLS`.
  - `AH_TOP/AH_BOTTOM` injects many global defaults and platform path constants into `config.h`.
- OS/platform branching:
  - Host-specific behavior for MinGW, Android, Darwin, NetBSD, legacy UNIXes; sets `HAVE_DOSISH_SYSTEM`, `HAVE_W32_SYSTEM`, resolver workarounds, gettext/iconv behavior.

### Dependencies
- Mandatory core libs (hard fail if missing): `libgpg-error/gpgrt`, `libgcrypt`, `libassuan`, `libksba`, `npth`.
- Optional/conditional:
  - TLS: prefer `ntbtls`, fallback `gnutls`.
  - DB: `sqlite3` (controls TOFU and `keyboxd` availability).
  - Smartcard: `libusb` for internal CCID.
  - Compression: `zlib`, `bzip2`.
  - TPM: IBM/Intel TSS stacks (`tss`/`ibmtss` or `tss2-esys`).
  - LDAP/resolver/network libs and sendmail-like MTA.

### Integration Role
- Central build orchestrator for the whole tree:
  - Exports `AC_DEFINE`s used by C sources and shared headers.
  - Exports `AC_SUBST` variables/`AM_CONDITIONAL`s consumed by Automake targets.
  - Controls whether daemons/tools/tests are built, then emits final human-readable configure summary.
  - Generates configuration for many subdirs (`g10`, `agent`, `dirmngr`, `tests`, manifests, docs).

### Risks / Gotchas
- Feature coupling can silently reduce functionality:
  - No `sqlite3` disables TOFU and `keyboxd`.
  - No TLS backend disables `dirmngr`.
  - Missing `libusb` + forced CCID (`--enable-ccid-driver`) becomes hard error.
- Large number of platform conditionals increases regression risk across non-Linux targets.
- Security posture can weaken via build flags (`--disable-exec`, algorithm disables, trust-model toggles) if misused.
- `AH_BOTTOM` hardcoded defaults/path macros are broad-impact and easy to break if edited casually.

### Study Notes
- Read this file as a dependency-and-feature state machine:
  1. Defaults and program enablement.
  2. User options (`AC_ARG_ENABLE/WITH`) mutate states.
  3. Library probes finalize states.
  4. `AM_CONDITIONAL`/`AC_DEFINE` materialize states into build/runtime behavior.
- High-value trace points:
  - `build_dirmngr`, `use_tofu`, `build_keyboxd`, `have_libtss`, `have_libusb`, `use_tls_library`.
- For troubleshooting, compare `configure` summary output with expected features first; it reflects most key state transitions.

