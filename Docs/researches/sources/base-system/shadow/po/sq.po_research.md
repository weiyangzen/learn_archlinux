# Research: sources/base-system/shadow/po/sq.po

Source group: `group-004532-03a346a88a1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/po/sk.po`
- **Purpose**: Slovak gettext catalog for `shadow` user/group/account-management tools (login/passwd/useradd/usermod/group* etc.), mapping `msgid` runtime strings to Slovak `msgstr`.
- **Important symbols/config**:
  - PO header metadata is old (`PO-Revision-Date: 2011-11-26`) vs template date `POT-Creation-Date: 2025-12-30`.
  - `Plural-Forms: nplurals=3; ...` defines Slovak plural selection for `msgid_plural` entries.
  - Many entries are marked `#, fuzzy`; many newer messages are untranslated (`msgstr ""`), especially around SELinux/subuid/subgid/BTRFS/chroot/new CLI options.
  - Contains obsolete historical entries (`#~ msgid ...`) retained for translator reference.
- **Dependencies**: GNU gettext toolchain (`msgfmt`, `msgmerge`), plus source strings extracted from shadow C code (`c-format` entries must preserve format specifiers like `%s`, `%lu`, `%jd`).
- **Integration role**: Compiled into locale catalogs and loaded by shadow binaries at runtime for Slovak UI/errors/help text.
- **Risks**:
  - Stale catalog likely causes mixed Slovak/English output.
  - Fuzzy translations can be semantically wrong for security-sensitive prompts/options.
  - Placeholder mismatch risk in `c-format` strings if edits are incorrect (build-time checkable with `msgfmt -c`).
- **Study notes**:
  - Prioritize untranslated/fuzzy entries for high-impact commands (`passwd`, `login`, `useradd`, `usermod`, `su`).
  - Validate plural/c-format correctness with strict gettext checks before release.
  - Review obsolete entries only as migration hints; do not treat as active translations.

### `sources/base-system/shadow/po/sq.po`
- **Purpose**: Albanian gettext catalog for the same shadow utilities.
- **Important symbols/config**:
  - Very old metadata (`PO-Revision-Date: 2004-11-20`, `Project-Id-Version: shadow 4.0.3`) against `POT-Creation-Date: 2025-12-30`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Large portion of catalog is untranslated (`msgstr ""`), with frequent `fuzzy` flags; several fuzzy strings appear to reuse unrelated text.
- **Dependencies**: Same gettext pipeline and `c-format` constraints as other `.po` files.
- **Integration role**: Albanian runtime localization; currently likely falls back heavily to English due to missing translations.
- **Risks**:
  - Incomplete localization harms usability and can obscure operational/security messages.
  - Fuzzy carry-over translations may be misleading.
  - Legacy translation style may not match current command semantics/options.
- **Study notes**:
  - Treat this as a backlog-heavy locale needing broad refresh from current POT.
  - Start with auth/account lifecycle/error paths, then command help text.
  - Run `msgfmt --check --statistics` regularly to track completion and format safety.

### `sources/base-system/shadow/po/stats`
- **Purpose**: Small QA script that prints per-language translation statistics for locales listed in `LINGUAS`.
- **Important symbols/config**:
  - `LANG=C` forces predictable English `msgfmt --statistics` output for parsing.
  - Iterates languages from `LINGUAS`, runs `msgfmt -c --statistics -o /dev/null $i.po`, then parses counts via `awk`.
  - Output header columns: `translated`, `fuzzy`, `untranslated`.
- **Dependencies**: POSIX `sh`, `msgfmt` (gettext), `awk`, `LINGUAS`, and corresponding `*.po` files.
- **Integration role**: Maintainer-facing reporting/health check for translation completeness and syntax validity.
- **Risks**:
  - Parsing is fragile to `msgfmt` output format changes.
  - If `msgfmt` omits zero-count categories, `$1 $2 $3`-based extraction can misalign or hide zeros.
  - `for i in $(cat LINGUAS | xargs)` relies on simple tokenization; nonstandard whitespace/comments in `LINGUAS` could break.
- **Study notes**:
  - Consider more robust parsing (explicit regex for numeric groups, defaulting missing counts to `0`).
  - Keep `-c` check: it catches format/plural issues early.
  - Use this script as a quick gate before packaging/release.

