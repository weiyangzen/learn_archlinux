### Chunk Notes — `sources/virtualization-containers/libvirt/po/uk.po` (bytes `262144-524288`)

**Purpose**
- This is a GNU gettext PO localization segment for Ukrainian (`uk`) in libvirt.
- It maps English `msgid` runtime/CLI strings to Ukrainian `msgstr` translations, mainly for errors, validation failures, and virsh command help text.

**Important symbols / configuration**
- Format flags: `#, c-format` and `#, sh-format` indicate positional/typed placeholders must be preserved (for example `%1$s`, `%2$u`, `%1$lld`).
- Message families in this chunk are heavily clustered around:
  - `Failed to ...`
  - `Invalid ...`
  - `Missing ...`
  - migration, storage, network, NUMA, PCI/USB/SCSI, CPU, JSON, auth/TLS/SASL.
- Some entries appear untranslated in this slice (for example `msgid "Invalid absolute path '%1$s'"` has empty `msgstr`), indicating partial locale coverage.

**Dependencies**
- Gettext toolchain (`msgfmt`, PO runtime loading).
- Upstream libvirt subsystems that emit these `msgid`s (QEMU/Xen/VZ/VirtualBox drivers, networking, storage, security, migration, virsh frontend).
- String formatting contract from C code (`printf`-style positional args).

**Integration role**
- This file is a localization layer only; it does not change control flow.
- It directly affects operator UX, troubleshooting clarity, and virsh usability for Ukrainian-speaking users.
- Broad subsystem coverage in this chunk implies it is a central i18n surface for many libvirt paths.

**Risks**
- Placeholder mismatch risk (`%1$s`/type/order drift) can cause broken output or runtime format issues.
- Translation drift from upstream wording changes can reduce diagnostic fidelity.
- Inconsistent terminology across subsystems may hurt supportability.
- Untranslated/blank `msgstr` entries lead to mixed-language output.

**Study notes**
- Validate this chunk with format checks (`msgfmt --check-format`) and scan for empty `msgstr`.
- Prioritize consistency for repeated patterns (`Failed to`, `Invalid`, `Missing`) and domain terms (domain/pool/network/filter).
- For ambiguous translations, trace originating `msgid` usage in source to preserve technical meaning (especially migration, CPU/NUMA, and security/auth paths).
