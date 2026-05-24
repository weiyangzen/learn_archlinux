### Chunk Notes: `sources/base-system/util-linux/po-man/ko.po` (bytes `1048576-1310720`)

**Purpose**
- This chunk is part of a GNU gettext `.po` catalog for Korean man-page localization in util-linux.
- It maps English `msgid` text from many `sys-utils/*.adoc` sources to Korean `msgstr` values.

**Important symbols/configuration surfaced**
- Heavy coverage of `mount(8)` advanced options:
  - `X-mount.*` (`mkdir`, `nocanonicalize`, `subdir`, `idmap`, ownership/mode post-mount).
  - Filesystem-specific option blocks (fat/vfat/iso9660/ntfs3/overlay/reiserfs/ubifs/udf, etc.).
  - Security/integrity sections: `dm-verity` options (`verity.roothash*`, `oncorruption`), loop-device behavior, external helpers, exit codes.
- Namespace/process tooling docs:
  - `mountpoint`, `nsenter`, `unshare`, `setarch`, `setpriv`, `setsid`, `setpgid`, `prlimit`, etc.
  - Newer syntax patterns appear (e.g., `PID:inode`, namespace `:nsid`, mapping options).
- Swap/mount lifecycle docs:
  - `swapon/swapoff` fstab semantics, discard policies, priorities, exit status.
  - `umount` recursive/lazy/graceful/helper behavior and namespace execution (`-N`).

**Dependencies and integration role**
- Depends on upstream AsciiDoc man sources referenced in `#:` comments (e.g., `../sys-utils/mount.8.adoc`).
- Built via gettext/localization pipeline; output is consumed by localized man-page packages/runtime docs.

**Risks / quality concerns in this chunk**
- Many `msgstr ""` entries are still untranslated (coverage gaps).
- Multiple `#, fuzzy` markers indicate potentially stale or uncertain translations.
- Option-heavy/security-critical text (idmapped mounts, verity, namespace mapping, overlay export) is easy to mistranslate and can cause operator mistakes.
- Version-sensitive statements (kernel/util-linux “since vX.Y”) require ongoing sync with upstream.

**Study notes**
- Prioritize review of untranslated/fuzzy entries in high-impact sections: `mount`, `umount`, `swapon`, `setpriv`, `nsenter`, `unshare`.
- Verify formatting-sensitive examples (`fstab` escaping like `\040`, nested quoting for `-o` options) because localization edits can break literal command correctness.
- Track consistency of technical terms (namespace, capability, ACL, roothash, discard) across adjacent chunks to reduce operator ambiguity.
