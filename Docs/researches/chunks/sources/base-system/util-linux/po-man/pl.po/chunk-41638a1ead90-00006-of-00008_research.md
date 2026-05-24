## `sources/base-system/util-linux/po-man/pl.po` (chunk `00006/00008`)

- **Purpose**
  - Polish gettext catalog for util-linux manpages, here mostly `mount(8)` content.
  - This chunk covers operational semantics and option docs: `fstab/mtab/proc`, non-root mounts, bind/move/shared-subtree operations, CLI options, filesystem-independent options, many filesystem-specific options, and dm-verity support.

- **Important symbols/configuration in this chunk**
  - PO structure: `msgid` (English source), `msgstr` (Polish translation), source anchors like `#: ../sys-utils/mount.8.adoc:<line>`.
  - Multiple `#, fuzzy` entries indicate potentially outdated or unverified translations.
  - One visible untranslated entry: `msgid` about swap handling in `mount -a` has empty `msgstr`.
  - Version-gated semantics appear throughout (`util-linux 2.27/2.31/2.35/2.39/2.41`, kernel feature gates like `mount_setattr(2)`, `CONFIG_DEVPTS_MULTIPLE_INSTANCES`, dm-verity configs).

- **Dependencies**
  - Depends on upstream AsciiDoc manpage sources (`mount.8.adoc`, some `umount/swapon` refs) as translation keys.
  - Depends on gettext/PO processing in util-linux manpage localization pipeline.

- **Integration role**
  - User-facing documentation layer: affects Polish manpage accuracy for mount behavior and safety-critical options.
  - Cross-references many tools/APIs (`findmnt`, `swapon`, `mount_namespaces`, `selinux`, filesystem-specific helpers, dm-verity stack).

- **Risks**
  - `fuzzy` or missing translations can mislead users on security-sensitive flags (`nosuid`, `noexec`, idmapped mounts, verity options).
  - Option-heavy sections are prone to punctuation/escaping errors (quotes, commas, `\040`, command examples), which can change meaning.
  - This chunk ends mid-example (`veritysetup forma...`), so review must include adjacent chunks before final conclusions.

- **Study notes**
  - Verify high-impact sections first: non-root permissions, bind/remount semantics, recursive VFS/fs flags, `--options-mode`, `X-mount.*`, `verity.*`.
  - Compare fuzzy entries against current `mount.8.adoc` to resolve drift.
  - Add/complete missing `msgstr` entries, then run PO validation and rendered manpage spot checks for command formatting.
