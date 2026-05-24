## `sources/base-system/util-linux/po-man/uk.po` (chunk `chunk-0bdf889c3d59-00007-of-00010`)

**Purpose**
- Ukrainian gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` text from `.adoc` sources to Ukrainian `msgstr`.
- This chunk is dominated by docs for `lsns(8)` and especially `mount(8)` behavior/options.

**Important symbols / configuration patterns**
- Standard PO structure: `msgid`, `msgstr`, source refs like `#: ../sys-utils/mount.8.adoc:...`.
- Translation state flags appear: `#, fuzzy` (needs review), and several empty `msgstr ""` (untranslated).
- Heavily documents modern `mount` features/options, including namespace, bind/remount semantics, idmapped mounts, overlayfs options, and VFS-vs-filesystem flag behavior.
- Version-gated semantics are embedded in text (`since util-linux 2.31/2.35/2.39/2.41`, kernel API references like `mount_setattr(2)`).

**Dependencies**
- Upstream manpage sources in util-linux (`sys-utils/*.8.adoc`).
- Gettext toolchain and PO merge/update workflow.
- Runtime doc context depends on Linux kernel features and userspace libs (`libmount`, namespace support, overlayfs, idmap support), though this file itself is translation data only.

**Integration role**
- Feeds localized manpage output for Ukrainian locale in util-linux packaging/build pipelines.
- Keeps Ukrainian docs aligned with fast-evolving `mount(8)`/`lsns(8)` interfaces and safety semantics.

**Risks observed in this chunk**
- Coverage gaps: multiple untranslated entries (empty `msgstr`) in newly added options/sections.
- `fuzzy` entries may be stale or semantically outdated versus current English source.
- High technical density increases risk of mistranslating security-critical semantics (`nosuid`, `noexec`, idmap, remount behavior, NFS export caveats).
- Chunk ends mid-sentence (truncated boundary), so local consistency cannot be fully validated from this slice alone.

**Study notes**
- Prioritize review of `fuzzy` + empty entries first; they likely correspond to newer util-linux features.
- Cross-check terminology consistency for kernel/user-space layers (VFS vs superblock, namespace, propagation, recursive options).
- Verify command examples and quoting-sensitive options (`context=...`, `X-mount.auto-fstypes=...`) because punctuation/escaping errors can mislead users.
- When validating, compare against referenced source line anchors in `mount.8.adoc`/`lsns.8.adoc` to catch drift.
