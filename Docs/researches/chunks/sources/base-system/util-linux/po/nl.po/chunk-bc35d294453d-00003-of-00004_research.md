## CHUNK Notes — `sources/base-system/util-linux/po/nl.po` (bytes 524288–786432)

### Purpose
This chunk is a Dutch (`nl`) gettext catalog segment for `util-linux`, covering many `sys-utils/*` and `term-utils/*` commands (for example `eject`, `fallocate`, `flock`, `mount`, `umount`, `nsenter`, `unshare`, `script`, `setpriv`, `lscpu`, `swapon`, `agetty`).

### Important symbols/configuration
- `msgid` / `msgstr`: source English string to Dutch translation mapping.
- Source mapping comments like `#: sys-utils/mount.c:560` tie entries to exact C call sites.
- Flags:
  - `c-format`: requires placeholder-safe translations (`%s`, `%ju`, `%<PRId64>`, etc.).
  - `fuzzy`: translation likely stale/unreviewed.
  - plural forms: `msgid_plural` + `msgstr[0|1]`.
- Translator notes and TODO markers appear (`# FIXME: backtick`, punctuation/style consistency notes).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) for extraction/merge/validation/compile.
- `util-linux` C sources that emit these messages.
- Runtime locale selection (`LANG`, `LC_MESSAGES`) determines whether this catalog is used.

### Integration role
- This file feeds localized CLI UX in packaged `util-linux` binaries.
- It is part of release QA for i18n correctness, especially after option/help-text changes in upstream commands.

### Risks observed in this chunk
- Multiple `fuzzy` entries and some empty `msgstr` values indicate incomplete localization.
- Format-string-heavy entries risk runtime format errors if placeholders diverge from `msgid`.
- Several option/help strings changed upstream (`--wait`, `--nb`, new namespace/mount/setpriv options); stale translations may mislead users.
- Inconsistent quoting/terminology and minor typos reduce clarity, even when technically functional.

### Study notes / follow-up
- Prioritize `msgfmt --check --check-format` on `nl.po`.
- Triage all `fuzzy` entries by command criticality (`mount/umount`, `setpriv`, `unshare`, `nsenter` first).
- Review untranslated new feature surfaces (ID-mapped mounts, RTC params, Landlock/setpriv additions, newer `script`/`irqtop` options).
- Normalize translator style issues flagged by `FIXME` comments (quotes/backticks, wording consistency).
