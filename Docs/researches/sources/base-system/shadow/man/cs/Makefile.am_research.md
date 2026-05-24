# Research: sources/base-system/shadow/man/cs/Makefile.am

Source group: `group-004465-dbfed5943b75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/cs/Makefile.am`

**Purpose**
- Automake fragment defining installation of Czech (`cs`) man pages for the `shadow` package.
- Redirects man-page install location to a language-specific subdirectory.

**Important symbols / configuration**
- `mandir = @mandir@/cs`
  - Overrides default man directory to append `/cs`, using the configured `@mandir@` substitution from `configure`.
- `man_MANS = ...`
  - Declares the man pages to install (sections 1, 5, 8), including `gpasswd`, `groupadd/groupdel/groupmod`, `faillog`, `shadow`, `passwd`, `su`, `vipw`, etc.

**Dependencies**
- GNU Automake variable conventions (`man_MANS`, `mandir`).
- Autoconf substitution for `@mandir@`.
- Presence of listed manpage source files under the referenced relative paths (`man1/`, `man5/`, `man8/`).

**Integration role**
- Part of localized documentation packaging for `shadow`.
- Ensures Czech manuals are installed separately from default-language man pages, enabling locale-aware man lookup.

**Risks / maintenance concerns**
- Missing or renamed listed files will break build/install targets.
- If upstream manpage set changes and this list is not updated, Czech docs can become incomplete or inconsistent.
- Hardcoded `/cs` assumes this Makefile is specific to Czech; reuse for other locales requires duplication or templating.

**Study notes**
- Compare with sibling locale `Makefile.am` files to detect translation coverage gaps.
- Verify whether `man_MANS` list matches current commands/features in this `shadow` version.
- Check install behavior with `make install DESTDIR=...` to confirm final path resolution under configured `mandir`.

