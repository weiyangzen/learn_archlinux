# Research: sources/base-system/shadow/man/uk/Makefile.am

Source group: `group-004508-cbb1d37db8e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/uk/Makefile.am`

**Purpose**
- Automake manifest for installing Ukrainian (`uk`) Shadow man pages under `@mandir@/uk`.
- Controls which translated manpages are installed vs only distributed, based on build-time feature flags.

**Important symbols/configuration**
- `mandir = @mandir@/uk`: install root for this locale’s man pages.
- `man_MANS`: primary install set (sections 1/3/5/8) for account/user/group tools (`passwd`, `useradd`, `groupmod`, etc.).
- `if ENABLE_LASTLOG`: conditionally installs `man8/lastlog.8`.
- `man_nopam`: docs relevant to non-PAM auth paths (`login.access.5`, `porttime.5`).
- `if !USE_PAM`: adds `$(man_nopam)` to installed man pages.
- `EXTRA_DIST`: always ships listed files in source tarballs; includes `man8/sulogin.8` even when not in `man_MANS`.
- `if USE_PAM`: keeps `man_nopam` in distribution only (not installed).
- `include ../generate_translations.mak`: pulls shared translation-generation rules/macros from parent dir.

**Dependencies**
- GNU Autotools/Automake conditionals and variables (`USE_PAM`, `ENABLE_LASTLOG`) defined by configure-time logic.
- Upstream file layout (`man1/`, `man3/`, `man5/`, `man8/`) and shared translation build machinery in `generate_translations.mak`.

**Integration role**
- Locale-specific leaf in the Shadow docs build: aligns Ukrainian manpage install/distribution behavior with feature toggles used globally in Shadow.
- Ensures packaging correctness: what users see installed matches enabled authentication/accounting features.

**Risks**
- Drift risk if files are added/renamed elsewhere but not updated here (missing install/dist entries).
- Conditional mismatch risk: wrong `USE_PAM`/`ENABLE_LASTLOG` definitions can cause missing docs or docs for disabled features.
- `sulogin.8` is distributed but not installed via `man_MANS`; if intentional policy changes, this can become inconsistent.

**Study notes**
- Compare with other locale `man/*/Makefile.am` files to detect translation coverage gaps.
- Trace where `USE_PAM` and `ENABLE_LASTLOG` are set in `configure.ac`/`m4` to understand final install matrix.
- Inspect `../generate_translations.mak` for generation/update workflow and whether `EXTRA_DIST` needs manual sync.

