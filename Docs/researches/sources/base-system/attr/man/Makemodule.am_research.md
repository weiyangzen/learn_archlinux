# Research: `sources/base-system/attr/man/Makemodule.am`

## Purpose
This Automake module wires manpage submodules (`man1`, `man3`) and defines a custom `install-data-hook` that creates additional manpage symlinks for commands/interfaces documented under alternate names.

## Important symbols and config
- `include man/man1/Makemodule.am` and `include man/man3/Makemodule.am`
- `install-data-hook`: post-install hook executed during `make install-data`
- Build/install variables used:
  - `DESTDIR`, `mandir`
  - `dist_man_MANS` (installed manpage file list)
  - `AWK`, `SED`, `LN_S`
- Parsing logic:
  - Reads each installed man page and extracts aliases from the `.SH NAME` / `.Sh NAME` section
  - Normalizes aliases by stripping `.Nm`, commas, formatting escapes, and description text after `\-`
  - Creates `man<section>/<alias>.<section>` symlinks pointing to the canonical file

## Dependencies
- Automake/GNU make hook semantics (`install-data-hook`)
- Shell utilities: `awk`, `sed`, POSIX shell parameter expansion
- Existing manpage structure from included `man1` and `man3` submodules

## Integration role
- Sits at the man documentation packaging layer of `attr`.
- Ensures users can access docs via all documented interface names, not just the canonical man filename.
- Runs after man files are installed into `$(DESTDIR)$(mandir)`.

## Risks and edge cases
- NAME-section parsing is format-sensitive; unusual macro ordering or multiline formatting may miss aliases.
- Uses backtick command substitution and lightweight text cleanup; fragile against uncommon roff escape patterns.
- Alias conflicts are silently skipped when target already exists (`[ -e "$ln" ] && continue`).
- Relies on `dist_man_MANS` completeness; omitted man files will not receive alias symlinks.

## Study notes
- The script is defensive (`set -e`) and avoids overwriting existing links.
- Section is derived from filename extension, so file naming correctness controls destination directory.
- This is a packaging usability improvement rather than a core runtime component.
