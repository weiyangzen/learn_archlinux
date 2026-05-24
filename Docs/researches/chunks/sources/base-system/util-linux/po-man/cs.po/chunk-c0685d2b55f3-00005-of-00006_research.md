## `sources/base-system/util-linux/po-man/cs.po` (chunk `c0685d2b55f3-00005-of-00006`)

### Purpose
This chunk is part of the Czech gettext catalog for util-linux manpages (`po-man`). It maps English `msgid` strings from AsciiDoc manpages to Czech `msgstr` translations.

### Important symbols / configuration patterns
- PO structure elements:
  - `msgid` / `msgstr`
  - source refs like `#: ../sys-utils/mount.8.adoc:...`
  - flags such as `#, fuzzy`, `#, no-wrap`
- Many entries in this chunk have empty `msgstr` (untranslated).
- Multiple `fuzzy` entries are clearly stale/mismatched (e.g., mount option terms mapped from unrelated old strings like `*user*`, `--help`, etc.).
- Content-heavy section: `mount(8)` filesystem-specific options (fat/vfat, iso9660, ntfs3, overlay, reiserfs, ubifs, udf, ufs), dm-verity, loop devices, helper behavior, exit codes.
- Then starts/continues many other manpages (`mountpoint`, `nsenter`, `pivot_root`, `prlimit`, `readprofile`, `renice`, `rfkill`, `rtcwake`, `setarch`, `setpriv`, `swapon`, `umount`, `unshare`, `wdctl`, `zramctl`, `agetty`).

### Dependencies
- Upstream manpage sources in `../sys-utils/*.adoc` and `../term-utils/*.adoc`.
- gettext toolchain (`xgettext/msgmerge/msgfmt`) for extraction/merge/compile.
- util-linux docs/manpage build flow consuming compiled PO/MO or translated text outputs.

### Integration role
This file is the localization layer between util-linux manpage source and Czech documentation output. The chunk specifically covers operationally critical admin docs (mount, namespaces, swap, privilege tools), so translation quality directly affects operator behavior.

### Risks
- High risk of incorrect user guidance due to:
  - empty translations (fallback to English),
  - fuzzy/stale mappings that may produce wrong Czech terms for dangerous options.
- Security/availability-sensitive options are present (`force`, `volatile`, `no_new_privs`, namespace UID/GID mapping, `verity.*`, `umount -l/-f`, etc.); mistranslation can cause data loss or unsafe configs.
- Kernel-version-conditional semantics are documented; stale translations can desync from behavior.

### Study notes
- Treat this chunk as a “critical ops docs” segment; prioritize QA of:
  - `mount(8)` advanced options (overlay, dm-verity, loop, helper semantics),
  - namespace tooling (`nsenter`, `unshare`),
  - privilege tooling (`setpriv`),
  - storage safety (`swapon/swapoff`, `umount`).
- Fuzzy entries should be reviewed manually, not auto-accepted.
- Translation validation should include command/option literal integrity (`--long`, `-s`, `key=value`, paths, kernel config symbols).
