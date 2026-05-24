# Research: sources/base-system/shadow/man/pl/Makefile.am

Source group: `group-004496-36d5735bb67b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/pl/Makefile.am`

**Purpose**
- Automake fragment defining which Polish (`pl`) man pages are installed/distributed for the `shadow` project.
- Controls conditional inclusion of specific manpages based on build-time options (`ENABLE_LASTLOG`, `USE_PAM`).

**Important symbols / configuration**
- `mandir = @mandir@/pl`  
  - Installs these man pages under the Polish man directory subtree.
- `man_MANS`  
  - Primary installed manpage list (currently “>50% translated” set per comment dated `2012.01.28`).
- `if ENABLE_LASTLOG ... man_MANS += man8/lastlog.8`  
  - Adds `lastlog(8)` docs only when lastlog support is enabled.
- `man_nopam = man5/porttime.5`  
  - Tracks a man page only relevant when PAM is not used.
- `if !USE_PAM ... man_MANS += $(man_nopam)`  
  - Installs `porttime(5)` only in non-PAM builds.
- `EXTRA_DIST = $(man_MANS)` plus conditional PAM branch  
  - Ensures all relevant manpage sources are included in release tarballs, including non-installed conditional files when needed.
- `include ../generate_translations.mak`  
  - Pulls shared translation/manpage generation logic from parent man build system.

**Dependencies**
- GNU Automake conditionals and variables (`if ... endif`, `man_MANS`, `EXTRA_DIST`).
- Autoconf-substituted `@mandir@`.
- Build-time feature flags from configure/build system: `ENABLE_LASTLOG`, `USE_PAM`.
- Included shared make fragment: `../generate_translations.mak`.

**Integration role**
- Part of localized manpage packaging pipeline for `shadow`.
- Keeps installed docs aligned with compiled feature set (PAM vs non-PAM, lastlog enabled/disabled).
- Contributes to distribution completeness (`make dist`) across conditional doc variants.

**Risks / maintenance concerns**
- `EXTRA_DIST = $(man_MANS)` is evaluated with conditionals; subtle omissions can occur if new conditional pages are added without mirroring distro logic.
- Commented translation-threshold policy (“>50% translated”) is historical/manual; may drift from actual translation quality.
- Tight coupling to feature flags means doc install behavior can differ across builds, which can confuse downstream packagers if not documented.

**Study notes**
- Compare this file with other locale `man/*/Makefile.am` files to understand translation coverage strategy consistency.
- Trace `generate_translations.mak` to confirm how translated man sources are generated/validated.
- Verify where `ENABLE_LASTLOG` and `USE_PAM` are defined in `configure.ac`/top-level build files to map exact doc gating behavior.

