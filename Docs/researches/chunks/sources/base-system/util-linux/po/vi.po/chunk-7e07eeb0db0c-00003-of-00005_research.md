**File: `sources/base-system/util-linux/po/vi.po` (chunk `524288-786432`)**

### Purpose
This chunk is a GNU gettext PO segment for Vietnamese (`vi`) localization of util-linux user-facing messages. It maps English `msgid` strings to Vietnamese `msgstr` for many `sys-utils/*` tools.

### Important symbols / configuration
- `msgid` / `msgstr`: source string to translation mapping.
- `#:` source references (for example `sys-utils/mount.c:...`) tie each string to C call sites.
- Flags like `#, fuzzy` mark low-confidence/outdated translations that need review.
- `c-format`, `msgid_plural`, `msgstr[0]` indicate format/plural-sensitive entries.
- Format tokens to preserve exactly: `%s`, `%d`, `%ju`, `%<PRId64>`, positional `%1$s`, newline layout in usage/help text.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`) and locale runtime loading.
- util-linux source files listed in `#:` comments (for example `dmesg.c`, `mount.c`, `unshare.c`, `setpriv.c`, `lsipc.c`, `lscpu.c`).
- Kernel/feature-dependent wording reflected in strings (namespaces, RTC ioctls, Landlock, idmapped mounts, POSIX IPC, watchdog, zram).

### Integration role
- Provides Vietnamese CLI UX for core base-system utilities.
- Directly affects help output, warnings, and error diagnostics for high-impact admin commands (`mount/umount`, `swapon/swapoff`, `nsenter/unshare`, `hwclock`, `setpriv`, `lscpu`, etc.).
- Keeps translated docs aligned with newly added upstream options/features.

### Risks
- High count of `fuzzy` and empty `msgstr` entries implies stale or incomplete localization.
- Any placeholder mismatch in `c-format` strings can cause runtime formatting errors.
- Outdated option text can mislead operators (especially for destructive/system-level tools).
- Mixed old/new terminology may reduce clarity in incident/debug contexts.

### Study notes
- Prioritize validation of format-safe strings with `msgfmt --check-format`.
- Review fuzzy entries first for critical tools: `mount`, `umount`, `swapon`, `unshare`, `nsenter`, `hwclock`.
- Compare help-text translations against current option sets in referenced C files to catch drift.
- Since this is a partial chunk, keep conclusions scoped to translation quality and coverage, not full-file metadata/completeness.
