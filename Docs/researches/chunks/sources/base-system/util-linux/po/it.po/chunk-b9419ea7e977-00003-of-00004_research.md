## `sources/base-system/util-linux/po/it.po` (chunk `524288-786432`)

### Purpose
Italian gettext catalog segment for util-linux. This chunk localizes user-facing CLI/help/error text for many `sys-utils`, `term-utils`, and `text-utils` programs (e.g., `ipcs`, `lsipc`, `lscpu`, `mount/umount`, `nsenter/unshare`, `swapon`, `script`, `more`, `column`).

### Important symbols/configuration in this chunk
- Standard PO keys: `msgid`, `msgstr`, source refs (`#: file:line`).
- Flags that matter for correctness:
  - `#, c-format` and `#, no-c-format` (format specifiers must match exactly).
  - plural entries (`msgid_plural` + `msgstr[0/1]`).
  - many `#, fuzzy` entries (translation marked uncertain/stale).
- Maintenance markers:
  - `# FIXME UPSTREAM: unqote` comments.
  - many obsolete entries prefixed with `#~` (historical strings kept for reference).
- Contains many empty `msgstr ""` (untranslated strings).

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and locale runtime loading.
- Tight coupling to upstream C sources through source references and format placeholders (`%d`, `%ju`, `%<PRIu64>`, etc.).

### Integration role
- Part of util-linux i18n pipeline: compiled into binary `.mo` and loaded when `LANG/LC_MESSAGES=it*`.
- Affects help output, diagnostics, and machine-readable/legacy-sensitive messages shown by core system tools.

### Risks
- `fuzzy` or empty translations can degrade UX or fall back to English unexpectedly.
- Placeholder mismatch in `c-format` lines can cause runtime format issues.
- Changes to script-consumed output text (notably `ipcs` compatibility comments) can break downstream parsing expectations.
- Obsolete `#~` clutter may hide real gaps during review.
- Terminology inconsistency across many utilities in one catalog increases maintenance burden.

### Study notes
- Prioritize review of:
  - `c-format` + pluralized entries.
  - `ipcs/lsipc/mount/nsenter/unshare/swapon` sections (high operational impact).
- Run translation QA checks (`msgfmt --check-format`, fuzzy/untranslated reports).
- Track upstream TODO/FIXME notes and reconcile with current source strings after msgmerge updates.
