## Chunk Notes: `sources/base-system/util-linux/po-man/de.po` (partial)

### Purpose
This chunk is a German localization segment for util-linux manpages, primarily translating `mount(8)` and then additional tools (`mountpoint`, `nsenter`, `pivot_root`, `prlimit`, `readprofile`, `renice`, `rfkill`, `rtcwake`, start of `setarch`). It maps English `msgid` strings to German `msgstr` output used in localized manpage builds.

### Important symbols/configuration captured in this chunk
- PO structure and linkage:
  - `msgid`/`msgstr` pairs with source anchors like `#: ../sys-utils/mount.8.adoc:<line>`.
  - AsciiDoc formatting preserved in strings (`*bold*`, `_italics_`, lists, code blocks).
- High-impact option documentation translated here:
  - `mount(8)` advanced options: `X-mount.idmap`, `nosymfollow`, filesystem-specific `-o` options.
  - Overlayfs options: `lowerdir`, `upperdir`, `workdir`, `userxattr`, `redirect_dir`, `index`, `nfs_export`, `xino`, `metacopy`, `volatile`.
  - dm-verity options: `verity.hashdevice`, `verity.roothash`, `verity.roothashfile`, `verity.roothashsig`, `verity.oncorruption`, FEC fields.
  - Loop behavior and exit codes, external helper behavior, `LIBMOUNT_FORCE_MOUNT2`.
  - Namespace/tooling updates: `mountpoint` using `statmount(2)` on Linux 6.8+, `nsenter` `PID:inode`/`nsid` forms, `prlimit --pid PID:inode`.

### Dependencies and integration role
- Depends on upstream AsciiDoc manpage sources (`../sys-utils/*.adoc`) and gettext tooling.
- Integrates into util-linux documentation packaging/localized man output (`po-man` pipeline).
- Tightly coupled to kernel/lib feature evolution documented in manpages:
  - kernel config flags (examples: `CONFIG_DEVPTS_MULTIPLE_INSTANCES`, `CONFIG_DM_VERITY_FEC`, `CONFIG_NLS_UTF8`, `CONFIG_UDF_NLS`)
  - libc/kernel APIs (`mount(2)`, new mount FD API, `statmount(2)`, `setns(2)`, `prlimit(2)`).

### Risks observed in this chunk
- Terminology/accuracy drift in some translations:
  - `ID-mapping` sentence translated once as `IP-Zuweisung` (likely typo).
  - Example mapping string appears malformed in German (`g:1001:1:25000:1000:2` spacing/segmentation issue).
  - Minor lexical typos visible (`ATT_RO`, `Sommrzeit`, some awkward casing/grammar).
- Some entries flagged `#, fuzzy` indicate potentially stale or uncertain translations (not fully reviewed).
- Technical docs here include version-sensitive semantics (kernel/util-linux versions); stale translations can mislead system administration.

### Study notes
- Treat this as a doc-critical chunk: many security/integrity/storage options (`dm-verity`, overlayfs export semantics, namespace entry) where translation precision matters.
- Priority review targets:
  - `X-mount.idmap` examples and escaping rules in `/etc/fstab`.
  - Overlayfs + NFS export constraints (`index=off` vs `nfs_export=on`, redirect behavior).
  - `mountpoint`/`nsenter`/`prlimit` new `PID:inode` and `nsid` wording consistency.
- Useful approach for follow-up QA: diff this PO section against corresponding `*.adoc` upstream text for semantic parity, not only grammar.
