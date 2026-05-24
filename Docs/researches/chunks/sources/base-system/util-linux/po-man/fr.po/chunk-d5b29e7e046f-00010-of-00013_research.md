## `sources/base-system/util-linux/po-man/fr.po` (chunk `chunk-d5b29e7e046f-00010-of-00013`)

### Purpose
This chunk is French localization content for util-linux manpages, mostly **obsolete entries** (`#~`) and some **fuzzy-marked** translations. It preserves historical translations for many command docs (`cfdisk`, `chcpu`, `chrt`, `ctrlaltdel`, `dmesg`, `fallocate`, `fdisk`, `findmnt`, `flock`, `fsck*`, `fstrim`, `getopt`, `hwclock`, etc.).

### Important symbols / configuration
- `msgid` / `msgstr`: source/translated strings.
- `#~`: obsolete/deactivated catalog entries (kept for history, usually not emitted).
- `#, fuzzy`: translation needs review.
- Manpage markup embedded in strings:
  - `B<...>`, `I<...>` (bold/italic macros)
  - `E<...>` roff escapes/macros (e.g., links/mail macros)
  - escaped apostrophes and backslashes (`\\(aq`, `\\(rsx...`).
- Contains command options and env vars in doc text (e.g., `LIBFDISK_DEBUG`, `FDISK_DEBUG`, `GETOPT_COMPATIBLE`, `POSIXLY_CORRECT`, `PATH`).

### Dependencies
- GNU gettext toolchain (`msgmerge`, `msgfmt`) and PO parsing rules.
- util-linux manpage localization pipeline (po-based manpage generation/validation).
- roff/man formatter behavior, since markup is embedded in translatable strings.

### Integration role
- Feeds French manpage output for util-linux documentation.
- Even when obsolete, entries help translators recover/port prior wording during updates.

### Risks
- High stale-content risk: many entries are obsolete and may not match current upstream man text.
- Formatting fragility: incorrect roff escapes/markup can break rendered manpages.
- Semantic drift in safety-critical docs (partitioning/fs tools) can mislead users.
- Mixed old/new phrasing across commands can reduce consistency.

### Study notes
- Treat this chunk as **historical translation state**, not authoritative active output.
- For actionable review, prioritize non-`#~` entries elsewhere in the file.
- If updating, validate:
  - fuzzy strings,
  - roff macro correctness,
  - command/option names preserved verbatim.
