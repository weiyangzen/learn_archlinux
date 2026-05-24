## File: `sources/base-system/util-linux/po/sv.po` (chunk `00003/00004`)

### Purpose
This chunk is part of the Swedish gettext catalog for `util-linux`. It localizes CLI help, diagnostics, and runtime status output for many tools (for example `eject`, `fallocate`, `flock`, `hwclock`, `ipc*`, `lscpu`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon`, `script`, `agetty`, `setterm`).

### Important symbols/configuration
- `msgid` / `msgstr`: source English strings mapped to Swedish.
- `#:` source references: tie each string to exact C files/lines (for translator traceability).
- `#, c-format`: format-string contract must be preserved (`%s`, `%d`, `PRI*` macros, ordering).
- `#, fuzzy`: marks uncertain/outdated translations needing review.
- Plural entries (`msgid_plural`, `msgstr[0]`, `msgstr[1]`) are present and must align with Swedish plural rules.
- Some entries in this chunk are untranslated (`msgstr ""`) or partially stale.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale runtime loading.
- Tight dependency on upstream `util-linux` source strings; option text changes in C code require PO updates.
- Runtime dependency on correct format placeholders and escaping from libc/printf behavior.

### Integration role
- This file is a cross-cutting UX layer for nearly all `util-linux` binaries.
- It affects installer/live-system usability, debugging clarity, and admin safety for Swedish-speaking users.
- Because messages include command usage and operational errors, translation quality directly influences operator actions.

### Risks observed in this chunk
- `fuzzy` entries indicate potential drift from current CLI semantics.
- Empty `msgstr` entries mean fallback to English in localized sessions.
- High-risk areas are `c-format` lines: placeholder mismatch can cause runtime formatting errors or wrong output.
- Terminology inconsistency appears in places (for example mixed wording for similar concepts, and at least one apparent typo like `SCIS-utmatning` where `SCSI` is expected).
- Option/help text evolves quickly (examples: new flags in `mount`, `flock`, `irqtop`, `setpriv`, `unshare`); stale translations can mislead users.

### Study notes
- Prioritize QA on `#, fuzzy` and empty `msgstr` entries first.
- Run `msgfmt --check-format` and targeted smoke tests for commands with many `c-format` strings (`hwclock`, `lscpu`, `mount`, `setpriv`, `script`).
- Compare source-referenced command help blocks against current upstream options to catch semantic drift.
- Normalize repeated technical terms (namespace, mount, lock, timeout, capability) for consistency across tools.
