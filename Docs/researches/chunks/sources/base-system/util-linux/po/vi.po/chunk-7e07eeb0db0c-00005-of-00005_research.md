## Chunk `chunk-7e07eeb0db0c-00005-of-00005` (`sources/base-system/util-linux/po/vi.po`, bytes `1048576-1147979`)

### Purpose
This chunk is a **Vietnamese gettext catalog segment** for util-linux, and this specific region is dominated by **obsolete translations** (`#~ msgid` / `#~ msgstr`) of CLI help, usage, warnings, and runtime errors across many utilities (`fsck`, `mount`, `umount`, `fdisk`, `losetup`, `hwclock`, `login`, `shutdown`, etc.).

### Important symbols / configuration
- `#~` prefix: marks entries as **obsolete** (removed from active POT); typically ignored for runtime catalogs.
- `msgid` / `msgstr`: source English string and Vietnamese translation.
- Format placeholders are frequent and critical: `%s`, `%d`, `%ld`, `%m`, `%<PRIu64>`, escaped newlines.
- Content type is mostly:
  - option/help blocks (`Usage:`, `Options:`),
  - safety warnings (partition-table destruction, shutdown notices),
  - syscall/runtime errors (`fork`, `exec`, `ioctl`, `malloc`, `stat`).

### Dependencies
- GNU gettext PO workflow (`xgettext`, `msgmerge`, `msgfmt`).
- util-linux command sources that emit these exact `msgid` strings.
- Locale/NLS runtime (`LANG=vi_*`, compiled `.mo` catalogs).

### Integration role
- Historical translation memory for Vietnamese localization.
- Even though obsolete, these entries can aid translators when strings reappear.
- Active user-facing behavior depends only on non-obsolete entries compiled into `.mo`; this chunk is mostly archival unless reactivated.

### Risks
- Placeholder mismatch risk if obsolete entries are revived without validation.
- Translation quality inconsistency exists (terminology drift, awkward phrasing, occasional typo/grammar issues).
- High-impact warning text (disk/partition/shutdown) may be semantically weakened if reused unreviewed.
- Mixed legacy scope suggests strings may come from deprecated/removed utilities; blindly restoring them can create stale UX.

### Study notes
- This final chunk appears to be a **legacy-heavy tail** of `vi.po`.
- For maintenance, prioritize:
  - placeholder integrity checks (`msgfmt --check-format`),
  - pruning or re-review of obsolete blocks,
  - consistency pass on critical operational/safety messages.
