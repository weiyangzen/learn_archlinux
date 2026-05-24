## File: `sources/base-system/util-linux/po/hr.po` (chunk `00003/00004`)

### Purpose
Croatian (`hr`) gettext catalog for `util-linux`, mapping English `msgid` UI/help/error strings to localized `msgstr` text. This chunk is heavily focused on `sys-utils/*` and some `term-utils/*` commands.

### Important symbols / configuration
- PO structure elements in use:
  - Source references: `#: sys-utils/<tool>.c:<line>`
  - Translation pairs: `msgid` / `msgstr`
  - Plurals: `msgid_plural` with `msgstr[0..2]`
  - Quality flags: `#, fuzzy`
  - Format constraints: `#, c-format`
- A few entries in this chunk appear untranslated (`msgstr ""`) or fuzzy, indicating pending localization updates.
- Option/help text includes many newer CLI flags (for example around namespace, IRQ, mount, Landlock, annotations), showing message catalog evolution with upstream feature growth.

### Dependencies
- GNU gettext toolchain (`po` processing into `.mo` at build/install time).
- `util-linux` command sources referenced in comments (e.g., `dmesg.c`, `mount.c`, `unshare.c`, `setpriv.c`, `swapon.c`, `agetty.c`).
- Runtime dependencies are indirect: strings correspond to kernel/syscall-driven features (RTC, namespaces, loop, swap, IPC, watchdog, etc.), so terminology accuracy matters for system administration tasks.

### Integration role
This file is the localization layer for user-facing text across many `util-linux` binaries. It does not change behavior, but it directly affects:
- usability of `--help`/diagnostics for Croatian users,
- operator comprehension of failures/warnings,
- script/operator workflows that rely on human-readable output.

### Risks
- **Translation drift:** fuzzy and empty translations can leave mixed-language UX.
- **Placeholder/format risk:** `%s`, `%d`, `%<PRI...>` mismatches can cause runtime formatting issues if not validated.
- **Terminology inconsistency:** mixed translations of technical terms (namespace, map, raw, cache, etc.) can confuse operators.
- **CLI text sensitivity:** option descriptions must preserve exact semantics; subtle mistranslation can mislead destructive commands (`mount/umount/swapon/unshare/setpriv`).

### Study notes
- This chunk is a high-density view of operationally critical tools (`mount`, `umount`, `nsenter`, `unshare`, `setpriv`, `swapon`, `hwclock`, `losetup`, `ipc*`).
- Good follow-up in remaining chunks: verify PO header/plural rules, scan all `fuzzy`/empty `msgstr`, and run gettext validation (`msgfmt --check-format`) to catch format-string issues.
