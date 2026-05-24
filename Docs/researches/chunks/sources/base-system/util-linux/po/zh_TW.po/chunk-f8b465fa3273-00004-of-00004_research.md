## `sources/base-system/util-linux/po/zh_TW.po` (chunk `f8b465fa3273-00004-of-00004`)

### Purpose
This chunk is Traditional Chinese (`zh_TW`) localization data for util-linux, in GNU gettext PO format.  
It is dominated by **obsolete entries** (`#~`) and many **fuzzy** translations, covering legacy/help/error strings for many tools (`mount`, `umount`, `fdisk/sfdisk/cfdisk`, `swapon/swapoff`, `hwclock`, `logger`, `hexdump`, etc.).

### Important symbols / configuration
- `msgid` / `msgstr`: source string and translated string.
- `#~`: obsolete/deactivated translation entries retained for history.
- `#, fuzzy`: translation marked uncertain/outdated by gettext workflow.
- Format placeholders (`%s`, `%d`, `%llu`, `%1$s` etc.) and escaped newlines are heavily used and must stay structurally aligned.
- Numerous CLI usage blocks and manpage refs (`foo(1)`, `foo(8)`), including option lists.

### Dependencies
- GNU gettext PO toolchain (extract/update/merge/compile flow).
- util-linux command sources that emit these message IDs.
- Locale loading at runtime via standard libc/gettext mechanisms.

### Integration role
- Provides zh_TW user-facing text for util-linux binaries.
- This chunk appears to be largely archival compatibility text rather than active strings, but still important for translation history and merge behavior.

### Risks
- High chance of stale/inaccurate UX due to many `fuzzy` + obsolete entries.
- Placeholder mismatch risk can cause runtime formatting issues if reactivated incorrectly.
- Some translations appear linguistically awkward or machine-like; potential clarity problems if promoted to active entries.
- Legacy option/help text may not match current command behavior if reused.

### Study notes
- Treat this chunk as mostly **historical translation residue**.
- If modernizing zh_TW locale quality, prioritize:
  1. Active (non-`#~`) entries first.
  2. Placeholder validation (`msgfmt --check-format`).
  3. Consistency pass for command options/manpage references.
- Useful signals for future cleanup: repeated legacy fdisk/mount messaging blocks and deprecated command usage text.
