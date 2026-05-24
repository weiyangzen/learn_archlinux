## `sources/base-system/util-linux/po/hu.po` (CHUNK `chunk-7c0e2de23cd9-00003-of-00004`)

### Purpose
Hungarian gettext catalog entries for a large slice of util-linux user-facing strings, mainly from `sys-utils/*`, `term-utils/*`, and `text-utils/*`. This chunk captures CLI help text, status/error diagnostics, and interactive prompts.

### Important symbols/configuration observed
- Gettext structure: `msgid` (source English), `msgstr` (Hungarian), translator flags like `#, fuzzy`, and source anchors like `#: sys-utils/mount.c:...`.
- Many format-sensitive entries:
  - `c-format` and printf tokens (`%s`, `%d`, `%ju`, `%<PRIu64>`, plural forms).
  - Pluralized blocks via `msgid`/`msgid_plural`.
- High-density modules in this chunk:
  - `hwclock-rtc`, `ipcmk/ipcrm/ipcs/lsipc/ipcutils`
  - `irqtop/lsirq`, `losetup`, `lscpu*`, `lsmem`, `lsns`
  - `mount/umount/mountpoint`, `nsenter/unshare`
  - `setpriv` (+ landlock), `setarch`, `swapon/swapoff`, `zramctl`
  - `agetty`, `script/scriptreplay/scriptlive`, `mesg/write/wall`
  - `column/hexdump/more/pg/rev/ul/col*`
- Many new/extended options appear in help text (JSON output flags, namespace features, Landlock, id-mapped mount options, etc.).

### Dependencies and coupling
- Depends on util-linux source string stability; any upstream `msgid` changes invalidate translations.
- Tied to gettext/libintl workflow and `.po` compile pipeline (`msgfmt`).
- Strongly coupled to kernel-facing tooling semantics (RTC ioctls, namespaces, cgroups, mount API, seccomp/Landlock wording).

### Integration role
This file is the localization layer between util-linux binaries and Hungarian users. It affects:
- UX clarity of help/usage output.
- Interpretability of failure messages for operational/system-admin tasks.
- Script/operator comprehension where messages are manually inspected.

### Risks in this chunk
- Many `msgstr ""` (untranslated) and `fuzzy` entries: incomplete or stale localization.
- Format-string drift risk in translated entries (placeholder type/order mismatch can break runtime output).
- Potential semantic drift in security-critical text (`setpriv`, `nsenter`, `unshare`, `mount`, `swapon`) if old wording is retained.
- Deprecated/legacy `#~` entries indicate churn; easy to keep obsolete strings around while missing newer options.

### Study notes
- This chunk is a good map of util-linux feature surface growth: namespaces, IPC, virtualization, JSON/table outputs, and modern kernel interfaces.
- For QA, prioritize:
  1. `c-format`/plural correctness checks.
  2. Non-empty translation completion for help/error paths.
  3. High-impact commands (`mount`, `umount`, `setpriv`, `nsenter`, `unshare`, `swapon`, `losetup`).
- Source references in each entry (`file:line`) make targeted validation against upstream code straightforward.
