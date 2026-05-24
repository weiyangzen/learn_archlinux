## `sources/base-system/util-linux/po-man/ar.po` (chunk `00008/00010`)
**Purpose**
- Arabic gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` text to Arabic `msgstr`.
- This chunk covers large portions of sysadmin command docs (namespace, privilege, mount/swap, power, watchdog, zram, tty/login tooling).

**Important symbols/configuration seen**
- PO structure metadata:
  - `#. type:` (semantic block type from AsciiDoc conversion)
  - `#:` source anchors like `../sys-utils/unshare.1.adoc:...`
  - `#, no-wrap` for literal formatting blocks
  - `msgid` / `msgstr` translation pairs
- High-sensitivity tokens preserved inside prose:
  - CLI flags (`--map-users`, `--kill-child`, `--discard=pages`, etc.)
  - syscall/manpage refs (`setns(2)`, `prlimit(2)`, `capabilities(7)`)
  - kernel/version constraints (e.g., Linux `4.9`, `4.17`, `6.19`)
  - env/config paths (`/proc/...`, `/etc/fstab`, `/etc/subuid`, `/etc/subgid`)
  - format placeholders (`_uid_`, `_gid_`, `_file_`, `{colon}`, code blocks)

**Dependencies**
- Depends on util-linux manpage source tree (`*.adoc`) as canonical English source.
- Depends on gettext/msgfmt workflow for locale build.
- Runtime semantics depend on Linux kernel capabilities/interfaces described in text (namespaces, cgroups, seccomp, landlock, rtc, loop, swap, etc.).

**Integration role**
- Feeds localized manpage generation/distribution for Arabic users.
- Cross-references many core utilities: `nsenter`, `unshare`, `setpriv`, `umount`, `swapon`, `zramctl`, `rtcwake`, etc., so consistency here affects broad documentation UX.

**Risks**
- Placeholder or option-string corruption can make commands unusable if copied from docs.
- Translation drift from upstream option behavior/version notes (kernel and util-linux version gates are numerous in this chunk).
- Mixed technical Arabic + literals increases risk of subtle semantic inversion in security-sensitive areas (capabilities, UID/GID mapping, `no_new_privs`, namespace ownership).
- Formatting fidelity risk in `no-wrap` examples and escaped sequences (notably long `--load-interp` example).

**Study notes**
- This chunk is especially important for:
  - Namespace lifecycle and persistence (`unshare`/`nsenter`/`umount` interactions).
  - Privilege model transitions (`setpriv`, capability sets, securebits, LSM hooks).
  - Storage/mount operational safety (`swapon/swapoff`, lazy `umount`, loop autoclear, Btrfs/NFS caveats).
- Good review strategy: validate all command flags/placeholders verbatim first, then review Arabic semantic accuracy around warnings and version constraints.
