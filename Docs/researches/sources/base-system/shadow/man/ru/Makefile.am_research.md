# Research: sources/base-system/shadow/man/ru/Makefile.am

Source group: `group-004502-c2fd3627866a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/ru/Makefile.am`

**Purpose**
- Automake manifest for installing Russian (`ru`) shadow man pages.
- Defines which localized man pages are installed vs only distributed, with feature-conditional behavior.

**Important symbols / configuration**
- `mandir = @mandir@/ru`: install target under Russian manpath.
- `man_MANS`: primary install list (`man1`, `man3`, `man5`, `man8` pages).
- `if ENABLE_LASTLOG ...`: conditionally adds `man8/lastlog.8` to installed pages.
- `man_nopam`: man pages relevant when PAM is not used (`limits.5`, `login.access.5`, `porttime.5`).
- `if !USE_PAM ...`: installs `$(man_nopam)` only in non-PAM builds.
- `EXTRA_DIST`: always distribute `$(man_MANS)` plus `man8/sulogin.8`.
- `if USE_PAM ... EXTRA_DIST += $(man_nopam)`: ensures non-installed PAM-incompatible docs are still shipped in source tarballs.
- `include ../generate_translations.mak`: hooks shared translation-generation logic.

**Dependencies**
- GNU Automake conditionals/macros: `ENABLE_LASTLOG`, `USE_PAM`, `@mandir@`.
- Referenced files must exist under `man1/`, `man3/`, `man5/`, `man8/`.
- Relies on sibling make fragment `../generate_translations.mak`.

**Integration role**
- Sits in shadow’s localized docs build/install pipeline.
- Encodes policy: install docs matching enabled features, but keep broader docs in distribution artifacts.

**Risks / maintenance concerns**
- Conditional doc drift: installed docs may diverge from actual build features if conditionals are misconfigured.
- Manifest fragility: missing/renamed man files will break packaging/install steps.
- `EXTRA_DIST` coupling to `man_MANS` means edits to install list also affect source distribution content.

**Study notes**
- Compare with other locale `man/*/Makefile.am` files to confirm consistent conditional patterns.
- Verify how `generate_translations.mak` transforms or validates translated man pages.
- Check top-level `configure.ac` for exact definitions of `ENABLE_LASTLOG` and `USE_PAM`.

