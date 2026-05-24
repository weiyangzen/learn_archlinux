## Chunk Notes: `sources/virtualization-containers/libvirt/po/or.po` (chunk-e53db1c0207a-00002-of-00007)

### Purpose
This chunk is part of the Odia (`or`) gettext catalog for libvirt. It localizes user-facing diagnostics/help text, especially error paths (`Failed to...`), validation messages (`Invalid...`, `Missing...`), and virsh command descriptions.

### Important symbols / configuration
- `msgid` / `msgstr`: source English string and Odia translation.
- Flags:
  - `#, c-format` / `#, sh-format`: string includes printf/shell placeholders and must preserve formatting semantics.
  - `#, fuzzy`: translation is marked uncertain/outdated and needs review.
- Positional format placeholders are heavily used: `%1$s`, `%2$d`, `%1$zu`, etc. These are critical for argument ordering across languages.
- Some entries have empty `msgstr` (untranslated in this chunk).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale loading at runtime.
- libvirt/virsh source code that emits these exact `msgid`s.
- Correct UTF-8 handling for Odia script.

### Integration role
- Acts as the localization layer for many subsystems: domain lifecycle, network/filter/port, storage pools/volumes, migration, CPU/NUMA, PCI/NVMe/IOMMU, auth/polkit, and guest-agent/monitor messaging.
- Affects both CLI UX and daemon-reported errors when `LANG=or_*`.

### Risks
- `fuzzy` and empty translations reduce localization quality and can cause mixed-language UX.
- Any placeholder mismatch between `msgid` and `msgstr` can break runtime formatting or produce malformed messages.
- Inconsistent terminology across many technical areas may confuse operators.
- Chunk begins mid-string (byte-sliced input), so some apparent corruption at the start is likely chunk-boundary artifact, not necessarily file corruption.

### Study notes
- This section is largely an error/validation corpus; useful for mapping libvirt failure modes by subsystem.
- Prioritize review of:
  1. `fuzzy` entries with format specifiers.
  2. Empty `msgstr` entries.
  3. Long, policy/authorization and migration-related strings where precision matters most.
