### CHUNK: `sources/virtualization-containers/libvirt/po/or.po` (chunk 3/7)

**Purpose**
- This chunk is part of libvirt’s Odia (`or`) gettext catalog, mapping English runtime/CLI strings (`msgid`) to localized strings (`msgstr`).
- The visible range is mostly messages around command help, validation failures, migration compatibility checks, security/cert handling, device model constraints, and many `Unable to ...` error paths.

**Important symbols/configuration**
- Uses standard PO entries: `msgid`, `msgstr`, comments/flags like `#, c-format`, `#, sh-format`, and `#, fuzzy`.
- Positional format placeholders (`%1$s`, `%2$d`, `%1$llu`, etc.) are heavily used; translation must preserve placeholders and compatible types/order.
- `fuzzy` marks potentially stale translations; many entries in this chunk are still empty `msgstr ""` (untranslated).
- Some entries are shell-format strings with variables like `$name`, `$uri`.

**Dependencies**
- Depends on GNU gettext tooling and libvirt i18n build/install flow (PO → MO).
- Indirectly tied to libvirt subsystems reflected in text: virsh/virt-admin CLI, QEMU/Xen/VZ/VBox drivers, migration, storage, network, security (SASL/TLS/SELinux/AppArmor), and device models (SCSI/TPM/USB/PCI/IOMMU).

**Integration role**
- Provides user-facing localization for errors, warnings, permissions, and command descriptions across daemon + CLI.
- This chunk specifically supports diagnostics for:
  - feature support checks (`not supported`),
  - source/target mismatch validation during migration,
  - authorization-required operations,
  - certificate/TLS path and permission validation,
  - device/controller model/address constraints.

**Risks / quality concerns**
- Empty `msgstr` entries mean fallback to English at runtime, causing mixed-language UX.
- `fuzzy` translations may be semantically outdated after upstream msgid changes.
- High placeholder density creates risk of format-string mismatch if translators alter/remove specifiers.
- The chunk starts mid-entry (leading garbled boundary text), so local review must avoid treating boundary artifacts as file corruption.

**Study notes**
- Treat this as a diagnostic taxonomy map for libvirt internals: migration checks, storage/network/device validation, and security pipeline are all strongly represented.
- If improving this file, prioritize:
  1. Non-fuzzy entries with empty `msgstr`.
  2. Format-string correctness checks (`msgfmt --check-format`).
  3. Terminology consistency for repeated patterns (`Unable to`, `Unsupported`, `Unknown`, `Target ... does not match source`).
