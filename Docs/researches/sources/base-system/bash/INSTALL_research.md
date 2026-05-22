# Research: sources/base-system/bash/INSTALL

## Purpose
Autotools-centric installation/build guide for Bash: configure, compile, test, install, multi-arch builds, install paths, and feature toggles.

## Important Symbols / Config
- Core flow:
  - `./configure`
  - `make`
  - `make tests` (optional)
  - `make install`
- Build management:
  - cleanup: `make clean`, `make distclean`
  - staging root: `DESTDIR=...`
  - layout overrides: `--prefix`, `--exec-prefix`, make `prefix/exec_prefix`
  - host targeting: `--host=CPU-COMPANY-SYSTEM`
- Notable package/feature flags:
  - `--with-bash-malloc` / `--with-installed-readline[=PREFIX]`
  - `--with-libintl-prefix`, `--with-libiconv-prefix`
  - `--enable-minimal-config`, `--enable-static-link`, `--enable-profiling`
  - many runtime-feature toggles (`--enable-readline`, `--enable-job-control`, `--enable-multibyte`, `--enable-translatable-strings`, etc.)
- Mentions non-configure C preprocessor toggles in `config-top.h`.

## Dependencies
- Requires Autoconf-generated `configure` and GNU make-style build system.
- Depends on optional system libraries (`curses`, gettext/libintl, iconv, readline) depending on selected flags.
- Tied to directory/file outputs listed in `.gitignore` and packaged entries in `MANIFEST`.

## Integration Role
- Primary source for reproducible builds and feature/profile selection by packagers and system integrators.
- Defines how install tree composition includes docs, locales, examples, and loadable builtin headers.

## Risks
- Wrong feature flags can silently alter runtime semantics and script compatibility.
- Linkage choices (e.g., external readline/libintl) can create ABI/version drift versus bundled components.
- Locale and POSIX default toggles (`strict-posix-default`, `xpg-echo-default`) can cause broad behavioral differences.

## Study Notes
- Treat this file as the authoritative knob catalog for build-time Bash behavior.
- For debugging unusual runtime behavior, first audit configure options and generated `config.h`.
