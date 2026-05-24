# Research: sources/base-system/glibc/po/Makefile

Source group: `group-002512-456eeb88a23b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/po/.gitignore`
- **Purpose:** Keeps generated localization artifacts out of VCS in `po/`.
- **Important symbols/config:**
  - `*.mo` ignores compiled gettext binary catalogs.
  - `libc.pot.files` ignores generated source-file list used for POT extraction.
- **Dependencies/integration:** Matches outputs created by `po/Makefile` rules (`%.mo`, `libc.pot.files`), so it supports clean rebuild workflows.
- **Risks:** Broad `*.mo` ignore can hide manually dropped test artifacts in this directory.
- **Study notes:** This file is tightly coupled to the generation rules in `po/Makefile`; changes in generated filenames should update both.

## FILE: `sources/base-system/glibc/po/Makefile`
- **Purpose:** Build, install, and refresh glibc translation catalogs (`libc` text domain).
- **Important symbols/configuration:**
  - `BROKEN_LINGUAS`: manual exclusion list for bad `.po` files.
  - `ALL_LINGUAS`: auto-discovered from `*.po`, minus broken ones.
  - `LINGUAS`: install/build subset override (supports prefix filtering).
  - `domainname = libc`: must match `../locale/SYS_libc.c`.
  - `mo-installed` / `install-others`: install path pattern and install set.
  - `generated += $(ALL_LINGUAS:%=%.mo)`: marks compiled catalogs as generated.
- **Key rules:**
  - `libc.pot`: builds template from `pot.header` + extracted strings via `xgettext` (C/C++/shell split handling, including `.ksh` pass).
  - `libc.pot.files`: generated via `scripts/list-sources.sh` + `sed` filter (`po-sed-cmd`) to include relevant source suffixes and drop `tst-*`.
  - `$(objpfx)%.mo: %.po`: compiles catalogs with `msgfmt`.
  - `update-translations`: fetches upstream TP `.po`, merges (`msgmerge`), prunes untranslated/fuzzy/obsolete (`msgattrib`).
- **Dependencies:** `../Makeconfig`, `../Rules`, gettext toolchain (`xgettext`, `msgfmt`, `msgmerge`, `msgattrib`), shell utilities (`sed`, `grep`, `date`, `wget`), and `scripts/list-sources.sh`.
- **Integration role:** Bridge between source strings across glibc and runtime-installed locale catalogs under `$(inst_localedir)/*/LC_MESSAGES/libc.mo`.
- **Risks:**
  - Network-dependent `update-translations` is non-reproducible and trust-sensitive.
  - Timestamped POT header can create noisy diffs.
  - Suffix-based include filter may miss new source types if conventions change.
- **Study notes:** Verify `LINGUAS` filtering semantics and `objdir/inst_localedir` definitions in parent build config when debugging missing installs.

## FILE: `sources/base-system/glibc/po/ar.po`
- **Purpose:** Arabic translation catalog for glibc runtime/user-facing diagnostics and help text.
- **Important symbols/configuration:**
  - Header metadata: `Project-Id-Version: libc 2.42.9000`, UTF-8, Arabic locale code `Language: ar`.
  - `Plural-Forms: nplurals=6; ...` (critical for Arabic plural handling).
  - Contains many `c-format`/`sh-format` entries requiring placeholder fidelity.
- **Dependencies:** Consumes msgids extracted into `libc.pot`; compiled to `ar.mo` by `msgfmt`; installed under libc gettext domain.
- **Integration role:** Localizes output across broad glibc components (`argp`, `elf`, `iconv`, `locale`, `nscd`, `nss`, `timezone`, `sunrpc`, signal/error strings, etc.).
- **Risks:**
  - Format-string breakage risk if `%` placeholders/order diverge.
  - Large surface area increases drift risk against evolving `libc.pot`.
  - Some terminology consistency issues are likely in a file this size and scope.
- **Study notes:** Validate with strict checks (`msgfmt --check-format`), then diff against current POT to detect stale/untranslated/fuzzy entries before release.

