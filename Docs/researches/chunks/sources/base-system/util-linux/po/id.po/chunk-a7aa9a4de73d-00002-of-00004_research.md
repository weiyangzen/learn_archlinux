## `sources/base-system/util-linux/po/id.po` (CHUNK `00002/00004`)

### Purpose
This chunk is part of the Indonesian gettext catalog for `util-linux`, mapping English CLI/help/error strings (`msgid`) to Indonesian (`msgstr`) across many tools.

### Important symbols and configuration signals
- Core PO constructs: `msgid`, `msgstr`, `#, fuzzy`, `msgid_plural`, `msgstr[0]`, `msgstr[1]`.
- Source references (`#:`) show origin files/lines (for example `login-utils/su-common.c`, `misc-utils/findmnt.c`, `sys-utils/dmesg.c`, `schedutils/chrt.c`).
- Many entries are empty or fuzzy in this chunk, indicating incomplete or low-confidence translations.
- Strings include format-sensitive tokens (`%s`, `%d`, `%ju`, `%<PRId64>`, newlines), which must stay structurally exact.

### Dependencies visible from strings
- gettext/libintl localization pipeline (implied by PO format).
- Broad runtime surface from referenced commands: login tools, block/fs tools, IPC/scheduler tools, clock/time tools.
- Feature-gated subsystems exposed in text: SELinux, seccomp, PAM, systemd socket activation, `/proc`, `/sys`, ioctl-heavy kernel interfaces.

### Integration role
- Feeds localized output for command help, diagnostics, warnings, and status messages.
- Affects user-facing behavior for many binaries (`lslogins`, `su`, `sulogin`, `lsfd`, `findmnt`, `lsblk`, `dmesg`, `hwclock`, `ipcs`, etc.).
- Missing/fuzzy translations likely fall back to English or potentially mismatched Indonesian phrasing at runtime.

### Risks
- `fuzzy` or empty entries can degrade UX consistency and operator clarity, especially for safety/destructive commands (`blkdiscard`, `wipefs`, `fsfreeze`, `fstrim`).
- Format-string mistakes in translated entries can cause runtime formatting errors or broken messages.
- Terminology drift across related tools (filesystem/device/process/security terms) can confuse troubleshooting.
- Multi-line help text alignment/indentation may become inconsistent if not preserved exactly.

### Study notes
- This chunk is dense in option/help text and error paths, not business logic.
- Prioritize validation of:
  - format placeholders,
  - plural forms,
  - destructive-operation warnings,
  - mutually-exclusive option errors.
- For repository-wide research, track translation coverage by subsystem (login, storage, IPC, scheduler) to identify highest-impact localization gaps first.
