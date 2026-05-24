## `sources/virtualization-containers/libvirt/po/ru.po` (chunk `2fab354e1fae-00003-of-00007`, bytes `524288-786432`)

### Purpose
This chunk is a Russian gettext catalog segment for libvirt, mapping English `msgid` strings to Russian `msgstr` translations. It mainly covers runtime errors, capability checks, authorization text, and virsh command/help messages (roughly the `Q`-`V` lexical range).

### Important symbols and configuration patterns
- `msgid` / `msgstr` pairs define localization keys and translated output.
- Format markers matter:
  - `#, c-format` with placeholders like `%1$s`, `%2$d`, `%1$llu`.
  - `#, sh-format` with shell vars like `$name`, `$uri`.
- Many entries are intentionally untranslated (`msgstr ""`), signaling pending localization.
- Text includes policy/permission semantics (for example, “requires authorization”) and strict validation wording for CLI/API behavior.

### Dependencies
- GNU gettext PO tooling and runtime message lookup.
- Libvirt source modules must emit **exact** `msgid` strings for lookup to succeed.
- Formatting safety depends on placeholder parity between source and translation.

### Integration role
- Provides RU localization for libvirt daemon/client surfaces:
  - virsh command descriptions and status output.
  - QEMU/device/migration/storage/network/security error paths.
  - TLS/certificate validation guidance and low-level I/O/system call failures.
- Acts as user-facing diagnostic layer across virtualization subsystems without changing core logic.

### Risks
- Placeholder mismatch risk in translated `c-format` strings can break formatting or crash message rendering.
- Empty `msgstr` entries cause fallback to English and inconsistent UX.
- Minor translation consistency issues (terminology/capitalization/punctuation) can reduce operator clarity in incident contexts.
- Because this is a chunk, continuity checks (duplicates/conflicts) require full-file review.

### Study notes
- Useful way to map libvirt operational surface area quickly: migration compatibility checks, device-model constraints, TLS/PKI hygiene, ACL authorization gates, and platform support boundaries.
- For quality auditing, prioritize:
  - `c-format` placeholder validation.
  - untranslated security- and migration-critical messages.
  - consistency of key terms (domain/host/device/controller/auth).
