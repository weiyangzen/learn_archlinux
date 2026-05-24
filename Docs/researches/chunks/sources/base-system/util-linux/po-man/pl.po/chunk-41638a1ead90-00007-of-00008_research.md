## CHUNK Notes — `sources/base-system/util-linux/po-man/pl.po` (bytes 1572864–1835008)

### Purpose
This chunk is part of the Polish gettext catalog for util-linux manpages (`po-man`). It localizes documentation text (`msgid` → `msgstr`) for many commands, mainly in `sys-utils` and `term-utils`.

### Important symbols / structure
- `msgid` / `msgstr`: English source string and Polish translation.
- Source anchors like `#: ../sys-utils/mount.8.adoc:1673` map each string to upstream AsciiDoc manpage locations.
- Flags such as `#, fuzzy` mark uncertain/outdated translations needing review.
- `#, no-wrap` preserves formatting for headings/option syntax.
- Translator comments and maintenance markers appear (example: `# FIXME: typo (sed->used)`).

### Key content covered in this chunk
- `mount(8)` and `umount(8)` advanced behavior:
  - loop-device handling, helper binaries, exit codes, namespace-aware operations.
  - newer details like helper exit code `126` and util-linux version-gated behavior (`v2.41`, etc.).
- Namespace tools (`nsenter(1)`, `unshare(1)`):
  - broad option surface for mount/user/net/pid/time/cgroup namespaces.
  - newer concepts such as `PID:inode`, `:nsid`, `getino(1)`, `--user-parent`, signal forwarding, child-kill semantics.
- Privilege/scheduling/resource tools: `prlimit`, `renice`, `setpriv`, `setarch`, `setsid`, `setpgid`.
- Storage/memory/power tooling: `swapon/swapoff`, `zramctl`, `rtcwake`, `switch_root`, `pivot_root`.
- Terminal/session utilities: `agetty`, `mesg`, `script` (chunk ends mid-entry).

### Dependencies and integration role
- Depends on upstream AsciiDoc manpage sources under `../sys-utils/*.adoc` and `../term-utils/*.adoc`.
- Integrated through gettext/po-man localization build flow for Polish manpages.
- High coupling to util-linux release cadence: when options or semantics change upstream, this PO must be synchronized.

### Risks / quality concerns
- Many `msgstr ""` entries in this chunk indicate untranslated strings (notably around `mountpoint`, `nsenter`, `prlimit`, `readprofile`, `rtcwake`, `setarch`, `setpriv`, `unshare`, `agetty`).
- `fuzzy` entries can ship stale or semantically wrong CLI docs.
- Version-sensitive options (kernel/util-linux minimums) are easy to mistranslate and can mislead users operationally.
- Chunk begins/ends mid-string region, so local consistency checks (punctuation/terminology) require adjacent chunks for full validation.

### Study notes
- Prioritize untranslated/fuzzy sections for high-impact admin tools first: `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon`.
- Validate option semantics against source refs, especially:
  - namespace addressing (`PID:inode`, `:nsid`),
  - exit statuses (`32/64/126` patterns),
  - kernel-version requirements.
- Keep terminology consistent for critical concepts:
  - namespace, mountpoint, capability, uid/gid mapping, helper binaries, lazy unmount, discard policies.
