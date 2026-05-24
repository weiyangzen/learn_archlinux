### File: `sources/virtualization-containers/libvirt/po/ms.po` (Chunk `00002/00004`)

**Purpose**
- Malay (`ms`) gettext catalog segment for libvirt user-facing text.
- This chunk is dominated by runtime error messages, virsh/virt-admin help text, and status/event strings.

**Important symbols / localization mechanics**
- `msgid` = source English string; `msgstr` = Malay translation target.
- Format flags are frequent and critical:
  - `#, c-format` for C placeholders like `%1$s`, `%2$d`.
  - `#, sh-format` for shell placeholders like `$name`, `$uri`.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
- Many `msgstr ""` entries in this chunk indicate untranslated strings.

**Subsystem coverage visible in this chunk**
- QEMU/Xen/VZ/VirtualBox driver capability and compatibility errors.
- Domain lifecycle, migration, snapshot/checkpoint, block I/O, storage pool/volume operations.
- Security/auth/TLS/SASL/SELinux/AppArmor/polkit messaging.
- Network/interface/bridge/VFIO/USB/PCI/SCSI configuration and validation paths.
- virsh command descriptions/options and event output formatting.

**Dependencies**
- GNU gettext/libintl pipeline (PO -> MO at build/install).
- Tight coupling to libvirt C code message templates and argument ordering.
- Runtime consumers include libvirtd, virsh, virt-admin, and driver backends.

**Integration role**
- Central i18n layer for operational diagnostics and CLI UX.
- Message consistency here directly affects troubleshooting quality for Malay users.
- Placeholder-preserving translations are required for safe formatting at runtime.

**Risks in this chunk**
- High untranslated volume (`msgstr ""`) means English fallback or incomplete localization.
- `fuzzy` entries can ship stale/incorrect wording.
- Placeholder mismatch risk (`%1$s`, `%1$d`, shell vars) can cause broken or misleading output.
- Terminology drift across similar errors (same concept, multiple phrasings) can reduce clarity.

**Study notes**
- A large cluster of `Target ... does not match source ...` indicates migration compatibility validation paths.
- Repeated `Unable to ...` / `cannot ...` families map to low-level OS/syscall wrappers and backend failures.
- Authorization lines (`requires authorization`) expose access-control boundaries worth cross-referencing with polkit/ACL code paths in other sources.
- For translation QA, prioritize:
  1. `c-format`/`sh-format` entries,
  2. high-frequency operational errors,
  3. `fuzzy` lines and truncated/incomplete phrasing.
