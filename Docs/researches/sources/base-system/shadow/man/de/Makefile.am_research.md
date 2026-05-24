# Research: sources/base-system/shadow/man/de/Makefile.am

Source group: `group-004470-acb3c41ece0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/de/Makefile.am`

**Purpose**
- Automake manifest for installing/distributing German (`de`) man pages in Shadow.
- Sets locale-specific man install directory via `mandir = @mandir@/de`.

**Important symbols / configuration**
- `man_MANS`: primary installed man pages (sections 1/3/5/8) for account/password/group tools.
- `if ENABLE_LASTLOG`: conditionally adds `man8/lastlog.8`.
- `man_nopam`: man pages relevant when PAM is not used (`limits.5`, `login.access.5`, `porttime.5`).
- `if !USE_PAM`: installs `$(man_nopam)` as part of `man_MANS`.
- `EXTRA_DIST`: always distributes `$(man_MANS)` plus `man8/sulogin.8`.
- `if USE_PAM`: still ships `$(man_nopam)` in tarball even when not installed.
- `include ../generate_translations.mak`: pulls shared translation-generation rules/macros.

**Dependencies**
- GNU Autotools/Automake conditionals: `ENABLE_LASTLOG`, `USE_PAM`.
- Configure substitution variable: `@mandir@`.
- Relative include dependency: `../generate_translations.mak`.
- Requires listed man source files to exist under `man1/`, `man3/`, `man5/`, `man8/`.

**Integration role**
- Connects localized documentation to build/install and release packaging logic.
- Keeps distro/archive completeness (`EXTRA_DIST`) separate from runtime install policy (`man_MANS` + conditionals).

**Risks**
- Conditional drift: if build flags (`USE_PAM`, `ENABLE_LASTLOG`) diverge from actual feature set, installed docs may be missing or misleading.
- File list maintenance burden: adding/removing commands requires manual updates here; stale entries can break `make dist`/install steps.
- Translation consistency risk if shared rules in `generate_translations.mak` change expectations.

**Study notes**
- Compare with other locale `man/*/Makefile.am` to detect translation coverage gaps.
- Verify how `sulogin.8` is handled elsewhere since it is in `EXTRA_DIST` but not `man_MANS` here.
- Trace where `ENABLE_LASTLOG` and `USE_PAM` are defined in `configure.ac` for full behavior mapping.

