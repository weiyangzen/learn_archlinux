# Research: sources/base-system/shadow/man/ja/Makefile.am

Source group: `group-004486-c06082b27d1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/ja/Makefile.am`

**Purpose**
- Automake manifest for installing Japanese (`ja`) man pages in the Shadow package.
- Defines which man pages are installed vs only distributed, with conditional inclusion based on PAM/lastlog build options.

**Important symbols / configuration**
- `mandir = @mandir@/ja`: install target root for Japanese man pages.
- `man_MANS`: primary install list (sections `1`, `5`, `8`) for account/user/group/admin tools.
- `if ENABLE_LASTLOG ... man_MANS += man8/lastlog.8`: adds `lastlog` man page only when lastlog support is enabled.
- `man_nopam`: PAM-related access/limits docs grouped separately.
- `if !USE_PAM ... man_MANS += $(man_nopam)`: install `man_nopam` only in non-PAM builds.
- `EXTRA_DIST`: files shipped in source tarball even if not installed in current config.
  - Always includes `$(man_MANS)`, `man3/shadow.3`, `man8/sulogin.8`.
  - `if USE_PAM ... EXTRA_DIST += $(man_nopam)`: for PAM builds, non-installed `man_nopam` pages are still distributed.

**Dependencies**
- Automake conditionals: `ENABLE_LASTLOG`, `USE_PAM` must be defined by `configure.ac`/build system.
- Uses `@mandir@` substitution from Autoconf.
- Depends on listed man page files existing at stated relative paths.

**Integration role**
- Acts as locale-specific documentation packaging logic within `shadow/man/ja`.
- Keeps installed docs aligned with feature set (PAM vs non-PAM, lastlog on/off) while preserving complete source distribution.

**Risks / maintenance concerns**
- Conditional lists can drift from real feature behavior if build flags or file sets change.
- `EXTRA_DIST` tied to `$(man_MANS)` means install list edits also affect distribution; accidental omissions can remove docs from tarballs.
- Missing referenced man files cause build/package failures.

**Study notes**
- Compare with other locale `man/*/Makefile.am` files to detect consistency gaps.
- Verify where `ENABLE_LASTLOG` and `USE_PAM` are defined to understand full documentation matrix.
- Check whether `man3/shadow.3` and `man8/sulogin.8` are intentionally non-installed in this locale build path.

