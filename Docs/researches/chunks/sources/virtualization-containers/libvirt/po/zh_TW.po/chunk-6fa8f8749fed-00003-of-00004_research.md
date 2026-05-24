## CHUNK: `sources/virtualization-containers/libvirt/po/zh_TW.po` (bytes 524288–786432)

### Purpose
This chunk is a GNU gettext PO segment for Libvirt Traditional Chinese (`zh_TW`) localization. It maps English `msgid` strings (runtime errors, virsh help text, status/event output) to Chinese `msgstr` translations.

### Important Symbols / Configuration
- `msgid` / `msgstr`: Source string and localized output.
- `#, c-format`: Strings include positional format tokens like `%1$s`, `%2$d`; translation must preserve placeholders and type semantics.
- `#, fuzzy`: Translation needs review; likely auto-matched and potentially incorrect.
- Many `msgstr ""`: untranslated entries in this range.
- Domain vocabulary in this slice: migration, snapshots, block jobs, network/filter/pool/volume management, QEMU guest agent, security labels, hostdev/hotplug, parser/validation failures.

### Dependencies
- GNU gettext PO toolchain (`xgettext`, `msgfmt`, `msgmerge`) and Libvirt i18n build flow.
- Runtime producers of these strings are Libvirt daemon/drivers and virsh command handlers.
- Heavy coupling to upstream source messages: placeholder order/count must match emitting C code.

### Integration Role
This file is the localization boundary between Libvirt internals and end-user diagnostics/CLI UX. It directly affects:
- virsh command help/feedback readability for zh_TW users.
- Troubleshooting quality for virtualization/storage/network failures.
- Correct rendering of dynamic values in error/event messages.

### Risks
- Untranslated/fuzzy entries degrade usability and supportability.
- Placeholder mismatch in `c-format` strings can cause malformed output or runtime format issues.
- Inconsistent terminology across large error families (domain/network/pool/snapshot) can confuse operators.
- Security/ops-sensitive messages (TLS, secrets, auth, migration safety) require precise translation to avoid operator mistakes.

### Study Notes
- Prioritize reviewing `fuzzy` + empty `msgstr` entries for high-frequency paths: migration, snapshots, network, storage pool/vol, guest agent.
- Validate format placeholders with `msgfmt --check-format`.
- Build a terminology glossary (domain vs VM, pool/volume, live/offline migration, managed save, checkpoint/snapshot) before bulk translation passes.
- Keep translations concise and action-oriented for operational errors.
